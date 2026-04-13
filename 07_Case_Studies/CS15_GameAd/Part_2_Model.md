# CS15 Part 2. CTR Prediction Model: 클릭의 법칙을 설계하다

> **"광고와 게임의 추천은 0.1초의 짧은 시간 내에 수만 명의 경쟁 상대를 제치고 최선의 하나를 제안하는 고도의 의사결정 과정입니다."**

CTR(Click-Through Rate) 예측 모델의 고전이자 표준인 **Deep & Cross Network (DCN)**와 **DeepFM**은 변수 간의 비선형적 상호작용을 스스로 학습하는 데 최적화되어 있습니다.

---

## 1. Deep & Cross Network (DCN) v2

변수들을 인코딩한 뒤, 명시적으로 변수 간의 교차(Cross) 연산을 수행하는 레이어와 딥러닝 레이어(Deep)를 병렬로 배치합니다.

```python
import torch
import torch.nn as nn

class CrossNetwork(nn.Module):
    def __init__(self, input_dim, num_layers):
        super(CrossNetwork, self).__init__()
        self.num_layers = num_layers
        self.w = nn.ParameterList([nn.Parameter(torch.randn(input_dim, 1)) for _ in range(num_layers)])
        self.b = nn.ParameterList([nn.Parameter(torch.zeros(input_dim, 1)) for _ in range(num_layers)])

    def forward(self, x0):
        # x0: (Batch, Input_dim, 1)
        xl = x0
        for i in range(self.num_layers):
            # xl+1 = x0 * (xl^T * w) + b + xl
            dot_product = torch.matmul(xl.transpose(1, 2), self.w[i]) # (Batch, 1, 1)
            xl = x0 * dot_product + self.b[i] + xl
        return xl # 변수 간의 복합적인 상호작용이 인코딩된 출력
```

---

## 2. 플레이어 이탈 예측 (Churn Prediction)

게임 업계에서는 클릭률 못지않게 '이 사용자가 언제 게임을 그만둘지'를 맞히는 것이 중요합니다. 시계열과 부스팅 모델을 섞어 활용합니다.

```python
from xgboost import XGBClassifier

def train_churn_model(X_train, y_train):
    # 최근 7일간의 로그인 횟수, 평균 플레이 시간, 아이템 구매 빈도 등을 입력
    model = XGBClassifier(
        n_estimators=500,
        max_depth=6,
        learning_rate=0.05,
        scale_pos_weight=5 # 이탈자(1)가 적으므로 가중치 부여
    )
    model.fit(X_train, y_train)
    return model
```

---

## 🛠️ 실무 팁: "수익을 극대화하는 모델링"

- **Click vs Conversion**: 광고를 클릭하는 것과 실제로 물건을 사거나 게임을 설치하는 것(CVR)은 별개입니다. 두 목표를 함께 학습하는 **Multi-Task Learning (MTL)** 구조를 통해 "클릭만 하고 나가는 사용자"를 걸러내고 진성 가입자를 확보하세요.
- **Attention Over Sequence**: 사용자가 마지막으로 플레이한 5개의 게임 모드는 현재의 취향을 가장 잘 나타냅니다. 고정된 통계값 대신 사용자의 행동 시퀀스에 **Self-attention**을 적용하여 현재의 "기분"을 모델에 반영하세요.
- **Latency Budget**: 광고는 100ms 이내에 결과를 내놓아야 합니다. 너무 무거운 Transformer보다는 효율적인 MLP 기반의 **DIN (Deep Interest Network)** 같은 모델이 현업에서 더 선호되는 이유입니다.

---
- **[다음 단계: Part 3. LTV & Churn Prediction](./Part_3_Train.md)**
- **[이전 단계: Part 1. Ad Log & Feature Interaction](./Part_1_Data.md)**
