# CS01 Part 3. Training & Loss Logic: 물리학을 가르치는 법

> **"단순히 정답을 맞히는 것이 아니라, 자연의 섭리(방정식)를 따르도록 모델을 강제합니다."**

이 파트에서는 R&D AI의 핵심인 **'Physics Loss'**와 실험 횟수를 획기적으로 줄여주는 **'Bayesian 최적화'** 로직을 구현합니다.

---

## 1. Physics-Informed Loss (PDE Residual) 구현

PINNs의 핵심은 자동 미분(`autograd`)을 이용해 지배 방정식(예: Navier-Stokes, Heat Equation)의 잔차를 Loss로 정의하는 것입니다.

```python
import torch

def compute_physics_loss(model, coords):
    """
    Heat Equation 예시: du/dt - k * d^2u/dx^2 = 0
    coords: [N, 2] (column 0: x, column 1: t)
    """
    x = coords[:, 0:1]
    t = coords[:, 1:2]
    
    # 1. 모델 예측 u(x, t)
    u = model(torch.cat([x, t], dim=1))
    
    # 2. 자동 미분 (Autograd) 수행
    u_xt = torch.autograd.grad(u, [x, t], grad_outputs=torch.ones_like(u), create_graph=True)
    u_x = u_xt[0]
    u_t = u_xt[1]
    
    u_xx = torch.autograd.grad(u_x, x, grad_outputs=torch.ones_like(u_x), create_graph=True)[0]
    
    # 3. 물리 잔차 (PDE Residual) 계산
    k = 0.01 # 열전도 계수
    pde_residual = u_t - k * u_xx
    
    return torch.mean(pde_residual**2)

# 전체 Loss = Data Loss + Physics Loss
# total_loss = data_mse + alpha * compute_physics_loss(model, coords)
```

---

## 2. Bayesian Optimization 실무 로직

반도체 소자 설계나 공정 조건 최적화처럼 실험 비용이 클 때, 다음에 시도할 '최적의 한 점'을 추천받는 라이브러리 활용법입니다.

```python
from bayes_opt import BayesianOptimization

def target_function(p1, p2):
    """
    실험 결과 혹은 시뮬레이터 함수의 결과값 (Maximize 대상)
    p1: 온도, p2: 압력 등
    """
    # 실제 환경에선 여기서 시뮬레이터를 실행하거나 DB를 조회함
    return -(p1 - 2)**2 - (p2 - 3)**2 + 10 # 2, 3에서 최대인 가상 함수

# 1. 최적화 범위(Bounds) 설정
pbounds = {'p1': (0, 5), 'p2': (0, 7)}

# 2. 베이지안 객체 생성 및 실행
optimizer = BayesianOptimization(
    f=target_function,
    pbounds=pbounds,
    random_state=42,
)

# 3. 최적 지점 추천 및 탐색 (5회 초기화 후 10회 추천)
optimizer.maximize(init_points=5, n_iter=10)

print(f"Best Result: {optimizer.max}")
```

---

## 🧪 Quick Test: Loss 추적 연습

실제 학습 시에는 `Physics Loss`가 `Data Loss`보다 먼저 줄어들거나, 두 Loss 사이의 가중치(`alpha`) 균형을 맞추는 것이 매우 중요합니다.
- **Tip**: 처음에는 Data Loss만으로 1,000 Step 정도 Warm-up을 시킨 후 Physics Loss를 추가하면 수렴 속도가 훨씬 빠릅니다.

---
- **[다음 단계: Part 4. Evaluation & Visualization](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Model Architecture](./Part_2_Model.md)**
