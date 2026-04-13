# CS01. R&D 및 설계 최적화: 초격차 AI 구현 가이드

> **"물리 법칙을 데이터로 증명하고, 수천만 개의 후보군을 가상 세계에서 검증합니다."**

본 패키지는 R&D 직무에서 가장 핵심적으로 다루는 세 가지 기술(PINNs, Bayesian Optimization, GNN)에 대한 **실행 가능한 코드 수준**의 딥다이브를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

코드 실행을 위해 다음 라이브러리 설치가 필요합니다.

```bash
# 1. 기본 딥러닝 환경
pip install torch torchvision torchaudio

# 2. 물리 정보 신경망(PINNs) 및 미분 가속
pip install functorch scipy

# 3. 베이지안 최적화 (반도체/공정 최적화용)
pip install bayesian-optimization scikit-learn

# 4. 그래프 신경망 (신소재/분자 구조 분석용)
pip install torch-geometric

# 5. 시각화 및 유틸리티
pip install matplotlib seaborn pandas numpy
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

각 파트는 이전 파트의 로직을 이어받아 최종적인 솔루션을 구축하도록 구성되어 있습니다.

1. **[Part 1. Data Processing](./Part_1_Data.md)**: 
   - 물리 시뮬레이션 데이터 및 분자 구조(SMILES) 전처리 로직.
2. **[Part_2. Model Architecture](./Part_2_Model.md)**: 
   - PINNs 전용 MLP 클래스 및 GNN Message Passing Layer 설계.
3. **[Part_3. Training & Loss Logic](./Part_3_Train.md)**: 
   - Physics-Informed Loss(PDE Residual) 및 Bayesian Acquisition Function 구현.
4. **[Part_4. Evaluation & Visualization](./Part_4_Eval.md)**: 
   - 예측 불확실성(Uncertainty) 시각화 및 물리 정합성 검증.
5. **[Part_5. Advanced Optimization](./Part_5_Advanced.md)**: 
   - NVIDIA Modulus 연동 팁 및 현업 배포를 위한 모델 경량화.

---

## 🧪 Quick Test: Dummy Data Generation

모든 예제 코드는 다음 함수로 생성된 가상의 데이터를 기반으로 작동합니다.

```python
import numpy as np
import torch

def make_dummy_data(case_type="pinns"):
    if case_type == "pinns":
        # 유체 유동 시뮬레이션용 좌표 데이터 (x, y, t)
        x = np.linspace(0, 1, 100)
        t = np.linspace(0, 1, 100)
        X, T = np.meshgrid(x, t)
        return torch.tensor(np.hstack((X.flatten()[:,None], T.flatten()[:,None])), dtype=torch.float32)
    
    elif case_type == "material":
        # 신소재 GNN용 더미 그래프 인접 행렬
        edge_index = torch.tensor([[0, 1, 1, 2], [1, 0, 2, 1]], dtype=torch.long)
        x = torch.randn(3, 16) # 3개 원소, 16개 특징점
        return x, edge_index
```

---

## 📚 References & Resources

- **PINNs**: "Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations" (Raissi et al., 2019) - [Journal of Computational Physics](https://doi.org/10.1016/j.jcp.2018.10.045)
- **Bayesian Optimization**: "A Tutorial on Bayesian Optimization" (Frazier, 2018) - [arXiv:1807.02811](https://arxiv.org/abs/1807.02811)
- **GNN for Chemistry**: "Neural Message Passing for Quantum Chemistry" (Gilmer et al., 2017) - [arXiv:1704.01212](https://arxiv.org/abs/1704.01212)
- **Theory & Architecture**:
  - [C16: PINN (물리 정보 신경망)](../../02_Deep_Learning_Models/Chapters/C16_PINN_Deep_Dive.md)
  - [C13: GNN (그래프 신경망)](../../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)

---
- **[이전 단계: R&D 직무 가이드](../../Job_guide/J01_RD_Researcher.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
