# CS14 Part 2. Demand Forecasting Model: 시간의 마디를 읽다

> **"전통적인 시계열 통계(ARIMA)는 직선적이지만, 딥러닝은 계절성과 돌발 변수 사이의 비선형적인 파동을 읽어냅니다."**

리테일 수요 예측의 최신 표준은 **Temporal Fusion Transformer (TFT)**입니다. 이 모델은 수많은 상품의 시계열 데이터를 동시에 학습(Multi-series)하면서도, 각 시점에서 어떤 변수가 중요하게 작용했는지 보여주는 강점이 있습니다.

---

## 1. Temporal Fusion Transformer (TFT) 아키텍처

내일뿐만 아니라 다음 30일까지의 판매량을 한꺼번에 예측(Multi-horizon)하며, **Variable Selection Network**를 통해 불필요한 노이즈 변수를 걸러냅니다.

```python
from pytorch_forecasting import TemporalFusionTransformer, TimeSeriesDataSet

def setup_tft_model(training_data):
    # training_data: TimeSeriesDataSet 객체 (시공간 정보 포함)
    tft = TemporalFusionTransformer.from_dataset(
        training_data,
        learning_rate=0.03,
        hidden_size=64, # 특징 표현 용량
        attention_head_size=4, # 다중 시점을 보는 눈의 개수
        dropout=0.1,
        loss=QuantileLoss(), # 단순 값이 아닌 확률 범위를 예측
        log_interval=10
    )
    return tft
```

---

## 2. 계층적 계통 학습 (Hierarchical Matching)

개별 상품 단위의 예측은 변동이 너무 큽니다. '매장 전체 -> 카테고리 전체 -> 개별 상품' 순서로 예측을 맞춰나가는(Top-down or Bottom-up Reconciliation) 기법을 사용합니다.

```python
# [Conceptual Logic]
# 1. 상위 그룹(예: 신선식품 전체)의 예측 정확도는 상대적으로 높음
# 2. 하위 상품(예: 특정 브랜드 우유)의 예측 합을 상위 그룹의 값에 비례하여 조정
# 3. 전체적인 재고 밸런스 유지
```

---

## 🛠️ 실무 팁: "예측을 넘어 운영으로"

- **Intermittent Demand**: 가끔씩만 팔리는 고가의 가전제품이나 수리 부품은 일반적인 시계열 모델로 예측하기 어렵습니다. 이때는 판매 간격(Interval)과 판매량(Amount)을 분리하여 예측하는 **Croston's Method**나 그 변형 모델을 사용하는 것이 정답입니다.
- **Cold-Start for New Products**: 신제품은 과거 이력이 없습니다. '기존 유사 상품'의 임베딩 정보를 차용하거나, 상품 속성(가격대, 색상, 소재)만으로 초동 판매량을 예측하는 **Zero-shot Forecasting** 기법을 시도하세요.
- **Explainable Attention**: TFT의 셀프 어텐션 가중치를 분석하면 "명절 1주일 전에는 '가격'보다 '배송 가능 여부'가 더 큰 영향을 주었다"는 인사이트를 도출할 수 있습니다. 이를 마케팅 부서에 공유하는 것 자체가 데이터 과학자의 큰 기여입니다.

---
- **[다음 단계: Part 3. Probabilistic Forecasting](./Part_3_Train.md)**
- **[이전 단계: Part 1. Multi-factor Time Series Data](./Part_1_Data.md)**
