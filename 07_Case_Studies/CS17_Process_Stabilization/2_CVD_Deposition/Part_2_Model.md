# Case 2.2 Part 2. Hybrid 모델: 물리 지식과 데이터의 융합

> **"박막 증착은 복잡한 화학 반응입니다. 순수하게 데이터만으로 학습하기에는 데이터가 부족하거나 물리적 법칙에서 벗어난 예측을 할 수 있습니다. 물리 지식을 손실 함수에 녹여낸 Hybrid MLP가 필요합니다."**

## 1. Physics-Informed Neural Networks (PINN) 기반 Soft-sensor
증착 속도(Deposition Rate)는 가스 분압과 온도에 따른 아레니우스(Arrhenius) 공식을 따릅니다. 모델이 이 물리적 경향성을 준수하도록 손실 함수(Loss Function)를 설계합니다.

```python
import torch

def physics_informed_loss(y_pred, y_true, gas_flow, temp, alpha=0.1):
    """
    MAE Loss + 물리 법칙 위반에 대한 Penalty
    """
    mse_loss = torch.mean((y_pred - y_true)**2)
    
    # 예시: 온도가 올라가면 증착 속도가 증가해야 함 (물리적 단조성 유지)
    # y_pred = f(temp, flow) -> dy/dtemp > 0 여부 확인
    physics_penalty = torch.mean(torch.relu(-torch.autograd.grad(y_pred.sum(), temp, create_graph=True)[0]))
    
    return mse_loss + alpha * physics_penalty
```

---

# Case 2.2 Part 3. 학습과 적응: 챔버 노후화 및 오염 대응

CVD 장비는 시간이 지남에 따라 내부 벽면에 코팅이 쌓여 전기적/열적 특성이 변합니다. 이를 '챔버 에이징(Chamber Aging)'이라 하며, 모델이 이를 실시간으로 반영해야 합니다.

## 1. 베이지안 온라인 업데이트 (Bayesian Online Update)
- **방법**: 고정된 모델을 사용하는 대신, 새로운 배치가 완료될 때마다 **베이지안 기법**을 활용하여 모델의 가중치를 미세하게 업데이트합니다.
- **적응성**: 최신 데이터에 더 높은 가중치를 부여하여, 설비의 노후화로 인한 성능 저하를 방어합니다.

---

## 🛠️ 실무 팁: "불량 데이터의 희소성"
- **Synthetic Data Generation**: 실제 현장에서 코팅 불량 데이터는 매우 적습니다. CFD(Computational Fluid Dynamics) 시뮬레이션 데이터를 활용하여 모델의 초기 가중치를 학습(Pre-training)시킨 후, 현장 데이터로 미세 조정(Fine-tuning)하는 전략을 추천합니다.
- **Sensor Drift Detection**: 챔버 내 온도 센서 자체가 노후화되어 거짓 값을 보낼 수 있습니다. 여러 개의 히터 온도 데이터 간의 상관성을 상시 체크하여 센서 고장을 먼저 걸러내야 합니다.

---
- **[다음 단계: Part 4. 증착 균일도 평가와 Cp/Cpk](./Part_4_Eval.md)**
- **[이전 단계: Part 1. CVD 공정 데이터 프로파일링](./Part_1_Data.md)**
