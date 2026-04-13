# Case 2.4 Part 2. 사출 모델: 1D-CNN 및 오토인코더를 이용한 파형 분석

사출 압력 곡선은 복잡한 물리 현상이 응축된 비보정 시계열입니다. 이를 분석하기 위해 파형의 형태적(Morphological) 특징을 직접 추출하는 **1D-CNN**과 정상 패턴의 분포를 학습하는 **Autoencoder** 모델을 결합합니다.

## 1. 1D-ResNet을 통한 형태적 특징 추출
사출압 곡선의 Peak 지점, 상승 기울기, 보압 유지 구간의 미세한 떨림 등을 포착하기 위해 1D-ResNet 구조를 활용합니다. Skip-connection을 통해 깊은 층에서도 신호의 원형 보존이 가능합니다.

```python
import torch.nn as nn

class InjectionResNet(nn.Module):
    def __init__(self):
        super(InjectionResNet, self).__init__()
        # 시계열 커널을 사용하여 파형의 지역적 특징 추출
        self.conv1 = nn.Conv1d(1, 16, kernel_size=7, stride=2, padding=3)
        self.block1 = nn.Sequential(
            nn.Conv1d(16, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv1d(16, 16, kernel_size=3, padding=1)
        )
        self.avgpool = nn.AdaptiveAvgPool1d(1)
        self.fc = nn.Linear(16, 2) # Normal / Defect

    def forward(self, x):
        x = self.conv1(x)
        identity = x
        out = self.block1(x)
        out += identity # Residual Connection
        out = self.avgpool(out).squeeze(-1)
        return self.fc(out)
```

## 2. 비지도 학습: VAE를 이용한 이상 징후 탐지
현장에서는 모든 종류의 불량(라벨)을 미리 확보하기 어렵습니다. 따라서 '정상' 파형의 분포를 **Variational Autoencoder (VAE)**로 학습한 뒤, 복원 오차(Reconstruction Error)를 기준으로 이상치를 판별합니다.

- **Encoder**: 압력 파형을 저차원 잠재 공간(Latent Space)으로 압축.
- **Decoder**: 잠재 변수로부터 원래의 파형을 복원.
- **Anomaly Score**: 입력 파형과 복원 파형의 MSE 차이가 임계값($\theta$)을 넘으면 불량으로 간주.

---

## 🛠️ 실무 팁: "Functional Data Analysis (FDA)"
- **Basis Expansion**: 파형을 수만 개의 포인트로 처리하는 대신, B-spline이나 Fourier Basis 등을 사용하여 매끄러운 함수식으로 근사한 뒤 그 계수(Coefficients)를 모델의 입력으로 사용해 보세요. 계산 효율성과 노이즈 강인성이 획기적으로 향상됩니다.

---
- **[다음 단계: Part 3. 배치 간 농도 변화와 환경 변수 보정 전략](./Part_3_Train.md)**
- **[이전 단계: Part 1. Cavity 압력 파형 및 사이클 데이터 처리](./Part_1_Data.md)**
