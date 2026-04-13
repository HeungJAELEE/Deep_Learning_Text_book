# Case 1.5 Part 2. 공정 모델: 물리 정보를 결합한 신경망(PINN)의 원리

3D 프린팅의 열변형은 단순히 데이터의 패턴만으로는 예측하기 매우 어렵습니다. 복잡한 형상과 적층 경로 때문입니다. 이를 위해 신경망이 **열전달 방정식**과 **탄성 역학**이라는 물리 법칙을 직접 이해하면서 학습하도록 설계한 것이 **PINN(Physics-Informed Neural Networks)**입니다.

## 1. PINN의 아키텍처: AI + Physics
전통적인 딥러닝이 데이터($X, Y$)의 관계만 학습한다면, PINN은 신경망의 출력값이 물리 법칙(편미분 방정식, PDE)을 만족하는지 스스로 감시합니다.
1. **Input**: 시공간 좌표 ($x, y, z, t$).
2. **Hidden Layers**: 여러 층의 Dense Layer로 구성된 심층 신경망.
3. **Output**: 온도 ($T$) 및 각 좌표에서의 변위 ($u, v, w$).
4. **Differentiation (자동 미분)**: 신경망의 출력을 입력($x, t$ 등)에 대해 미분하여 물리 법칙에 필요한 미분값(예: $\frac{\partial T}{\partial t}, \nabla^2 T$)을 계산합니다.

## 2. 신경망이 학습하는 물리 법칙
3D 프린팅 공정 예측을 위해 모델은 아래와 같은 물리 지식을 '구속 조건'으로 가집니다.
- **Heat Equation (열전도 방정식)**: 투입된 레이저 에너지($Q$)가 열전도율($k$)에 따라 어떻게 퍼져나가는지 규정합니다.
- **Momentum Balance (운동량 보전)**: 열에 의한 팽창과 수축이 재료의 응력(Stress)과 어떻게 균형을 이루는지 정의합니다.
- **Boundary Conditions (경계 조건)**: 바닥판(Build Plate)의 고정 조건이나 표면 냉각(Convection) 법칙을 신경망에 주입합니다.

## 3. PINN 모델의 개념도
```python
# PINN의 뼈대 예시 (Pytorch 스타일)
import torch
import torch.nn as nn

class PINN_Model(nn.Module):
    def __init__(self, layers):
        super(PINN_Model, self).__init__()
        # 심층 신경망 (Input: x,y,z,t -> Output: T, u)
        self.net = nn.Sequential(
            nn.Linear(4, 50), nn.Tanh(),
            nn.Linear(50, 50), nn.Tanh(),
            nn.Linear(50, 50), nn.Tanh(),
            nn.Linear(50, 2) # T(온도), u(변위)
        )

    def forward(self, x, y, z, t):
        # 4개의 입력값을 묶어서 신경망 통과
        inputs = torch.cat([x, y, z, t], dim=1)
        return self.net(inputs)
```

## 4. 왜 PINN인가?
- **Data Efficiency**: 물리 법칙이 가이드라인 역할을 해주기 때문에, 아주 적은 양의 실험 데이터만으로도 매우 정확한 예측이 가능합니다.
- **Extrapolation**: 물리 법칙은 우주 어디서나 똑같으므로, 한 번도 출력해 보지 않은 완전히 새로운 디자인의 형상을 출력할 때도 '물리적으로 타당한' 변형 결과를 내놓습니다.

---

## 🛠️ 실무 팁: "Activation Function"
- **Tanh over ReLU**: PINN 모델에서는 활성화 함수로 `ReLU`보다 `Tanh`나 `Sin` 함수(SIREN)를 주로 사용합니다. 이는 물리 방정식을 풀기 위해 2차 미분($\nabla^2$)이 필요한데, ReLU는 2차 미분값이 0이 되어 물리 법칙을 제대로 전달할 수 없기 때문입니다.

---
- **[다음 단계: Part 3. 데이터 손실과 물리 손실의 하이브리드 최적화](./Part_3_Train.md)**
- **[이전 단계: Part 1. 적층 경로 및 3차원 형상 데이터의 특징](./Part_1_Data.md)**
