# CS04 Part 2. Architecture for PdM: 수명과 이상을 보는 아키텍처

> **"지나온 시간을 기억하는 모델(LSTM)과, 평범함을 학습하는 모델(Autoencoder)이 설비를 지킵니다."**

예지 보전 모델은 목적에 따라 두 가지로 나뉩니다.
1. **Regression Model (LSTM)**: 고장까지 몇 시간이 남았는지(RUL) 예측.
2. **Anomaly Detection (Autoencoder)**: 평소와 다른 징후를 즉시 포착.

---

## 1. 수명 예측용 LSTM (Remaining Useful Life)

시계열 센서 데이터의 과거 패턴을 기억하여 미래의 고장 시점을 맞히는 구조입니다.

```python
import torch
import torch.nn as nn

class RULPredictor(nn.Module):
    def __init__(self, input_dim=4, hidden_dim=64, num_layers=2):
        super(RULPredictor, self).__init__()
        # 1. 시계열 특징 추출 LSTM
        self.lstm = nn.LSTM(input_dim, hidden_dim, num_layers, batch_first=True)
        
        # 2. 수명 예측용 MLP
        self.fc = nn.Sequential(
            nn.Linear(hidden_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 1) # 남은 시간(단일 값) 출력
        )

    def forward(self, x):
        # x: [Batch, Sequence_length, Features]
        out, _ = self.lstm(x)
        
        # 마지막 타임 스텝의 정보만 활용
        last_out = out[:, -1, :]
        return self.fc(last_out)

# model = RULPredictor()
# rul_pred = model(torch.randn(1, 50, 4)) # 50개 시점, 4개 변수
```

---

## 2. 이상 탐지용 Autoencoder

정상 데이터의 특징만 학습하여, 이상한 데이터가 들어오면 다시 복구하지 못하는(복구 오차가 큰) 성질을 이용합니다.

```python
class AnomalyAutoencoder(nn.Module):
    def __init__(self, input_dim=10):
        super(AnomalyAutoencoder, self).__init__()
        # Encoder: 압축
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 16)
        )
        # Decoder: 복원
        self.decoder = nn.Sequential(
            nn.Linear(16, 32),
            nn.ReLU(),
            nn.Linear(32, input_dim)
        )

    def forward(self, x):
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded

# ae_model = AnomalyAutoencoder(input_dim=4)
```

---

## 🛠️ 실무 팁: 모델의 복잡도 조절

- **Vanishing Gradient**: 시계열이 너무 길어지면(예: 1,000 Step 이상) LSTM도 정보를 잊습니다. 이럴 때는 `CNN-LSTM` 하이브리드 구성을 쓰거나 `Attention` 메커니즘을 도입하세요.
- **Bottleneck Size**: 오토인코더의 중간 레이어(Bottleneck)가 너무 크면 이상 데이터까지 다 잘 복구해버려서(Overfitting) 이상 탐지가 안 됩니다. 충분히 작게 압축하세요.

---
- **[다음 단계: Part 3. Maintenance Loss & Engine](./Part_3_Train.md)**
- **[이전 단계: Part 1. Sensor Denoising & Alignment](./Part_1_Data.md)**
