# Case 1.1 Part 2. 소재 모델: 결정 구조 GNN (CGCNN) 설계

원자들이 3차원 공간에서 어떻게 배열되어 있는지를 이해하기 위해, 범용적인 CNN 대신 결정 구조에 특화된 **CGCNN (Crystal Graph Convolutional Neural Networks)** 아키텍처를 주로 사용합니다.

## 1. 아키텍처 핵심: 결정 그래프 컨볼루션
일반적인 그래프 신경망과 달리, 소재용 GNN은 원자 간의 **거리(Distance)** 정보를 엣지에 포함하여 학습합니다.
- **Message Passing**: 각 원자(Node)는 인접한 원자들로부터 화학적 특징 정보를 전달받습니다. 이때 원자 사이의 결합 거리와 결합 종류에 따라 전달되는 정보의 강도가 조절됩니다.
- **Update Rule**: 전달받은 정보를 통합하여 해당 원자의 '공간적 상태'를 업데이트합니다. 이 과정을 여러 층(Layer) 거치면서 원층 단위의 결합뿐 아니라 분자 단위의 패턴까지 인식하게 됩니다.

```python
import torch.nn as nn
from torch_geometric.nn import CGConv, global_mean_pool

class AlloyGNN(nn.Module):
    def __init__(self, node_dim, edge_dim):
        super(AlloyGNN, self).__init__()
        # CGConv: 결정 구조의 노드와 엣지 정보를 동시에 처리하는 레이어
        self.conv1 = CGConv(node_dim, edge_dim)
        self.conv2 = CGConv(node_dim, edge_dim)
        
        # 전결합층: 최종 강도 값을 예측
        self.fc = nn.Linear(node_dim, 1)

    def forward(self, data):
        x, edge_index, edge_attr, batch = data.x, data.edge_index, data.edge_attr, data.batch
        
        # 그래프 컨볼루션 수행
        x = self.conv1(x, edge_index, edge_attr).relu()
        x = self.conv2(x, edge_index, edge_attr).relu()
        
        # Global Pooling: 모든 원자의 정보를 하나의 벡터로 요약
        x = global_mean_pool(x, batch)
        
        return self.fc(x)
```

## 2. 전역 풀링 (Global Pooling)의 중요성
결정 구조 내에는 수천 개의 원자가 존재할 수 있습니다. 이를 하나의 물성(Strength)으로 연결하기 위해서는 '요약' 과정이 필요합니다.
- **Global Attention Pooling**: 균일한 평균(Mean)보다는 물성에 더 큰 영향을 주는 원자(예: 합금 내 불순물 원자나 특정 격자 결함 부위)에 더 높은 가중치를 주어 벡터화합니다.

---

## 🛠️ 실무 팁: "Latent Space의 물리적 의미"
- **Embedding Analysis**: 학습된 GNN 모델의 중간층 벡터를 시각화(t-SNE)해 보세요. 비슷한 물성을 가진 합금들이 공간상에서 유클리드 거리상 가깝게 모여 있는지 확인하면 모델이 물리적인 유사성을 제대로 학습했는지 검증할 수 있습니다.

---
- **[다음 단계: Part 3. 가상 환경에서의 능동 학습(Active Learning) 전략](./Part_3_Train.md)**
- **[이전 단계: Part 1. 원자 구조의 그래프 변환 및 데이터 전처리](./Part_1_Data.md)**
