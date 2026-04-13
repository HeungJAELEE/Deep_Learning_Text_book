# Case 1.1 Part 1. 소재 데이터: 원자 구조의 그래프(Graph) 변환

신소재 개발에서 가장 중요한 것은 원자들의 배열과 그들 사이의 상호작용입니다. 합금 배합 AI 모델링을 위해 화학적 성분비와 물리적 결합 구조를 그래프 데이터로 변환하는 과정을 다룹니다.

## 1. 노드(Node)와 엣지(Edge) 정의
합금의 결정 구조(Crystal Structure)를 AI가 이해할 수 있는 언어로 번역합니다.
- **Node (Atom)**: 알루미늄(Al), 마그네슘(Mg) 등 각 원자를 노드로 설정합니다. 속성 정보로는 원자 번호, 전기 음성도, 원자 반지름, 가전자 수 등을 포함시킵니다.
- **Edge (Bonding)**: 원자 사이의 물리적 거리를 기반으로 결합 여부를 결정합니다. 특정 거리(Cutoff distance) 내에 있는 원자들을 연결하고, 거리에 비례한 가중치를 부여합니다.

## 2. 물성 시계열 및 실험 데이터
- **Input Features**: 합금 성분비(Weight %), 열처리 온도, 냉각 속도.
- **Target Features (Label)**: 인장 강도(Tensile Strength), 항복 강도, 연신율, 밀도.

```python
# 원자 구조 데이터를 그래프로 변환하는 개념 예시 (PyTorch Geometric 사용)
import torch
from torch_geometric.data import Data

def create_atom_graph(atom_features, bond_indices, target_property):
    # x: 원자 특성 행렬, edge_index: 결합 구조, y: 예측하고자 하는 강도 값
    x = torch.tensor(atom_features, dtype=torch.float)
    edge_index = torch.tensor(bond_indices, dtype=torch.long)
    y = torch.tensor([target_property], dtype=torch.float)
    
    return Data(x=x, edge_index=edge_index, y=y)
```

## 3. 데이터의 한계와 능동 학습(Active Learning)
소재 실험 데이터는 한 건을 얻는 데 수일~수개월이 소요되므로 데이터가 매우 부족합니다.
- **Virtual Screening**: 수백만 개의 가상 배합을 생성합니다.
- **Uncertainty Estimation**: AI가 '자신 없는' 영역(확률적 불확실성이 높은 배합)을 선별하여 연구원에게 해당 실험을 먼저 수행하도록 제안합니다.

---

## 🛠️ 실무 팁: "Crystallographic Data"
- **CIF 파일 활용**: 소재 분야에서는 `.cif` 파일을 통해 표준 결정 구조를 공유합니다. 이를 파싱하여 그래프 구조로 자동 추출하는 툴(예: `pymatgen`)을 활용하면 전처리 시간을 획기적으로 줄일 수 있습니다.

---
- **[다음 단계: Part 2. 결정 구조 특징을 추출하는 GNN 모델링](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
