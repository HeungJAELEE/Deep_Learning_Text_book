# CS01 Part 2. Model Architecture: 물리 법칙과 그래프의 설계

> **"모델의 깊이가 아닌, 구조적 정합성이 R&D AI의 성능을 결정합니다."**

이 파트에서는 두 가지 핵심 모델 구조를 PyTorch로 직접 구현합니다.
1. **PINNs (Physics-Informed Neural Networks)**: 미분 연산이 가능한 심층 신경망.
2. **Material GNN (Graph Neural Network)**: 원자 간 상호작용을 학습하는 메시지 패싱 구조.

---

## 1. PINNs Model (Vanilla MLP for PDE)

PINNs는 기본적으로 MLP(Multi-Layer Perceptron) 구조를 가지지만, 활성화 함수로 상위 미분이 부드러운 `Tanh` 또는 `Sin`을 선호한다는 점이 다릅니다.

```python
import torch
import torch.nn as nn

class PINNNetwork(nn.Module):
    def __init__(self, input_dim=2, hidden_dim=64, output_dim=1):
        super(PINNNetwork, self).__init__()
        # 입력: (x, t), 출력: (u - 유동 속도 등)
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.Tanh(), # 미분 가능한 매끄러운 활성화 함수 필수
            nn.Linear(hidden_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.Tanh(),
            nn.Linear(hidden_dim, output_dim)
        )

    def forward(self, x):
        return self.net(x)

# 모델 초기화
pinn_model = PINNNetwork()
test_input = torch.randn(10, 2)
test_output = pinn_model(test_input)
print(f"PINNs Inference Output Shape: {test_output.shape}")
```

---

## 2. Material GNN Block (Message Passing)

원자 간의 에너지를 전파하는 GNN 블록을 `PyTorch Geometric` 인터페이스 형식으로 구현합니다.

```python
from torch_geometric.nn import GCNConv
import torch.nn.functional as F

class MaterialGNN(torch.nn.Module):
    def __init__(self, feature_dim=16, hidden_dim=64, num_classes=1):
        super(MaterialGNN, self).__init__()
        # 그래프 컨볼루션 레이어 (Message Passing)
        self.conv1 = GCNConv(feature_dim, hidden_dim)
        self.conv2 = GCNConv(hidden_dim, hidden_dim)
        
        # 선형 예측 레이어 (예: 밴드갭 에너지 예측)
        self.fc = nn.Linear(hidden_dim, num_classes)

    def forward(self, data):
        x, edge_index = data.x, data.edge_index
        
        # 1. 원자 특징 전파 (Layer 1)
        x = self.conv1(x, edge_index)
        x = F.relu(x)
        
        # 2. 원자 특징 전파 (Layer 2)
        x = self.conv2(x, edge_index)
        x = F.relu(x)
        
        # 3. 전체 그래프 특징 요약 (Global Pooling - 여기선 Mean)
        x = torch.mean(x, dim=0, keepdim=True)
        
        # 4. 물성치 예측
        return self.fc(x)

# 모델 초기화
gnn_model = MaterialGNN()
print(gnn_model)
```

---

## 🛠️ 실무 팁: 가중치 초기화 및 모델 깊이

1. **Xavier/Kaiming 초기화**: PINNs는 깊어질수록 PDE Loss 수렴이 어렵습니다. 초기에 출력이 너무 크지 않도록 주의해야 합니다.
2. **Skip-Connection**: R&D 도메인의 고성능 GNN 모델(예: SchNet, DimeNet)은 대부분 잔차 연결을 사용하여 깊은 원자 간의 관계를 학습합니다.
3. **Double Precision**: 시뮬레이션 급의 정밀도가 필요할 경우 `torch.float64` 사용을 검토하세요.

---
- **[다음 단계: Part 3. Training & Loss Logic](./Part_3_Train.md)**
- **[이전 단계: Part 1. Data Processing](./Part_1_Data.md)**
