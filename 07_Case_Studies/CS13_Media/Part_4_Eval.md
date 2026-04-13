# CS13 Part 4. Recommendation Evaluation: 만족의 지표를 정의하다

> **"사용자가 클릭한 것만 추천하는 것은 하급 추천입니다. 사용자가 미처 몰랐던 자신의 취향을 발견하게 해주는 '의외성'이야말로 훌륭한 추천의 증거입니다."**

추천 시스템은 많이 맞혔는가(Accuracy) 뿐만 아니라, 상단에 노출했는가(Ranking), 그리고 리스트가 얼마나 풍성한가(Diversity/Novelty)를 종합적으로 평가해야 합니다.

---

## 1. 랭킹 지표: Recall@K & nDCG

추천 리스트 TOP K개 안에 사용자가 실제 본 아이템이 들어있는지와, 그 순서가 얼마나 앞쪽인지를 측정합니다.

```python
import numpy as np

def calculate_ndcg(actual, predicted, k=10):
    """
    actual: 사용자가 실제 소비한 아이템 (1개)
    predicted: 모델이 추천한 TOP K 리스트
    """
    if actual in predicted[:k]:
        index = predicted.index(actual)
        # 높은 순위에 있을수록 높은 점수 (Discounted Cumulative Gain)
        return 1.0 / np.log2(index + 2)
    return 0.0

def calculate_recall_at_k(actual, predicted, k=10):
    return 1.0 if actual in predicted[:k] else 0.0
```

---

## 2. 다양성 및 참신성 (Diversity & Novelty)

- **Diversity**: 추천 리스트 내의 아이템들이 서로 얼마나 다른 장르인가를 측정 (예: 장르 임베딩 간의 코사인 유사도 역수).
- **Novelty**: 사용자가 평소에 잘 보지 않던, 혹은 전체적으로 인기가 낮은 아이템을 얼마나 추천했는가 측정.

```python
def calculate_diversity(predicted_items, item_metadata):
    # 아이템 간의 장르 유사도 평균의 역수 계산
    # 장르가 다양할수록 높은 점수
    pass
```

---

## 🛠️ 실무 팁: "비즈니스 지표와의 정렬"

- **Click-Through Rate (CTR)**: 추천 리스트를 보여줬을 때 실제로 클릭이 일어나는 비율입니다. 온라인 A/B 테스트의 가장 즉각적인 지표입니다.
- **Conversion Rate (CVR)**: 클릭 후 실제로 일정 시간 이상 시청했는지를 확인합니다. '낚시성 썸네일'을 걸러내기 위한 가장 중요한 장치입니다.
- **User Retention / LTV**: 장기적인 관점에서 추천 시스템 도입 후 사용자의 재방문율이 높아졌는지, 결제액이 늘었는지 확인하세요. 결국 추천 시스템의 최종 목적은 **'서비스에 계속 머물게 하는 것'**입니다.

---
- **[다음 단계: Part 5. Vector Search & Serving at Scale](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Sequence Modeling (BERT4Rec)](./Part_3_Train.md)**
