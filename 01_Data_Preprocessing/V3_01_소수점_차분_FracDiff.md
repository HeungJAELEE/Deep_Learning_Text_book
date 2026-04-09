# V3_01. 정상성 확보를 위한 소수점 차분 (Fractional Differentiation)

금융 데이터의 고질적인 문제인 **'기억력 보존(Memory Preservation)'**과 **'정상성(Stationarity)'** 사이의 상충 관계를 해결하기 위한 소수점 차분 기술을 다룹니다.

---

## 1. 전처리의 필요성
- **문제점**: 머신러닝 모델(특히 선형 모델 및 딥러닝)은 정상성 데이터(정제된 시계열)에서 가장 잘 작동하지만, 가격의 로그 차분(Log Return)을 수행하면 데이터의 장기 기억(Long-term Memory)이 유실됩니다.
- **해결책**: 1차 차분(d=1)이 아닌 **소수점 단위 차분(예: d=0.4)**을 수행하여 최소한의 정상성을 확보하면서도 어제의 가격이 오늘의 가격에 미치는 영향을 최대한 보존합니다.

## 2. 핵심 전처리 기법

### [가] FFD (Fixed-width Window Fracdiff)
과거의 모든 데이터를 무한히 사용하는 대신, 일정 가중치(Treshold) 이하로 떨어지는 과거 데이터는 자르고 고정된 윈도우 내에서 소수점 차분 가중치를 적용합니다.
- **Stationarity**: ADF 검정(Augmented Dickey-Fuller)을 통해 통계적 정상성을 확인합니다.
- **Correlation**: 원본 데이터와의 상관관계를 측정하여 기억력이 얼마나 남았는지 확인합니다.

## 3. 실무 구현 (Custom Logic 활용)

```python
import numpy as np
import pandas as pd

def get_weights_ffd(d, thres):
    # [1] 소수점 차분 계수(Weights) 계산
    # d: 차분 계수 (0~1 사이)
    # thres: 가중치 컷오프 임계치 (예: 1e-4)
    w, k = [1.], 1
    while True:
        w_ = -w[-1] / k * (d - k + 1)
        if abs(w_) < thres: break
        w.append(w_)
        k += 1
    return np.array(w[::-1]).reshape(-1, 1)

def frac_diff_ffd(series, d, thres=1e-4):
    # [2] 소수점 차분 적용
    # series: 가격(또는 로그 가격) 데이터프레임
    weights = get_weights_ffd(d, thres)
    width = len(weights) - 1
    df = {}
    
    for name in series.columns:
        series_f = series[name].fillna(method='ffill').dropna()
        res = pd.Series(0, index=series_f.index)
        for i in range(width, series_f.shape[0]):
            res.iloc[i] = np.dot(weights.T, series_f.iloc[i-width:i+1])[0]
        df[name] = res.copy()
    
    return pd.DataFrame(df)

# 실무 예시
# prices = pd.read_csv('samsung_price.csv')
# d_optimized = 0.35 # ADF 검정 통과 및 상관관계 최대화 값 탐색 필요
# fd_prices = frac_diff_ffd(prices[['Close']], d=d_optimized)
```

## 4. 실무 적용 시나리오
> [!IMPORTANT]
> **알고리즘 트레이딩 전략 개발**  
> 단순 수익률(Return) 데이터로 학습한 모델보다 소수점 차분된 가격 데이터를 사용한 모델이 시장의 **추세(Trend)**와 **모멘텀**을 훨씬 더 잘 포착합니다. 기억력을 유지한 채로 정상성만 확보했기 때문에, 과거의 지지/저항선 정보를 모델이 인지할 수 있게 됩니다.

---
> [!TIP]
> **최적의 d 찾기**  
> d 값을 0부터 0.1씩 올려가며 ADF Test를 수행하십시오. p-value가 0.05 이하로 떨어지는 가장 작은 d 값을 찾는 것이 **기억력을 최대한 보존하는 전략**입니다.
