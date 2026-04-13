# Case 1.4 Part 2. 품질 모델: 곡선을 예측하는 1차원 컨볼루션(1D-CNN)

고분자 분자량 분포(MWD)는 인접한 데이터 포인트 간의 상관관계가 매우 강한 '부드러운 곡선'입니다. 이를 일반 회귀 모델로 예측하면 울퉁불퉁한 결과가 나오기 쉬우므로, 이미지 처리 기법을 1차원으로 변형한 **1D-CNN** 아키텍처를 주로 활용합니다.

## 1. 모델 아키텍처: Feature to Distribution
모델의 목표는 '스칼라 공정 변수'를 입력받아 '분포 벡터'를 출력하는 것입니다.
1. **Input Layer**: 온도, 압력 등 10~20개의 공정 변수를 입력받습니다.
2. **Dense Blocks**: 초기 단계에서는 여러 층의 Dense Layer(Fully Connected)를 통해 공정 변수 간의 복잡한 비선형 관계를 추출합니다.
3. **Reshape & 1D-Convolution**: 고차원 특징 벡터를 1차원 이미지 형태로 변형(Reshape)한 뒤, **1D-Convolution** 또는 **1D-Transposed Convolution** 레이어를 거칩니다.
4. **Output Layer (Softmax)**: 마지막 출력층에서 256개 빈(Bin)의 값을 계산하고, 필요에 따라 전체 합이 1이 되도록 Softmax 함수를 적용하여 매끄러운 확률 분포를 생성합니다.

## 2. 1D-CNN을 사용하는 이유
- **Spatial Correlation**: MWD 곡선의 특정 지점 점수는 바로 옆 지점 점수와 매우 밀접하게 연결되어 있습니다. CNN 커널은 이러한 '인접한 값들 간의 흐름'을 학습하여, 물리적으로 타당한 매끄러운(Smooth) 곡선을 그려냅니다.
- **Local Patterns**: 중합 반응의 특성에 따른 '봉우리(Peak)'의 위치나 너비를 인식하는 데 탁월합니다.

```python
import torch.nn as nn

class MWDRegressor(nn.Module):
    def __init__(self, input_dim, output_bins):
        super(MWDRegressor, self).__init__()
        # 1. 특징 추출부
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 128),
            nn.ReLU(),
            nn.Linear(128, 256)
        )
        # 2. 곡선 생성부 (CNN 기반)
        self.decoder = nn.Sequential(
            nn.Conv1d(1, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv1d(16, 1, kernel_size=3, padding=1),
            nn.Flatten()
        )

    def forward(self, x):
        features = self.encoder(x)
        # Conv1d를 위해 (Batch, Channel, Length) 형태로 변형
        curve_features = features.unsqueeze(1) 
        output = self.decoder(curve_features)
        return output
```

## 3. Residual Connection (잔차 연결)
배경 지식이 풍부한 고수 연구원들은 **ResNet** 구조를 도입합니다. 입력 변수의 작은 변화가 출력 곡선의 큰 변화를 유발할 때, 그래디언트 소실을 방지하고 깊은 층에서도 안정적인 곡선 예측을 가능하게 합니다.

---

## 🛠️ 실무 팁: "Latent Representation"
- **bottleneck layer**: 모델 중간에 아주 작은 크기의 레이어를 두어 보세요. 공정 데이터가 이 병목 지점을 통과하면서 '분자량 특성'이라는 압축된 정보로 변환됩니다. 이 중간 벡터값을 분석하면 공정 변수가 어떤 원리로 분자량을 조절하는지 시각화할 수 있습니다.

---
- **[다음 단계: Part 3. 부드러운 곡선을 위한 분포 손실(Distribution Loss) 함수](./Part_3_Train.md)**
- **[이전 단계: Part 1. 수치 벡터로 표현된 품질 곡선 데이터](./Part_1_Data.md)**
