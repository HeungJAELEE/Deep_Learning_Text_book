# CS01 Part 1. Data Processing: R&D 데이터의 정석

> **"물리학적 제약 조건을 수치화하고, 비정형 분자 구조를 AI가 이해할 수 있는 언어로 변환합니다."**

이 파트에서는 R&D 현장의 두 가지 핵심 데이터 처리 기법을 다룹니다.
1. **PINNs용 도메인 샘플링**: 물리 방정식(PDE)을 학습시키기 위한 공간-시간 좌표 생성.
2. **Materials GNN용 데이터화**: SMILES 문자열을 그래프 구조로 변환.

---

## 1. PINNs 도메인 데이터 생성 (Space-Time Sampling)

PINNs는 물리 실험 데이터가 아닌 '좌표' 위에서 물리 법칙을 학습합니다. 따라서 도메인 경계부(Boundary)를 정교하게 샘플링하는 것이 핵심입니다.

```python
import torch
import numpy as np

def generate_pinn_samples(n_internal=1000, n_boundary=200):
    # 1. 도메인 내부 샘플링 (Latin Hypercube Sampling 추천이나 여기선 Random 구현)
    # x: [0, 1], t: [0, 1]
    internal_coords = torch.rand((n_internal, 2), requires_grad=True)
    
    # 2. 경계 조건 (Boundary Condition) 데이터 생성
    # x=0, x=1 (벽면), t=0 (초기값)
    t_init = torch.zeros((n_boundary, 1))
    x_init = torch.rand((n_boundary, 1))
    bc_init = torch.cat([x_init, t_init], dim=1)
    
    x_boundary_0 = torch.zeros((n_boundary, 1))
    t_boundary = torch.rand((n_boundary, 1))
    bc_left = torch.cat([x_boundary_0, t_boundary], dim=1)
    
    return internal_coords, bc_init, bc_left

# 실행 예시
coords, init_bc, left_bc = generate_pinn_samples()
print(f"Internal Shape: {coords.shape}") # [1000, 2]
```

---

## 2. 분자 구조 그래프 전처리 (SMILES to Graph)

신소재 연구에서 가장 많이 쓰이는 SMILES 형식의 데이터를 `PyTorch Geometric`이 이해하는 그래프 입력을 변환합니다.

```python
from torch_geometric.data import Data
import torch

def smiles_to_graph(smiles_str, atom_features, adjacency):
    """
    SMILES: 'C1=CC=CC=C1' (벤젠 예시)
    실제 프로젝트에서는 RDKit 라이브러리를 사용하나, 
    여기선 뼈대 로직을 직접 구현합니다.
    """
    # 1. 노드 특징량 (원자 번호, 결합 수 등)
    # x: [전체 원자 수, 특징 차원]
    x = torch.tensor(atom_features, dtype=torch.float)
    
    # 2. 에지 리스트 (결합 정보)
    # edge_index: [2, 전체 결합 수 * 2] (양방향)
    edge_index = torch.tensor(adjacency, dtype=torch.long)
    
    # 3. 데이터 객체 생성
    data = Data(x=x, edge_index=edge_index)
    
    return data

# Dummy 실행
dummy_features = [[6], [6], [6]] # 탄소 3개
dummy_adj = [[0, 1, 1, 2], [1, 0, 2, 1]] # 0-1, 1-2 연결
graph = smiles_to_graph('dummy', dummy_features, dummy_adj)
print(f"Graph Nodes: {graph.num_nodes}, Edges: {graph.num_edges}")
```

---

## 🛠️ 실무 팁: 데이터 정규화

R&D 데이터는 단위(Unit)가 매우 중요합니다.
- PINNs 학습 시 좌표계를 `[0, 1]` 또는 `[-1, 1]` 사이로 정규화하지 않으면, 물리 잔차(Residual)가 발산(Explode)할 확률이 90% 이상입니다.
- 분자 임베딩 시, 원자의 질량과 같은 물리량은 로그 스케일링을 고려하세요.

---
- **[다음 단계: Part 2. Model Architecture](./Part_2_Model.md)**
- **[이전 단계: CS01 Index](./README.md)**
