# CS09 Part 2. Forecasting Model: 설비의 수명을 짐작하다

> **"과거의 72시간 데이터는 설비가 앞으로 24시간을 더 버틸 수 있을지 말해줍니다. AI는 눈에 보이지 않는 피로도(Fatigue)를 숫자로 읽어냅니다."**

플랜트 운영의 핵심 모델 중 하나는 **RUL (Remaining Useful Life, 잔여 유효 수명) 예측**입니다. 현재의 성능 저하 추세를 보고 언제 부품을 갈아야 할지 미리 아는 것이 목표입니다.

---

## 1. LSTM 기반 시계열 예측 모델

장기적인 패턴(Seasonality)과 단기적 변동을 동시에 학습하는 데 최적화된 LSTM 구조를 사용합니다.

```python
import torch
import torch.nn as nn

class PlantRULModel(nn.Module):
    def __init__(self, input_dim, hidden_dim=128, num_layers=2):
        super(PlantRULModel, self).__init__()
        # 시계열 데이터를 처리하는 LSTM 레이어
        self.lstm = nn.LSTM(input_dim, hidden_dim, num_layers, batch_first=True, dropout=0.2)
        
        # 마지막 시점의 출력을 이용해 잔여 수명(RUL) 예측
        self.regressor = nn.Sequential(
            nn.Linear(hidden_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 1) # 예측값: 남은 시간(단위: Hour 또는 Cycle)
        )

    def forward(self, x):
        # x: (Batch, Sequence_length, Features)
        lstm_out, _ = self.lstm(x)
        # 마지막 타임스텝의 Hidden State만 사용 (Many-to-One)
        last_time_step = lstm_out[:, -1, :]
        return self.regressor(last_time_step)
```

---

## 2. Sliding Window 데이터 생성

연속적인 센서 스트림을 AI 모델이 학습 가능한 '토막(Sequence)'으로 자르는 과정입니다.

```python
def create_sequences(data, seq_length):
    """
    data: (Total_steps, Features)
    seq_length: 분석할 과거 시점의 길이 (예: 50 step)
    """
    sequences = []
    targets = []
    for i in range(len(data) - seq_length):
        seq = data[i : i + seq_length]
        label = data[i + seq_length] # 다음 시점의 상태 혹은 지정된 RUL
        sequences.append(seq)
        targets.append(label)
    return np.array(sequences), np.array(targets)
```

---

## 🛠️ 실무 팁: "고장 데이터가 부족할 때"

- **Transfer Learning**: 실제 공장에서 설비가 완전히 망가질 때까지 기다려 데이터를 모으는 것은 매우 비쌉니다. NASA의 **C-MAPSS** 같은 공개된 엔진 시뮬레이션 데이터셋으로 먼저 학습시킨 뒤, 실제 설비 데이터로 **미세 조정(Fine-tuning)** 하는 전략이 실무의 정석입니다.
- **Attention Mechanism**: 특정 시점의 데이터(예: 어제 새벽의 갑작스러운 전력 피크)가 고장의 결정적 원인일 수 있습니다. Transformer의 **Attention**을 도입하여 모델이 중요한 시점에 더 집중하게 만들면 성능이 크게 오릅니다.

---
- **[다음 단계: Part 3. Anomaly Detection Training](./Part_3_Train.md)**
- **[이전 단계: Part 1. Sensor Data Sync & Cleaning](./Part_1_Data.md)**
