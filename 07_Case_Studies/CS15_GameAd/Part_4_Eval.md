# CS15 Part 4. Ad/Game Evaluation: 탐색과 수확의 동적 균형

> **"과거에 잘 된 것만 선택하는 모델은 고인 물이 됩니다. AI는 새로운 보석을 찾기 위해 '모험(Exploration)'하고, 동시에 확실한 수익을 위해 '수확(Exploration)'하는 줄타기를 실시간으로 수행해야 합니다."**

정적인 오프라인 평가(Log-based)를 넘어, 실제 환경에서 사용자 반응을 보며 모델을 최적화하는 **MAB(Multi-Armed Bandit)**와 **온라인 A/B 테스트** 평가 기법을 다룹니다.

---

## 1. Thompson Sampling을 이용한 동적 평가

클릭 확률(CTR)을 단일 숫자가 아닌 '확률 분포(Beta Distribution)'로 관리하며, 가장 승률이 높을 것 같은 광고를 선택합니다.

```python
import numpy as np

class ThompsonSampler:
    def __init__(self, n_ads):
        # 클릭한 횟수(alphas), 클릭 안 한 횟수(betas) 저장
        self.alphas = np.ones(n_ads)
        self.betas = np.ones(n_ads)

    def select_ad(self):
        # 각 광고의 클릭 확률 분포(Beta)에서 샘플링
        samples = [np.random.beta(a, b) for a, b in zip(self.alphas, self.betas)]
        return np.argmax(samples)

    def update(self, ad_index, clicked):
        if clicked:
            self.alphas[ad_index] += 1
        else:
            self.betas[ad_index] += 1
```

---

## 2. 게임 밸런스 지표: 승률(Win-rate)과 이탈의 상관관계

- **Matchmaking Quality**: 비슷한 실력끼리 매칭되었는가? (평균 승률 50%에 수렴하는지 확인)
- **Churn Correlation**: 너무 많이 져서 이탈하는가, 아니면 너무 쉽게 이겨서 지루해서 떠나는가?
- **Concentration Index**: 특정 아이템이나 특정 전략(Meta)만 압도적으로 쓰이지 않는지 엔트로피(Entropy)로 측정합니다.

```python
def check_meta_diversity(action_counts):
    # action_counts: 각 전략/아이템이 선택된 횟수
    probs = action_counts / np.sum(action_counts)
    # 섀넌 엔트로피가 낮으면 특정 전략만 판치는 '고인 물' 상태
    entropy = -np.sum(probs * np.log2(probs + 1e-9))
    return entropy
```

---

## 🛠️ 실무 팁: "실질적인 승리 선언"

- **Click-to-Install Delay**: 광고 클릭 후 앱 설치까지는 시간이 걸립니다. 이를 고려하지 않고 즉각적인 보상으로만 MAB를 돌리면, 클릭만 유도하고 실제 설치는 안 되는 '낚시성 광고'만 남게 됩니다. 보상이 지연되어 들어오는 **Delayed Rewards** 문제를 반드시 처리하세요.
- **Statistical Significance**: A/B 테스트 시 단순히 p-value만 보지 말고, **실질적 보수성(Practical Significance)**을 확인하세요. 100만 명을 대상으로 0.1% 클릭률 향상은 통계적으로 유의미할 수 있으나, 서버 비용 대비 실제 매출 향상이 적다면 도입하지 않는 것이 맞습니다.
- **Interleaving Test**: 넷플릭스 등에서 사용하는 기법으로, 기존 모델과 새 모델의 추천 결과를 섞어서 보여주고 어떤 모델의 아이템이 더 많이 클릭되는지 실시간으로 겨루게 합니다. 표준 A/B 테스트보다 훨씬 적은 데이터로 빠르게 승자를 가릴 수 있습니다.

---
- **[다음 단계: Part 5. Reinforcement Learning in Game](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. LTV & Churn Prediction](./Part_3_Train.md)**
