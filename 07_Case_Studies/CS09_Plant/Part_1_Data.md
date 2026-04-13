# CS09 Part 1. Industrial Data: 대규모 센서의 정렬과 정제

> **"플랜트에는 수만 개의 센서가 있습니다. 어떤 것은 1초마다, 어떤 것은 5분마다 데이터를 쏩니다. 이를 하나의 타임라인으로 정렬하는 것이 분석의 제1관문입니다."**

산업용 시계열 데이터(Industrial Time-series)는 일반적인 정형 데이터와 달리 주기(Frequency)가 제각각이며, 통신 장애로 인한 결측치(Missing Values)가 빈번하게 발생합니다.

---

## 1. 다양한 주기의 데이터 동기화 (Resampling)

서로 다른 샘플링 주기를 가진 센서 데이터를 분석하기 편하도록 일정한 시간 간격(예: 1분 단위)으로 맞춥니다.

```python
import pandas as pd

def sync_sensor_data(sensor_df_list):
    """
    여러 센서 데이터프레임을 하나의 타임스탬프 기준으로 병합
    """
    merged_df = sensor_df_list[0]
    for df in sensor_df_list[1:]:
        # 'timestamp'를 인덱스로 설정하고 Outer Join 수행
        merged_df = pd.merge(merged_df, df, on='timestamp', how='outer')
    
    # 정렬 후 인덱스 기반으로 1분 단위 리샘플링 및 평균값 처리
    merged_df['timestamp'] = pd.to_datetime(merged_df['timestamp'])
    resampled_df = merged_df.resample('1min', on='timestamp').mean()
    
    return resampled_df
```

---

## 2. 결측치 보간 (Interpolation) 및 노이즈 제거

센서 응답이 일시적으로 끊겼을 때, 앞뒤 값을 이용해 합리적인 수치로 채웁니다.

```python
def clean_industrial_data(df):
    # 1. 선형 보간 (Linear Interpolation): 자연스러운 변화를 가정
    df_cleaned = df.interpolate(method='linear')
    
    # 2. 이동 평균(Moving Average): 센서 고유의 지터(Jitter) 노이즈 제거
    df_smoothed = df_cleaned.rolling(window=5, center=True).mean()
    
    # 3. 앞뒤 데이터가 아예 없는 경우(시작/끝)는 가장 가까운 값으로 채움
    return df_smoothed.fillna(method='bfill').fillna(method='ffill')
```

---

## 🛠️ 실무 팁: "물리적 맥락을 고려한 특성 추출"

- **Feature Lagging**: 특정 밸브를 열었을 때(입력), 10분 뒤에 압력이 상승(결과)할 수 있습니다. AI 모델이 인과관계를 잘 이해하도록 입력 변수에 **'시간 지연(Time Lag)'** 특성을 추가하세요.
- **Outlier vs Fault**: 급격한 수치 변화 중에는 단순 센서 고장(Outlier)도 있지만, 실제 설비 폭발 징후(Fault)도 있습니다. 이를 구분하기 위해 **'주변 센서와의 공동 변화(Correlation)'**를 확인하세요. 특정 센서만 튀면 노이즈일 확률이 높고, 여러 센서가 동시에 변하면 실제 현상입니다.
- **Domain Knowledge**: 온도와 압력 데이터를 곱하거나 나누어 '엔탈피'나 '에너지 효율' 같은 물리 지표를 직접 만들어 넣어주면 모델 성능이 비약적으로 향상됩니다.

---
- **[다음 단계: Part 2. Time-Series Forecasting Models](./Part_2_Model.md)**
- **[이전 단계: CS09 Index](./README.md)**
