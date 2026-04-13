# CS02 Part 3. APC & Control Logic: 지능형 공정 제어

> **"AI의 예측 결과를 기반으로 다음 제품의 공정 조건을 '자동'으로 보정합니다."**

이 파트에서는 가상 계측(VM) 모델의 예측값과 목표값(Target) 사이의 오차를 계산하고, 이를 다음 공정에 반영하여 품질 편차를 최소화하는 **Advanced Process Control (APC)** 로직을 구현합니다.

---

## 1. APC Feedback Control 알고리즘

가장 널리 쓰이는 계통 제어 방식 중 하나인 '적응형 보정(Adaptive Correction)' 로직을 설계합니다.

```python
class APCController:
    def __init__(self, target_value, gain=0.6, safety_limit=2.0):
        """
        target_value: 도달해야 할 목표 품질 값
        gain: 보정 강도 (0~1 사이, 급격한 변화를 막기 위해 보통 0.5~0.8 설정)
        safety_limit: 파라미터 보정의 최대 허용 범위 (안전 장치)
        """
        self.target = target_value
        self.gain = gain
        self.limit = safety_limit

    def calculate_correction(self, predicted_value):
        """
        VM 모델에서 나온 예측값 기반 보정치 산출
        """
        # 1. 오차(Error) 계산
        error = predicted_value - self.target
        
        # 2. 보정값 계산 (오차의 역방향으로 Gain만큼 곱함)
        adjustment = -1.0 * error * self.gain
        
        # 3. 안전 가드레일 적용 (급격한 기계 동작 방지)
        if adjustment > self.limit: adjustment = self.limit
        if adjustment < -self.limit: adjustment = -self.limit
        
        return adjustment

# 컨트롤러 설정 (목표 두께 100nm)
apc = APCController(target_value=100.0, gain=0.7)
# VM이 다음 제품이 105nm가 될 것으로 예측했다면
adj_val = apc.calculate_correction(predicted_value=105.0)
print(f"Apply Correction to Heater/Pressure: {adj_val:.2f}")
```

---

## 2. 실시간 공정 최적화 (APC Optimizer)

보정값이 하나가 아니라 여러 파라미터를 복합적으로 조절해야 할 때 사용하는 최적화 기반 제어 로직입니다.

```python
import numpy as np
from scipy.optimize import minimize

def apc_multi_optimizer(current_params, target_quality, vm_model):
    """
    여러 센서 값을 조절하여 목표 품질에 가장 가깝게 만드는 파라미터 조합 탐색
    """
    def objective(params):
        # 파라미터 변화에 따른 품질 예측값 계산 (VM 모델 활용)
        pred = vm_model.predict(np.array([params]))
        return (pred - target_quality)**2 + 0.1 * np.sum((params - current_params)**2)

    # 파라미터 범위 제한 (Boundary)
    bounds = [(190, 210), (45, 55), (25, 35)] # Temp, Press, Flow
    
    res = minimize(objective, current_params, bounds=bounds)
    return res.x

# next_optimal_params = apc_multi_optimizer(current_vals, 100.0, vm_engine)
```

---

## 🛠️ 실무 팁: APC 도입 시 주의사항

- **Dead Time (지연 시간)**: 보정값을 적용한 효과가 실제로 나타나기까지의 시차를 고려해야 합니다. 이를 고려하지 않으면 제어 루프가 진동(Oscillation)할 수 있습니다.
- **Human-in-the-Loop**: 초기 도입 시에는 AI가 계산한 보정치를 엔지니어가 승인(Approve)해야만 설비에 반영되는 'Semi-Auto' 모드로 신뢰를 쌓으세요.

---
- **[다음 단계: Part 4. RCA & XAI Analysis](./Part_4_Eval.md)**
- **[이전 단계: Part 2. VM & Prediction Architecture](./Part_2_Model.md)**
