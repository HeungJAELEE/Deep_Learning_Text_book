# V3_03. 팻테일(Fat-tail) 대응을 위한 Quantile 변환 및 정규화

금융 데이터의 비정규성과 극값(Outliers)이 빈발하는 **팻테일(Fat-tail)** 현상을 해결하여 딥러닝 모델의 수렴 속도와 예측 안정성을 높이는 전처리 기법을 다룹니다.

---

## 1. 전처리의 필요성
- **문제점**: 금융 시장의 수익률 분포는 정규분포보다 꼬리가 긴(Fat-tail) 형태를 띠며, 이는 모델이 '특이한 하락/상승'에 과하게 반응하거나(Sensitivity), 반대로 일반적인 변동을 무시하게 만드는 원인이 됩니다.
- **해결책**: 데이터를 강제로 정규분포 또는 균등분포로 밀어 넣는 **Quantile Transformation**을 통해 가우시안(Gaussian) 분포를 가정하는 모델의 성능을 최적화합니다.

## 2. 핵심 전처리 기법

### [가] Quantile Transformer (Gaussian Mapping)
데이터의 백분위수(Quantile)를 계산하여 가장 빈도가 높은 값은 중앙으로, 꼬리 쪽의 극단치는 정규분포의 양 끝으로 매핑합니다. 
- **효과**: 이상치(Outlier)의 영향력을 통계적으로 제어할 수 있습니다.

### [나] Rank-Gauss
데이터의 순위를 매긴 후 이를 가우시안 CDF(누적 분포 함수)를 통해 변환하는 기법입니다. 신경망의 입력값으로 사용될 때 매우 안정적인 성능을 보입니다.

## 3. 실무 구현 (Scikit-Learn 활용)

```python
from sklearn.preprocessing import QuantileTransformer
import pandas as pd
import numpy as np

# [1] 가상 팻태일 데이터 생성 (로그-노멀 분포 등)
raw_features = np.random.lognormal(mean=0, sigma=2, size=(1000, 5))
df = pd.DataFrame(raw_features, columns=[f'Alpha_{i}' for i in range(5)])

# [2] Quantile Transformer 설정
# output_distribution='normal'을 설정하면 정규분포 형태로 변환됨
qt = QuantileTransformer(output_distribution='normal', n_quantiles=100, random_state=42)

# [3] 변환 적용
# 훈련 데이터로 fit하고 전체 데이터에 transform
df_transformed = pd.DataFrame(qt.fit_transform(df), columns=df.columns)

# [4] 검증 (시각화 권장)
# 변환 전: 한쪽으로 치우치고 긴 꼬리를 가짐
# 변환 후: 깔끔한 종 모양(Bell Curve)을 가짐
```

## 4. 실무 적용 시나리오
> [!IMPORTANT]
> **극심한 변동성 장세에서의 모델 안정성**  
> 급락이나 급등이 잦은 장세에서 모델이 비정상적으로 큰 손실을 보거나 예측값이 튀는 현상을 방지합니다. 특히 **Dense Layer(MLP)** 기반의 금융 예측 모델에서 입력 피처를 Quantile 변환했을 때, 가중치 업데이트가 훨씬 더 균일하게 일어납니다.

---
> [!TIP]
> **주의사항**  
> Quantile 변환은 데이터의 '순서'는 유지하지만 '거리'의 정보는 왜곡할 수 있습니다. 만약 가격의 절대적인 차이가 중요한 로직(예: 차익 거래)이라면 변환 시 주의가 필요합니다.
