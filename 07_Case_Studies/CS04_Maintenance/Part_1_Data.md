# CS04 Part 1. Sensor Denoising & Alignment: 설비의 노이즈 속에서 진실 찾기

> **"현장의 센서 데이터는 거칠고 파편화되어 있습니다. 의미 있는 신호를 남기고 잡음을 거르는 것이 PdM의 시작입니다."**

예지 보전(PdM)은 아주 작은 진동의 변화나 미세한 온도 상승을 포착해야 합니다. 이 파트에서는 날것(Raw)의 센서 데이터를 정제하는 **이동 평균 필터**와 **칼만 필터** 로직을 다룹니다.

---

## 1. 이동 평균(Moving Average) 기반 노이즈 제거

고주파 노이즈가 섞인 센서 데이터에서 추세(Trend)를 파악하기 위한 가장 기본적이면서도 강력한 기법입니다.

```python
import pandas as pd
import numpy as np

def apply_smoothing(df, column, window=10):
    """
    SMA (Simple Moving Average)와 EMA (Exponential Moving Average) 적용
    """
    # 1. 단순 이동 평균 (저주파 필터링)
    df[f'{column}_SMA'] = df[column].rolling(window=window).mean()
    
    # 2. 지수 이동 평균 (최근 데이터에 더 큰 가중치 - 지연 시간 감소)
    df[f'{column}_EMA'] = df[column].ewm(span=window, adjust=False).mean()
    
    return df

# dummy_df = apply_smoothing(make_dummy_data('time_series'), 'vibration')
```

---

## 2. 칼만 필터(Kalman Filter)를 이용한 상태 추정

센서 자체의 측정 오차와 시스템의 불확실성을 동시에 고려하여 실제 물리량을 추정합니다.

```python
from pykalman import KalmanFilter

def apply_kalman_filter(signal):
    """
    진동 센서값의 실제 상태(State) 추정
    """
    kf = KalmanFilter(initial_state_mean=0, n_dim_obs=1)
    
    # 1. 필터링 수행
    state_means, _ = kf.filter(signal)
    
    return state_means.flatten()

# filtered_signal = apply_kalman_filter(dummy_df['vibration'].values)
```

---

## 🛠️ 실무 팁: Time-Sync 및 Alignment

- **Sampling Rate Mismatch**: 진동 센서(10,000Hz)와 온도 센서(1Hz)는 데이터 주기가 다릅니다. 이를 `Resampling`하거나 특정 시간 윈도우(예: 1분) 내의 통계값으로 압축하여 줄을 맞춰야(Alignment) 딥러닝 모델에 입력할 수 있습니다.
- **Zero-Filling의 위험**: 통신 장애로 끊긴 데이터를 단순히 `0`으로 채우면 모델이 이를 '급격한 기계 정지'로 오해할 수 있습니다. 주변 값을 이용한 선형 보간(`Interpolate`)을 권장합니다.

---
- **[다음 단계: Part 2. Architecture for PdM (LSTM & AE)](./Part_2_Model.md)**
- **[이전 단계: CS04 Index](./README.md)**
