# CS12 Part 3. Graph Intelligence: 거래의 네트워크를 추적하다

> **"지능형 범죄는 혼자 움직이지 않습니다. 수십 명의 명의를 돌려 대규모로 자금을 세탁하는 '사기 조직(Fraud Ring)'을 잡으려면, 거래의 '관계'를 분석하는 그래프 기술이 필요합니다."**

전통적인 머신러닝이 한 건의 결제에 집중한다면, **Graph Neural Networks (GNN)**는 송금인과 수취인 사이의 네트워크 구조를 학습하여 자금 세탁이나 조직적인 부정 수급을 잡아냅니다.

---

## 1. 거래 관계 그래프 구축 (Heterogeneous Graph)

사용자(Node)와 상점(Node), 그리고 그들 사이의 결제(Edge)를 그래프 구조로 정의합니다.

```python
import torch
from torch_geometric.data import HeteroData

def create_transaction_graph(users, transactions):
    data = HeteroData()
    
    # 1. 노드 정의 (사용자, 상점)
    data['user'].x = torch.tensor(users.features, dtype=torch.float)
    data['merchant'].x = torch.tensor(merchants.features, dtype=torch.float)
    
    # 2. 엣지 정의 (사용자 -> 상점 결제)
    edge_index = torch.tensor(transactions[['user_idx', 'merchant_idx']].values.T, dtype=torch.long)
    data['user', 'pays', 'merchant'].edge_index = edge_index
    
    # 결제 금액 등을 엣지의 특성으로 추가
    data['user', 'pays', 'merchant'].edge_attr = torch.tensor(transactions['amount'].values, dtype=torch.float)
    
    return data
```

---

## 2. GraphSAGE / GAT를 이용한 이상 징후 전파

범죄자와 연결된 계좌는 범죄 계좌일 확률이 높다는 논리(Homophily)를 학습합니다.

```python
from torch_geometric.nn import SAGEConv

class FraudGNN(torch.nn.Module):
    def __init__(self, in_channels, hidden_channels, out_channels):
        super(FraudGNN, self).__init__()
        # 이웃 노드의 정보를 취합(Aggregate)하는 레이어
        self.conv1 = SAGEConv(in_channels, hidden_channels)
        self.conv2 = SAGEConv(hidden_channels, out_channels)

    def forward(self, x, edge_index):
        # 메시지 패싱(Message Passing)을 통해 주변 네트워크 특성 흡수
        x = self.conv1(x, edge_index).relu()
        x = self.conv2(x, edge_index)
        return x
```

---

## 🛠️ 실무 팁: "관계가 말해주는 패턴"

- **Fraud Ring Detection**: 특정 상점으로 수백 명의 신규 가입자가 동시에 결제하고, 다시 특정 계좌로 자금이 모이는 '스타(Star) 구조'나 '사이클(Cycle) 구조'를 찾는 데 GNN은 압도적인 성능을 보입니다.
- **Node Classification vs Link Prediction**: "이 계좌가 대포통장인가?"를 맞히는 **노드 분류**와 "이 두 송금 사이에 숨겨진 연결고리가 있는가?"를 찾는 **링크 예측**을 함께 활용하세요.
- **Dynamic Graphs**: 범죄 조직은 수시로 계좌를 바꿉니다. 정적인 그래프가 아니라 실시간으로 추가되는 거래 엣지를 반영하는 **Temporal Graph Network (TGN)**를 고려하면 대응 속도가 비약적으로 빨라집니다.

---
- **[다음 단계: Part 4. Precision-Recall in High Stake](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Tabular Deep Learning Models](./Part_2_Model.md)**
