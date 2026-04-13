# CS12 Part 1. Transaction Data: 돈의 흐름을 숫자로 설계하다

> **"부정 거래범들은 일반적인 소비자와 다른 패턴을 보입니다. AI가 이 차이를 구별할 수 있도록, 개별 결제 건보다는 '사용자의 맥락'을 데이터로 만드는 것이 핵심입니다."**

금융 데이터 분석의 90%는 **Feature Engineering(특성 공학)**입니다. 각 행의 데이터를 유용한 정보로 변환하는 실무 기법을 익힙니다.

---

## 1. RFM 기반 맥락 데이터 추출

사용자의 최근 결제 경향을 변수화합니다.

```python
import pandas as pd

def engineering_transaction_context(df):
    """
    df: ['user_id', 'amount', 'timestamp', 'merchant_id']
    """
    # 1. 시계열 순서로 정렬
    df = df.sort_values(['user_id', 'timestamp'])
    
    # 2. 직전 결제와의 시간 차이 (Time-since-last)
    df['time_diff'] = df.groupby('user_id')['timestamp'].diff().dt.total_seconds()
    
    # 3. 최근 24시간 동안의 결제 횟수 (Frequency)
    df['txn_count_24h'] = df.groupby('user_id')['amount'].transform(
        lambda x: x.rolling('24h', closed='left').count()
    )
    
    # 4. 결제 금액의 이동 평균 (Monetary Trend)
    df['avg_amount_7d'] = df.groupby('user_id')['amount'].transform(
        lambda x: x.rolling('7d').mean()
    )
    
    return df
```

---

## 2. 시간의 주기성 인코딩 (Cyclical Encoding)

결제 시간(0~23시)은 숫자로 보면 23과 0이 멀어 보이지만, 실제로는 매우 인접해 있습니다. 이를 AI가 이해하도록 삼각함수로 변형합니다.

```python
import numpy as np

def encode_cyclical_time(df):
    df['hour_sin'] = np.sin(2 * np.pi * df['timestamp'].dt.hour / 24)
    df['hour_cos'] = np.cos(2 * np.pi * df['timestamp'].dt.hour / 24)
    return df
```

---

## 🛠️ 실무 팁: "고도화된 도둑들과의 싸움"

- **Device Fingerprinting**: 결제 수단뿐만 아니라 접속 IP, 기기 고유 ID, 앱 버전 등의 정보를 수치화(Embedding)하여 입력에 넣으세요. 동일 기기에서 여러 명의 명의로 결제가 일어난다면 강력한 이상 징후입니다.
- **Categorical Handling**: 상점(Merchant) 종류나 지역(City) 같은 범주형 데이터는 가짓수가 너무 많습니다. **Target Encoding**(정답 클래스의 평균으로 변환)이나 **Entity Embedding**을 통해 의미 있는 로우 벡터로 압축하세요.
- **Data Leakage**: 미래의 정보를 가지고 현재의 사기를 예측하지 않도록 **Time-based Split**을 엄격히 지켜야 합니다. 무작위로 섞어버리면 실제 운영 환경에서 성능이 처참하게 낮아질 수 있습니다.

---
- **[다음 단계: Part 2. Tabular Deep Learning Models](./Part_2_Model.md)**
- **[이전 단계: CS12 Index](./README.md)**
