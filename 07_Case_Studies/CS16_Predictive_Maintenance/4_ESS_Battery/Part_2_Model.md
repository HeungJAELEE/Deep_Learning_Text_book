# Case 1.4 Part 2. TFT 모델: 배터리의 수명을 멀리 내다보기

> **"배터리 수명은 직전의 충전 상태뿐만 아니라, 수개월 전의 사용 패턴에도 영향을 받습니다. TFT(Temporal Fusion Transformer)는 이러한 복잡한 시청각적(Temporal) 관계를 스스로 학습합니다."**

## 1. Temporal Fusion Transformer (TFT) 아키텍처
시계열 데이터에서 단기적 변동(Noise)과 장기적 추세(Degradation)를 동시에 포착하기 위해 어텐션 메커니즘을 사용합니다.

```python
# 실제 구현 시에는 PyTorch Forecasting 이나 Darts 라이브러리를 주로 활용합니다.
from pytorch_forecasting import TemporalFusionTransformer

def build_battery_tft(training_data):
    """
    SOH 예측을 위한 TFT 모델 설정
    """
    tft = TemporalFusionTransformer.from_dataset(
        training_data,
        learning_rate=0.03,
        hidden_size=16, # 소규모 배터리 데이터셋에 맞춤
        attention_head_size=4,
        dropout=0.1,
        loss=QuantileLoss() # 예측의 불확실성을 상/하한선으로 제시
    )
    return tft
```

---

# Case 1.4 Part 3. 학습과 검증: 미래를 향한 창(Rolling Window)

배터리 학습 데이터는 시간에 따라 흐르기 때문에, 일반적인 Shuffle 방식의 검증은 불가능합니다. '과거를 보고 미래를 맞히는' 구조를 유지해야 합니다.

## 1. 시계열 교차 검증 (Rolling Window CV)
평균적인 성능을 측정하기 위해 학습 구간을 조금씩 뒤로 밀어가며 검증을 수행합니다.

## 2. 콜드 스타트(Cold Start) 대응
신규 ESS가 설치되었을 때, 학습된 대규모 배터리 군(Fleet)의 데이터를 기반으로 초기 예측값을 제공하는 전략이 실무적으로 매우 중요합니다.

---

## 🛠️ 실무 팁: "예측의 불확실성 관리"
- **Quantile Loss**: 단일 값(Point Estimate)으로 수명을 예측하면 틀릴 확률이 높습니다. 10%, 50%, 90% 백분위수를 함께 예측하여 "수명이 1년 남았을 확률이 90%입니다"라고 제시하는 것이 운영적 측면에서 훨씬 유용합니다.
- **Sensor Failure**: 배터리 셀 하나가 죽거나 센서가 고장나면 모델이 폭주할 수 있습니다. 입력 값의 범위를 체크하는 **Data Validation** 레이어를 학습 파이프라인 전단에 배치하세요.

---
- **[다음 단계: Part 4. RUL 평가와 비즈니스 지표](./Part_4_Eval.md)**
- **[이전 단계: Part 1. 데이터 피처 엔지니어링](./Part_1_Data.md)**
