# CS04 Part 4. RUL Evaluation & Uncertainty: 남은 시간의 신뢰도

> **"언제 고장 날 것인지 맞히는 것만큼, 그 예측이 얼마나 틀릴 수 있는지 아는 것이 더 중요합니다."**

이 파트에서는 예측된 잔수 수명(RUL)의 정확도를 평가하고, 이상 탐지 모델에서 '알람'을 울릴 임계치(Threshold)를 과학적으로 설정하는 방법을 다룹니다.

---

## 1. RUL 예측 성능 평가 (RMSE & Score)

설비 보전에서는 실제 수명(y)보다 예측 수명(y_hat)이 길게 나오는 것(Over-estimation)을 더 위험하게 봅니다. (미리 점검하는 게 낫기 때문)

```python
import numpy as np
from sklearn.metrics import mean_squared_error

def evaluate_rul(y_true, y_pred):
    """
    y_true: 실제 남은 수명 (단위: Hours)
    y_pred: 예측한 남은 수명
    """
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    
    # 산업용 커스텀 스코어 (Early prediction에 가점을 주는 방식)
    # 실제 수명보다 늦게 예측하면 감점을 더 크게 줌
    diff = y_pred - y_true
    score = np.sum([np.exp(-d/13)-1 if d < 0 else np.exp(d/10)-1 for d in diff])
    
    print(f"RMSE: {rmse:.2f} Hours")
    print(f"Maintenance Risk Score: {score:.2f}")
    
    return rmse, score

# rmse, risk = evaluate_rul(actual_cycles, predicted_cycles)
```

---

## 2. 이상 점수(Anomaly Score) 임계치 설정

정상 데이터의 재구성 오차 분포에서 상위 5% 혹은 Mean + 3*Std 지점을 알람 기준으로 설정합니다.

```python
import matplotlib.pyplot as plt

def set_anomaly_threshold(reconstruction_errors, percentile=95):
    """
    reconstruction_errors: 정상 데이터로 계산한 MSE 리스트
    """
    # 1. 특정 백분위수를 임계치로 선정
    threshold = np.percentile(reconstruction_errors, percentile)
    
    # 2. 분포 시각화
    plt.hist(reconstruction_errors, bins=50, alpha=0.6, label='Normal Error Dist')
    plt.axvline(threshold, color='r', linestyle='--', label=f'Threshold ({percentile}%)')
    plt.title('Anomaly Score Distribution')
    plt.legend()
    plt.show()
    
    return threshold

# alarm_threshold = set_anomaly_threshold(train_mse_list)
```

---

## 🛠️ 실무 팁: Time-to-Action

- **Confidence Interval**: 수명을 단순히 '100시간 남음'이라 하지 말고, '90~110시간 사이(95% 신뢰구간)'로 표현하여 엔지니어가 점검 일정을 유연하게 잡도록 하세요.
- **Moving Threshold**: 설비의 운용 부하가 변함에 따라 정상 상태의 오차 범위도 바뀔 수 있습니다. 최근 N시간의 데이터를 반영한 '이동형 임계치(Dynamic Threshold)' 도입을 고려하세요.

---
- **[다음 단계: Part 5. Edge Streaming & Hybrid Model](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Maintenance Loss & Engine](./Part_3_Train.md)**
