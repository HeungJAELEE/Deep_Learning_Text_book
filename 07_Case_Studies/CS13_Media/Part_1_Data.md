# CS13 Part 1. Interaction Data: 말하지 않은 취향을 읽다

> **"사용자는 자신이 무엇을 좋아하는지 직접 말하지 않습니다. 하지만 그들이 클릭한 것, 10초 만에 끈 것, 끝까지 정주행한 기록 속에 진심이 담겨 있습니다."**

추천 시스템 데이터의 핵심은 별점(Explicit)이 아닌 **행동(Implicit Feedback)**입니다. 클릭, 시청 시간, 좋아요 등 다양한 노이즈 섞인 데이터를 다루는 법을 익힙니다.

---

## 1. 암시적 피드백(Implicit Feedback)의 수치화

시청 시간을 이용해 관심도를 점수화합니다. 단순히 '봤다/안 봤다'보다 가중치를 둔 정보가 모델 학습에 유리합니다.

```python
import pandas as pd
import numpy as np

def calculate_interaction_score(df):
    """
    df: ['user_id', 'item_id', 'watch_time', 'total_duration']
    """
    # 1. 시청 비율(Completion Rate) 계산
    df['completion_rate'] = df['watch_time'] / df['total_duration']
    
    # 2. 선호도 점수(Preference Score) 설계
    # 많이 본 영상(정주행)은 높은 점수, 클릭만 하고 바로 끈 영상은 낮은 점수
    def get_score(rate):
        if rate > 0.9: return 5.0 # 정주행
        if rate > 0.5: return 3.0 # 절반 이상 시청
        if rate > 0.1: return 1.0 # 맛보기 시청
        return 0.1 # 단순 클릭
        
    df['score'] = df['completion_rate'].apply(get_score)
    return df
```

---

## 2. 부정 샘플링 (Negative Sampling)

사용자가 보지 않은 수백만 개의 영상 중 일부를 '관심 없음' 데이터로 골라주어야 AI가 '좋고 싫음'을 동시에 배울 수 있습니다.

```python
def negative_sampling(pos_indices, num_items, num_negatives=4):
    """
    pos_indices: 사용자가 실제 시청한 아이템 인덱스 리스트
    """
    neg_indices = []
    while len(neg_indices) < len(pos_indices) * num_negatives:
        neg = np.random.randint(0, num_items)
        if neg not in pos_indices:
            neg_indices.append(neg)
    return neg_indices
```

---

## 🛠️ 실무 팁: "데이터에 숨은 함정 피하기"

- **Popularity Bias**: 단순히 조회수가 높은 기성 인기작만 추천하지 않도록 주의하세요. 데이터 전처리 단계에서 인기작의 가중치를 조금 낮추거나(Log scaling), 롱테일(비주기적) 아이템을 고의로 노출시키는 보정이 필요합니다.
- **Cold Start Problem**: 신규 가입자나 신규 영상은 데이터가 전혀 없습니다. 이때는 사용자의 인구통계학 정보(나이, 성별)나 영상의 카테고리/태그 정보를 이용한 **내용 기반(Content-based)** 추천으로 보완해야 합니다.
- **Timestamp Filter**: 1년 전의 취향과 어제의 취향은 다릅니다. 최근 데이터에 더 높은 가중치를 주거나, 일정 기간이 지난 데이터는 과감히 버리는 **Sliding Window** 전략이 실무의 정석입니다.

---
- **[다음 단계: Part 2. DeepFM & CTR Prediction](./Part_2_Model.md)**
- **[이전 단계: CS13 Index](./README.md)**
