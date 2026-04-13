# CS02 Part 1. Sensor Data Engineering: 현장의 흔적을 데이터로

> **"로깅 데이터의 노이즈는 제거하고, 공정의 특징(Signature)은 증폭합니다."**

이 파트에서는 양산 공정에서 쏟아지는 초단위 센서 로그에서 모델 성능을 좌우하는 **시계열 특징량(Time-series Features)**을 추출하는 로직을 다룹니다.

---

## 1. Rolling Window 기반 통계 특징 추출

단순 센서값 하나보다, 특정 공정 구간 동안의 평균, 표준편차, 기울기(Slope)가 품질 예측에 더 중요한 단서가 됩니다.

```python
import pandas as pd
import numpy as np

def extract_sensor_features(df, sensor_cols, window_size=5):
    """
    df: 1개 웨이퍼/제품당 시계열 센서 로그
    sensor_cols: ['Temp', 'Press', 'Gas'] 등
    """
    feature_list = []
    
    for col in sensor_cols:
        # 1. 구간 평균 및 표준편차
        mean_val = df[col].mean()
        std_val = df[col].std()
        
        # 2. 공정 초반 vs 후반 차이 (Delta)
        delta_val = df[col].iloc[-1] - df[col].iloc[0]
        
        # 3. 첨도(Kurtosis) 및 왜도(Skew) - 이상 동작 감지용
        kurt_val = df[col].kurtosis()
        
        feature_list.extend([mean_val, std_val, delta_val, kurt_val])
    
    return np.array(feature_list)

# 실행 예시 (Dummy Log)
dummy_log = pd.DataFrame({'Temp': np.random.normal(200, 5, 20)})
features = extract_sensor_features(dummy_log, ['Temp'])
print(f"Extracted Features Shape: {features.shape}")
```

---

## 2. 결측치 및 이상치 필터링 (Industrial IQR)

설비 통신 장애로 인한 가짜 0(Zero) 값이나 튀는 값을 정제합니다.

```python
def clean_industrial_data(df, threshold=3):
    """
    Z-score 기반의 간단한 이상치 필터링
    """
    for col in df.select_dtypes(include=[np.number]).columns:
        mean = df[col].mean()
        std = df[col].std()
        
        # 이상치를 평균값으로 보간(Imputation)
        df[col] = df[col].mask((df[col] - mean).abs() > threshold * std, mean)
        
    return df

# df_cleaned = clean_industrial_data(raw_df)
```

---

## 🛠️ 실무 팁: Feature Importance의 함정

- **Sensor Drift**: 센서 자체가 노후화되어 값이 서서히 변하는 '드리프트' 현상을 걸러내지 않으면 모델이 엉뚱한 상관관계를 학습합니다. 주기적인 센서 캘리브레이션 데이터와 연동하세요.
- **Sampling Rate Matching**: 설비마다 데이터 수집 주기가 다를 경우(예: 온도는 1초, 가스는 0.1초), 물리적 인과관계를 고려해 다운샘플링 혹은 보간을 수행해야 합니다.

---
- **[다음 단계: Part 2. VM & Prediction Architecture](./Part_2_Model.md)**
- **[이전 단계: CS02 Index](./README.md)**
