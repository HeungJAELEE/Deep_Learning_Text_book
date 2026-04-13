# CS13 Part 2. Recommendation Model: 어텐션이 취향을 낚아채다

> **"사용자와 아이템의 단순한 결합(Matrix Factorization)을 넘어, 딥러닝은 수만 개의 변수가 복잡하게 얽힌 '클릭의 이유'를 밝혀냅니다."**

미디어 추천의 핵심 모델 중 하나인 **DeepFM**은 변수 간의 저차원적 상호작용(FM)과 고차원적 비선형 특징(Deep)을 동시에 학습하여 클릭률(CTR)을 예측합니다.

---

## 1. DeepFM 아키텍처 구조

사용자 특징(나이, 선호 장르)과 아이템 특징(장르, 배우, 감독)을 결합하여 분석합니다.

```python
import torch
import torch.nn as nn

class DeepFM(nn.Module):
    def __init__(self, field_dims, embed_dim=16, mlp_dims=(128, 64)):
        super(DeepFM, self).__init__()
        # 1. Embedding Layer: 범주형 특징을 연속 벡터로 변환
        self.embedding = nn.ModuleList([
            nn.Embedding(dim, embed_dim) for dim in field_dims
        ])
        
        # 2. FM Part: 변수 간 2차 상호작용 (Cross Features)
        self.fm = FactorizationMachineModel()
        
        # 3. Deep Part: 다층 퍼셉트론 (Non-linear Patterns)
        input_dim = len(field_dims) * embed_dim
        self.mlp = nn.Sequential(
            nn.Linear(input_dim, mlp_dims[0]),
            nn.ReLU(),
            nn.Linear(mlp_dims[0], mlp_dims[1]),
            nn.ReLU(),
            nn.Linear(mlp_dims[1], 1)
        )

    def forward(self, x):
        # x: (Batch, Num_fields)
        embed_x = [self.embedding[i](x[:, i]) for i in range(x.shape[1])]
        embed_x = torch.stack(embed_x, dim=1)
        
        # FM과 MLP 결과의 결합
        fm_out = self.fm(embed_x)
        mlp_out = self.mlp(embed_x.view(x.shape[0], -1))
        
        return torch.sigmoid(fm_out + mlp_out)
```

---

## 2. Multi-Objective Learning (복합 목표 학습)

단순히 클릭할지 뿐만 아니라, **'시청을 끝까지 할지(Watch Time)'**와 **'좋아요를 누를지'**를 동시에 예측하여 최적의 추천 후보를 정렬합니다.

```python
# [Conceptual Logic]
# Loss = w1 * BCELoss(Click) + w2 * MSELoss(WatchTime) + w3 * BCELoss(Like)
```

---

## 🛠️ 실무 팁: "정확도를 넘어서는 모델링"

- **Two-Tower Model**: 유튜브에서 사용하는 방식으로, 사용자 정보와 아이템 정보를 각각 별도의 신경망(Tower)으로 처리한 뒤 마지막에 내적(Dot Product)합니다. 이 구조는 수만 개의 아이템을 실시간으로 검색할 때 매우 효율적입니다.
- **DCN (Deep & Cross Network)**: 변수 간의 명시적인 교차 연산을 수행하는 Cross Network를 추가하세요. "SF 장르 + 30대 남성"과 같은 특정 조합의 영향력을 더 명확하게 잡아낼 수 있습니다.
- **Regularization**: 추천 데이터는 매우 성기기(Sparse) 때문에 오버피팅되기 쉽습니다. Dropout이나 L2 정규화를 강하게 적용하고, 임베딩 차원을 너무 크게 가져가지 않는 것이 실무적인 지혜입니다.

---
- **[다음 단계: Part 3. Sequence Modeling (BERT4Rec)](./Part_3_Train.md)**
- **[이전 단계: Part 1. User Interaction & Implicit Feedback](./Part_1_Data.md)**
