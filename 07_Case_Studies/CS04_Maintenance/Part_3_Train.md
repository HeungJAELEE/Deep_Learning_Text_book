# CS04 Part 3. Maintenance Loss & Engine: 설비의 '건강검진' 루프

> **"수면 예측의 오차는 과감히 줄이고, 이상의 흔적은 예민하게 포착합니다."**

이 파트에서는 예지 보전에 특화된 Loss 함수인 **Log-Cosh Loss**와 비지도 학습의 핵심인 **재구성 오차(Reconstruction Error)** 학습 로직을 구현합니다.

---

## 1. RUL 예측용 Log-Cosh Loss

회귀(Regression) 문제에서 MSE보다 Outlier에 덜 민감하고, MAE보다 부드러운 미분성을 가지는 안정적인 손실 함수입니다.

```python
import torch

def log_cosh_loss(pred, target):
    """
    Log-Cosh Loss 공식: log(cosh(pred - target))
    """
    error = pred - target
    return torch.mean(torch.log(torch.cosh(error + 1e-12)))

# criterion = log_cosh_loss
# loss = criterion(model_output, actual_rul)
```

---

## 2. 이상 탐지 학습 엔진 (Reconstruction Error)

오토인코더는 입력과 똑같은 출력을 내도록 학습됩니다. '정상' 상태만 학습한 후, '이상' 상태가 들어왔을 때 발생하는 큰 오차값을 이상 점수(Anomaly Score)로 활용합니다.

```python
import torch.optim as optim

def train_anomaly_detector(model, train_loader, epochs=10):
    optimizer = optim.Adam(model.parameters(), lr=1e-3)
    criterion = nn.MSELoss() # 입력과 출력의 차이를 최소화
    
    model.train()
    for epoch in range(epochs):
        for data in train_loader:
            # 1. Forward
            reconstructed = model(data)
            
            # 2. Loss: 입력(data)과 복원된 결과(reconstructed)의 차이
            loss = criterion(reconstructed, data)
            
            # 3. Optimization
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
    return model

# ae_model = train_anomaly_detector(ae_model, normal_data_loader)
```

---

## 🛠️ 실무 팁: Early Stopping for Maintenance

- **Normal Data Only**: `Part 2`의 오토인코더는 오직 **정상 데이터**만으로 학습해야 합니다. 소량이라도 불량(이상) 데이터가 학습에 섞이면 모델이 이상 상태까지 "정상"으로 이해하는 오염(Contamination)이 발생합니다.
- **RUL Labeling**: 수명(RUL) 라벨은 가동 시간이 지남에 따라 선형적으로 감소하는 값(`Piecewise linear`)으로 설정하는 것이 물리적으로 타당합니다. (초기에는 수명이 일정하다가 특정 임계점 이후 급감하는 방식)

---
- **[다음 단계: Part 4. RUL Evaluation & Uncertainty](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Architecture for PdM (LSTM & AE)](./Part_2_Model.md)**
