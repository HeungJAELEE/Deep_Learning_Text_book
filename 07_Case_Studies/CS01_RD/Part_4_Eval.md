# CS01 Part 4. Evaluation & Visualization: 물리 정합성의 증명

> **"R&D AI는 맞히는 것보다, 왜 그렇게 예측했는지 물리적으로 입증하는 것이 더 중요합니다."**

이 파트에서는 AI 예측 결과가 물리 법칙을 얼마나 잘 따르는지(Physics Consistency)를 수치화하고 시각화하는 기법을 다룹니다.

---

## 1. 예측값 및 물리 잔차(Residual) 시각화

PINNs의 경우 예측 결과 필드와 함께, 물리 방정식이 가장 안 맞는 영역(Hard region)을 시각화하는 것이 현업 엔지니어를 설득하는 강력한 무기입니다.

```python
import matplotlib.pyplot as plt
import numpy as np

def visualize_results(coords, preds, residuals):
    """
    coords: [N, 2] (x, t)
    preds: [N, 1] (u_pred)
    residuals: [N, 1] (pde_error)
    """
    x = coords[:, 0].detach().numpy()
    t = coords[:, 1].detach().numpy()
    u = preds[:, 0].detach().numpy()
    err = residuals[:, 0].detach().numpy()

    fig, ax = plt.subplots(1, 2, figsize=(12, 5))
    
    # 1. 예측 필드 시각화
    sc1 = ax[0].scatter(x, t, c=u, cmap='jet')
    ax[0].set_title('AI Prediction Field (u)')
    plt.colorbar(sc1, ax=ax[0])

    # 2. 물리 방정식 오차(잔차) 시각화
    sc2 = ax[1].scatter(x, t, c=np.abs(err), cmap='hot')
    ax[1].set_title('PDE Residual |u_t - k*u_xx|')
    plt.colorbar(sc2, ax=ax[1])
    
    plt.tight_layout()
    plt.show()

# Dummy Data 기반 호출 (예시)
# visualize_results(coords, preds, pde_res)
```

---

## 2. 물성치 예측 오차 분석 (R2 및 Error Bound)

Material GNN이나 배터리 수명 예측 등의 회귀 모델에서는 오차 범위(Error Bound)를 제시해야 합니다.

```python
from sklearn.metrics import r2_score

def evaluate_regressor(y_true, y_pred):
    r2 = r2_score(y_true, y_pred)
    relative_err = np.mean(np.abs(y_true - y_pred) / (np.abs(y_true) + 1e-8)) * 100
    
    print(f"R2 Score: {r2:.4f}")
    print(f"Mean Relative Error: {relative_err:.2f}%")
    
    # Parity Plot (True vs Pred)
    plt.figure(figsize=(6, 6))
    plt.scatter(y_true, y_pred, alpha=0.5)
    plt.plot([y_true.min(), y_true.max()], [y_true.min(), y_true.max()], 'r--')
    plt.xlabel('Measured Value')
    plt.ylabel('AI Predicted Value')
    plt.title('Parity Plot')
    plt.show()

# evaluate_regressor(actual_values, predicted_values)
```

---

## 🛠️ 실무 팁: Physics Loyalty Metrics

- **PDE Loss Threshold**: `Part 3`에서 계산한 Physics Loss가 `1e-4` 이하로 떨어져야 "물리 법칙을 어느 정도 수용했다"고 판단합니다.
- **Extreme Case Test**: 데이터가 있는 영역만 잘 맞히는지 확인하기 위해, 훈련 영역 밖(Extrapolation)에서의 물리 잔차를 확인하여 모델의 견고함을 테스트하세요.

---
- **[다음 단계: Part 5. Advanced Optimization](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Training & Loss Logic](./Part_3_Train.md)**
