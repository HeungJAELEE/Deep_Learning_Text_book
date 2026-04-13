# Case 1.2 Part 2. 분자 모델: 생성형 AI (MolGAN) 아키텍처

OLED 후보 물질을 생성하기 위해 단순히 텍스트를 생성하는 기술을 넘어, 분자의 그래프 구조를 직접 생성하고 물리적 성능까지 보장하는 **MolGAN** 아키텍처를 주로 사용합니다.

## 1. MolGAN의 3대 구성 요소
MolGAN은 일반적인 GAN에 '강화 학습'의 개념을 결합한 특수 모델입니다.
1. **Generator (생성자)**: 잠재 벡터(소음)로부터 분자 그래프(인접 행렬 $A$, 노드 행렬 $X$)를 설계합니다. "이런 분자는 어때?"라고 제안하는 역할입니다.
2. **Discriminator (판별자)**: 생성된 분자가 실제 화학 법칙에 맞는지, 기존 데이터셋과 유사한 '진짜 분자'인지를 판별합니다.
3. **Reward Network (보상 네트워크)**: 생성된 분자의 **물성(예: 발광 효율, 에너지 레벨)**을 예측하여 점수를 매깁니다. 이 점수를 높이는 방향으로 생성자가 학습(Reinforcement Learning)되도록 유도합니다.

## 2. 모델링 코드 개념 (PyTorch 기반)
```python
import torch.nn as nn

class MolGenerator(nn.Module):
    def __init__(self, latent_dim, node_count, atom_types):
        super(MolGenerator, self).__init__()
        # 잠재 벡터로부터 원자 타입(X)과 결합 구조(A)를 생성하는 다층 신경망
        self.fc_x = nn.Linear(latent_dim, node_count * atom_types)
        self.fc_a = nn.Linear(latent_dim, node_count * node_count)

    def forward(self, z):
        # z: 소음(Noise) 벡터
        node_features = self.fc_x(z).view(-1, node_count, atom_types)
        adj_matrix = self.fc_a(z).view(-1, node_count, node_count)
        
        return node_features, adj_matrix
```

## 3. 에너지 레벨(HOMO/LUMO) 가이드
OLED 도판트는 특정한 에너지 격차(Band gap)를 가져야 합니다.
- **Goal**: 생성된 분자가 Blue(청색) 광을 내기 위한 특정 HOMO(-5.0eV 이상) 및 LUMO 레벨을 갖도록 보상 회로가 설계됩니다.
- 이를 통해 모델은 '그럴싸한 분자'를 만드는 것에서 더 나아가 '성능이 좋은 분자'를 설계하게 됩니다.

---

## 🛠️ 실무 팁: "Latent Space Mapping"
- **Property-Aware Embedding**: 생성 모델의 잠재 공간(Latent Space)을 에너지 레벨 순서대로 정렬하도록 학습시켜 보세요. 특정 위치의 벡터값을 조금씩 변경(Interpolation)함에 따라 분자의 효율이 서서히 변하는 것을 확인할 수 있다면, AI가 소재의 원리를 파악했다고 볼 수 있습니다.

---
- **[다음 단계: Part 3. 특정 물성을 조준하는 조건부 생성(Conditional Gen) 전략](./Part_3_Train.md)**
- **[이전 단계: Part 1. 화학 구조의 문자열 표기 및 특징 추출](./Part_1_Data.md)**
