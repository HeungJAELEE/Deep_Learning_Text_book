# Case 2.3 Part 2. CMP 모델: 변화점 탐지(CPD)와 딥러닝의 결합

CMP 공정의 핵심은 연마되는 '층'이 바뀌는 순간을 지연 없이 감지하는 것입니다. 이를 위해 통계적 **변화점 탐지(Change-point Detection, CPD)** 알고리즘과 맥락 파악에 강한 **LSTM/Transformer** 모델을 활용합니다.

## 1. 통계적 접근: PELT 알고리즘
PELT(Pruned Exact Linear Time)는 시계열 데이터에서 평균이나 분산이 급격히 변하는 지점을 통계적으로 찾아내는 강력한 방법입니다.

- **Objective Function**: $C(y_{t..s}) + \beta$ (Cost function + Penalty)
- **용도**: 과거 실적 데이터를 데이터베이스화하고, 신호 패턴의 변곡점을 자동으로 라벨링(Labeling)하는 용도로 사용됩니다.

## 2. 딥러닝 접근: 1D-CNN + Bi-LSTM
실시간 공정에서는 노이즈 속에서 층 변화의 '징후'를 먼저 포착해야 합니다.
- **1D-CNN**: 모터 전류 신호의 국소적인 주파수/진폭 패턴을 추출합니다.
- **Bi-LSTM**: 과거 신호의 흐름과 현재 상태를 비교하여 연마 중단 시점을 예측합니다.

```python
import torch.nn as nn

class CMP_EPD_Model(nn.Module):
    def __init__(self):
        super(CMP_EPD_Model, self).__init__()
        # 1D Conv를 통한 특징 추출
        self.conv = nn.Conv1d(in_channels=1, out_channels=32, kernel_size=3)
        # 양방향 LSTM을 통한 시계열 맥락 이해
        self.lstm = nn.LSTM(input_size=32, hidden_size=64, bidirectional=True, batch_first=True)
        # 종점 도래 확률 출력 (0~1)
        self.fc = nn.Linear(128, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        x = self.conv(x)
        out, _ = self.lstm(x)
        return self.sigmoid(self.fc(out[:, -1, :]))
```

---

## 🛠️ 실무 팁: "Online vs Offline"
- **Offline Labeling**: PELT나 Bayesian CPD를 사용하여 연말 후 사후 분석으로 정확한 중단 지점을 찾아 학습 데이터의 정답(Label)을 생성합니다.
- **Online Inference**: 딥러닝 모델은 실시간으로 들어오는 윈도우 데이터에 대해 `P(End-point)`를 계산하여 임계값(예: 0.95)을 넘는 순간 장비에 중단 신호를 보냅니다.

---
- **[다음 단계: Part 3. 신호 노이즈 제거 및 데이터 정규화 전략](./Part_3_Train.md)**
- **[이전 단계: Part 1. Spindle 전류 및 마찰 계수 데이터 처리](./Part_1_Data.md)**
