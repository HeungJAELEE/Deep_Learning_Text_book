# Case 2.5 Part 2. 연주 모델: 시공간 히트맵 동역학 모델링 (ConvLSTM)

연주 공정의 온도 변화는 특정 지점의 수치보다 **'열이 어떻게 이동하는가(Heat Flow)'**를 파악하는 것이 품질과 안전 면에서 훨씬 중요합니다. 이를 위해 공간적 정보와 시간적 정보를 동시에 처리하는 **ConvLSTM** 모델을 활용합니다.

## 1. ConvLSTM: 공간 계층과 시간 계층의 결합
일반 LSTM은 격자형 센서의 위치 관계(위/아래/좌/우 센서의 상관관계)를 무시합니다. ConvLSTM은 LSTM 내부의 행렬 연산을 컨볼루션(Convolution) 연산으로 대체하여 온도 히트맵의 '영상적 특성'을 학습합니다.

- **입력**: $T$ 시간 동안의 $H \times W$ 온도 히트맵 시퀀스.
- **출력**: 향후 $k$ 초 뒤의 온도 히트맵 예측치.

```python
import torch.nn as nn

class MoldHeatMapModel(nn.Module):
    def __init__(self):
        super(MoldHeatMapModel, self).__init__()
        # ConvLSTM 레이어: 공간적 인접 센서 간의 열 전파 특성 학습
        self.conv_lstm = nn.Conv2d(in_channels=1, out_channels=16, 
                                   kernel_size=3, padding=1)
        # ... (LSTM 셀 구조 생략) ...
        self.output_layer = nn.Conv2d(16, 1, kernel_size=1)

    def forward(self, x):
        # x shape: (Batch, Seq_len, 1, Height, Width)
        # 시공간 특징 추출 과정
        out = self.conv_lstm(x) 
        return self.output_layer(out)
```

## 2. GNN (Graph Neural Networks) 도입 제안
센서의 배치가 완벽한 격자(Grid)가 아니거나, 몰드의 곡률에 따라 거리가 다를 경우 센서를 노드(Node)로, 물리적 거리를 엣지(Edge)로 정의하는 **GNN** 접근 방식이 더 정확할 수 있습니다.
- **Message Passing**: 인접한 열전대 센서들끼리 온도 정보를 주고받으며 몰드 전체의 열평형 상태를 계산합니다.

---

## 🛠️ 실무 팁: "Multimodal Fusion"
- **Auxiliary Inputs**: 히트맵 데이터(영상) 외에도 주조 속도(Casting Speed), 스토퍼 개도, 용강 성분(탄소 함량 등) 데이터를 모델의 Bottleneck 구간에 결합(Feature Fusion)하세요. 같은 온도 분포라도 주조 속도에 따라 그 결과가 완전히 달라지기 때문입니다.

---
- **[다음 단계: Part 3. 정상 상태와 과도 상태(Transient) 동역학 학습 전략](./Part_3_Train.md)**
- **[이전 단계: Part 1. 몰드 수위 및 격자형 온도 센서 데이터 처리](./Part_1_Data.md)**
