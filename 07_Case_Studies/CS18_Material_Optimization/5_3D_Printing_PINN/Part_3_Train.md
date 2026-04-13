# Case 1.5 Part 3. 공정 학습: 데이터 손실과 물리 손실의 하이브리드 최적화

PINN 모델의 학습은 단순한 정답 맞추기를 넘어, **"물리 법칙이라는 규칙을 지키면서 정답에 가까워지는 과정"**입니다. 이를 위해 세 가지 종류의 손실 함수(Loss Function)를 동시에 최적화합니다.

## 1. 하이브리드 손실 함수 (Hybrid Loss)
$$Loss_{Total} = \lambda_1 Loss_{Data} + \lambda_2 Loss_{Physics} + \lambda_3 Loss_{BC}$$

1. **$Loss_{Data}$ (관측 데이터 손실)**: 실제 실험기나 정밀 시뮬레이션(FEM)에서 얻은 데이터값과 신경망 출력값 사이의 오차(MSE)입니다.
2. **$Loss_{Physics}$ (물리 잔차 손실)**: 신경망 출력값이 열전달 방정식($\rho C_p T_t - k\nabla^2 T = Q$)을 얼마나 잘 만족하는지 계산합니다. 데이터가 없는 곳에서도 이 오차를 줄임으로써 물리적 타당성을 확보합니다.
3. **$Loss_{BC}$ (경계 조건 손실)**: 프린터 바닥판의 고정 상태나 공기 중으로의 열 방출 법칙을 잘 따르는지 확인합니다.

## 2. 배치 샘플링: Collocation Points
PINN의 독특한 점은 정답이 없는 지점에서도 학습이 가능하다는 것입니다.
- **Data Points**: 정답(Label)이 있는 지점.
- **Collocation Points**: 3D 모델 내부 공간 전체에서 무작위로 추출한 지점들. 이곳에서는 라벨 없이 소프트웨어가 '물리 법칙(PDE) 준수 여부'만 체크하며 학습합니다.

## 3. 학습 프로세스 실무 (Pytorch 가중치 조절)
```python
# 물리 잔차(Residual) 계산 예시
def compute_physics_loss(model, x, y, z, t):
    # 자동 미분을 통해 미분값 추출
    T = model(x, y, z, t)
    T_t = torch.autograd.grad(T, t, grad_outputs=torch.ones_like(T), create_graph=True)[0]
    T_xx = torch.autograd.grad(T, x, grad_outputs=torch.ones_like(T), create_graph=True)[0]
    # ... (생략) ...
    
    # 열 방정식 잔차 (f = T_t - k*T_xx - Q)
    f = T_t - k * T_xx - heat_source
    return torch.mean(f**2)
```

---

## 🛠️ 실무 팁: "Dynamic Weight Balancing"
- **Loss Balancing**: 학습 초기에는 물리 손실($Loss_{Physics}$)이 너무 커서 모델이 정답 데이터를 무시하는 경향이 있습니다. 이때는 `LR-Annealing` 기법을 사용하여 데이터 손실과 물리 손실의 가중치를 학습 단계별로 자동 조절해 보세요. 모델이 먼저 물리적 뼈대를 잡고 나서 데이터의 세부 패턴을 맞추도록 유도하는 것이 학습 성공의 핵심입니다.

---
- **[다음 단계: Part 4. 유한요소해석(FEM) 결과와의 정합성 검증](./Part_4_Eval.md)**
- **[이전 단계: Part 2. 신경망에 물리 방정식(PDE)을 녹여내는 PINN 모델 설계](./Part_2_Model.md)**
