# Case 1.4 Part 3. 학습과 검증: 미래를 향한 창(Rolling Window)

> **"배터리 학습 데이터는 시간에 따라 흐르기 때문에, 일반적인 Shuffle 방식의 검증은 불가능합니다. '과거를 보고 미래를 맞히는' 구조를 유지해야 합니다."**

## 1. 시계열 교차 검증 (Rolling Window CV)
평균적인 성능을 측정하고 과적합을 방지하기 위해 학습 구간을 조금씩 뒤로 밀어가며 검증을 수행합니다.

```python
from sklearn.model_selection import TimeSeriesSplit

def time_series_cv(data, n_splits=5):
    """
    배터리 노화 데이터의 시계열 교차 검증 수행
    """
    tscv = TimeSeriesSplit(n_splits=n_splits)
    for train_index, test_index in tscv.split(data):
        train_data = data.iloc[train_index]
        test_data = data.iloc[test_index]
        # 모델 학습 및 검증 코드...
```

## 2. 가중치 학습 (Sample Weighting)
배터리 수명 말기(End of Life) 데이터는 초기 데이터보다 수량은 적지만 수명 예측에는 훨씬 중요합니다. 성능 향상을 위해 노화가 진행된 샘플에 더 큰 가중치를 부여합니다.

---

## 🛠️ 실무 팁: "실제 현장의 제약 대응"
- **Cold Start**: 신규 ESS 설비는 데이터가 아예 없습니다. 이때는 유사한 사양의 다른 ESS 선단(Fleet) 데이터를 사전 학습(Pre-train)하여 배포한 뒤, 데이터가 쌓임에 따라 해당 설비에 최적화(Incremental Learning)하세요.
- **Normalization Strategy**: 배터리마다 용량(Capacity)이 다릅니다. 절대적인 Ah 값보다는 초기 용량 대비 현재 용량의 비율(%)인 SOH로 레이블링해야 모델의 범용성이 확보됩니다.

---
- **[다음 단계: Part 4. RUL 평가와 비즈니스 지표](./Part_4_Eval.md)**
- **[이전 단계: Part 2. TFT 모델 아키텍처](./Part_2_Model.md)**
