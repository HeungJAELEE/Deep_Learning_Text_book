# CS14 Part 1. Logistics Data: 예측을 위한 다각도의 조감도

> **"판매량은 과거의 기록만으로 결정되지 않습니다. 내일의 날씨, 경쟁사의 할인 행사, 그리고 휴일 여부가 복합적으로 작용하는 결과값입니다."**

리테일 수요 예측을 위해서는 단순 판매량(Y) 뿐만 아니라, 판매에 영향을 주는 다양한 **공변량(Covariates)**을 정교하게 결합해야 합니다.

---

## 1. 정적 vs 동적 변수의 구분

- **Static Covariates (정적 변수)**: 매장의 위치, 상품 카테고리, 브랜드 등 시간이 지나도 변하지 않는 정보.
- **Dynamic Covariates (동적 변수)**: 일일 가격, 프로모션 유무, 날씨, 사회적 이슈 등 매일 변하는 정보.

```python
import pandas as pd

def engineering_retail_features(df):
    """
    df: ['date', 'item_id', 'sales', 'price', 'promo_flag', 'temp']
    """
    # 1. 시계열 지연 특징 (Lag Features)
    # 7일 전, 14일 전 판매량이 오늘 판매량에 큰 힌트가 됨
    for lag in [7, 14, 21, 28]:
        df[f'lag_{lag}'] = df.groupby('item_id')['sales'].shift(lag)
        
    # 2. 이동 평균 (Rolling Mean)
    df['rolling_mean_7d'] = df.groupby('item_id')['sales'].transform(
        lambda x: x.shift(1).rolling(7).mean()
    )
    
    # 3. 가격 민감도 (Price Elasticity Feature)
    # 기준 가격 대비 현재 가격의 하락폭
    df['price_drop_ratio'] = (df['base_price'] - df['price']) / df['base_price']
    
    return df
```

---

## 2. 결측치 및 아웃라이어 처리

행사 기간의 비정상적 폭등(Peak)이나 품절로 인한 판매량 0(Stock-out)은 모델의 학습을 방해합니다.

```python
def handle_stockout(df):
    # 품절 기간 정의: 재고는 0인데 수요가 예측되는 기간
    # 해당 기간의 '0' 판매량은 실제 수요가 아니므로 보정(Imputation) 필요
    df.loc[(df['stock'] == 0) & (df['sales'] == 0), 'sales'] = np.nan
    df['sales'] = df['sales'].interpolate(method='linear')
    return df
```

---

## 🛠️ 실무 팁: "공간의 정보를 담다"

- **Spatial Correlation**: 근처 매장의 판매량 변화는 우리 매장에도 영향을 줄 수 있습니다. 매장 간의 거리 정보나 상권 특징을 임베딩하여 모델에 넣어주면 지역적 유행을 더 잘 잡아냅니다.
- **NLP for Product**: 상품명이 유사한(예: '딸기 우유 200ml' vs '초코 우유 200ml') 상품들은 프로모션 시 비슷한 반응을 보일 수 있습니다. 상품명을 텍스트 임베딩으로 변환하여 유사 상품의 판매 패턴을 전이 학습(Transfer Learning)에 활용하세요.
- **Calendar Effect**: 한국의 경우 음력 기반 명절(추석, 설날) 데이터가 중요합니다. 양력 기반의 `datetime` 라이브러리만으로는 이 효과를 잡을 수 없으므로, **음력-양력 변환 데이터셋**을 필수적으로 포함시켜야 합니다.

---
- **[다음 단계: Part 2. Temporal Fusion Transformer (TFT)](./Part_2_Model.md)**
- **[이전 단계: CS14 Index](./README.md)**
