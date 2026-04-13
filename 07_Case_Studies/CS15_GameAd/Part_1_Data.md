# CS15 Part 1. Ad Tech Data: 초정밀 타겟팅의 기반

> **"광고는 정보와 스팸 사이의 아슬아슬한 줄타기입니다. AI는 사용자의 수만 가지 특성을 분석해, 지금 이 순간 가장 필요한 '정보'가 무엇인지 결정합니다."**

광고 데이터는 매우 성기면서도(Sparse), 수많은 범주형(Categorical) 변수들이 복잡하게 얽혀 있습니다. 이를 AI가 이해할 수 있는 벡터 공간으로 변환하는 전처리가 핵심입니다.

---

## 1. 범주형 변수의 임베딩과 해싱 (Hashing Trick)

사용자 ID나 광고 소재 ID처럼 종류가 수천만 개인 변수는 메모리를 너무 많이 차지합니다. 이를 해결하기 위해 해싱 기법을 사용합니다.

```python
import pandas as pd
from sklearn.feature_extraction import FeatureHasher

def hash_categorical_features(df, n_features=1024):
    """
    ID 계열의 방대한 범주형 데이터를 고정된 크기의 벡터로 압축
    """
    hasher = FeatureHasher(n_features=n_features, input_type='string')
    
    # 여러 카테고리 변수를 하나의 딕셔너리로 결합
    feature_dicts = df[['user_id', 'ad_id', 'site_id']].astype(str).to_dict('records')
    hashed_features = hasher.transform(feature_dicts)
    
    return hashed_features
```

---

## 2. 변수 간 상호작용 (Feature Interaction)

"나이"와 "관심 장르"가 각각일 때보다, "20대 + 액션 게임 선호"라는 조합이 광고 클릭에 더 결정적인 영향을 미칠 수 있습니다.

```python
def create_cross_features(df):
    # 명시적으로 두 변수를 결합하여 새로운 범주 생성
    df['user_gender_age'] = df['gender'].astype(str) + "_" + df['age_group'].astype(str)
    
    # 해당 결합 변수에 대해 다시 정수 인코딩(Label Encoding) 수행
    return df
```

---

## 🛠️ 실무 팁: "광고 로그의 숨은 규칙"

- **Time Decay Interaction**: 사용자가 1주일 전에 클릭한 광고와 1분 전에 본 광고의 의미는 다릅니다. 시간적 선형성(Recency)을 반영하기 위해, 각 로그에 **'현재 시점으로부터 떨어진 시간'**을 로그 스케일로 추가하세요.
- **Handling Cold IDs**: 광고 시스템에는 매일 수천 개의 새로운 광고 소재와 신규 사용자가 들어옵니다. 학습 경험이 없는 ID에 대해서는 ID 자체보다는 '카테고리', '가격대', '지역' 등 상위 속성(Attribute) 벡터의 평균값을 초기값으로 사용하는 것이 안전합니다.
- **Negative Downsampling**: 클릭(1)보다 비클릭(0)이 압도적으로 많습니다. 학습 효율을 위해 비클릭 데이터를 1/10 정도로 샘플링하되, 테스트 세트는 실제 배포 환경과 동일한 비율(Unbalanced)을 유지하여 정확한 성능을 측정하세요.

---
- **[다음 단계: Part 2. DeepFM & DCN for CTR](./Part_2_Model.md)**
- **[이전 단계: CS15 Index](./README.md)**
