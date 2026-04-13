# CS12 Part 2. Tabular Model: 엑셀 속에서 관계를 읽다

> **"금융 데이터처럼 정형화된(Tabular) 데이터를 처리할 때는, 무작위 숲(Random Forest)의 장점과 딥러닝의 유연함을 결합한 아키텍처가 최선입니다."**

부정 거래 탐지(FDS)에는 전통적으로 XGBoost나 LightGBM이 쓰였으나, 최근에는 고차원적인 변수 조합을 스스로 찾아내는 **TabNet**이나 **Tabular Transformer**가 강력한 대안으로 떠오르고 있습니다.

---

## 1. TabNet: Attention 기반의 정형 데이터 분석

중요한 변수(Feature)를 스스로 선택(Masking)하여 의사결정 나무(Decision Tree)처럼 판단하면서도 딥러닝의 역전파(Backprop)를 통해 정교하게 학습합니다.

```python
from pytorch_tabnet.tab_model import TabNetClassifier

def train_fraud_tabnet(X_train, y_train):
    # n_d, n_a: 모델의 복잡도 결정
    # n_steps: 의사결정 단계 수
    clf = TabNetClassifier(
        n_d=64, n_a=64, n_steps=5,
        gamma=1.5, n_independent=2, n_shared=2,
        momentum=0.02,
        optimizer_fn=torch.optim.Adam,
        optimizer_params=dict(lr=2e-2),
        scheduler_params={"step_size":50, "gamma":0.9},
        scheduler_fn=torch.optim.lr_scheduler.StepLR,
        mask_type='entmax' # Sparse한 특징 선택을 위한 마스킹 방식
    )
    
    clf.fit(X_train, y_train, max_epochs=100, patience=10)
    return clf
```

---

## 2. Transformer-based Encoder (FT-Transformer)

변수들 간의 상호작용(Interaction)을 어텐션 메커니즘으로 분석하여, '금액과 결제 시간의 오묘한 조합'을 포착해냅니다.

```python
# [Conceptual Architecture]
# 1. 입력 변수별로 원-핫 인코딩 후 임베딩 레이어 거침
# 2. 각 변수 임베딩 벡터들에 Multi-Head Attention 적용
# 3. 전체 가중 합산 후 Classifier(MLP)로 통과
```

---

## 🛠️ 실무 팁: "분류 모델 그 이상의 가치"

- **Embedding Space Visualization**: 사기 거래와 정상 거래가 딥러닝의 잠재 공간(Latent Space)에서 어떻게 나뉘는지 t-SNE나 UMAP으로 시각화하세요. 사기 패턴이 특정 클러스터를 형성한다면 모델이 매우 잘 학습된 것입니다.
- **XAI (SHAP/LIME)**: "이 결제가 왜 사기라고 판단됐나요?"라는 고객의 항의에 대응하기 위해, 어떤 변수가 결정적이었는지(예: 최근 1시간 내 5회 이상 결제 등) 근거를 추출하는 기능이 필수입니다.
- **Model Updating**: 사기 수법은 매주 진화합니다. **온라인 학습(Online Learning)**이나 주기적인 재학습을 통해 최신 트렌드를 반영해야 합니다.

---
- **[다음 단계: Part 3. Graph Neural Networks for Money Laundering](./Part_3_Train.md)**
- **[이전 단계: Part 1. Transaction Log & Feature Engineering](./Part_1_Data.md)**
