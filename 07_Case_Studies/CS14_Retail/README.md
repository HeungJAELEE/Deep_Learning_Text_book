# CS14. 리테일 물류(Retail): 재고의 미래를 읽다

> **"팔릴 물건을 미리 알고, 최적의 경로로 배송하는 것. 리테일 테크의 핵심은 데이터로 시간과 비용의 낭비를 없애는 것입니다."**

본 패키지는 이커머스 및 오프라인 매장의 **수요 예측(Demand Forecasting)**, **재고 최적화(Inventory Optimization)**, 그리고 **라스트 마일 배송(Last-mile Delivery)**을 위한 시계열 및 강화학습 기술을 다룹니다.

---

## 🛠️ Technical Stack & Library Setup

정밀한 수요 예측 및 최적화 연산을 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 시계열 예측 (Prophet, NeuralProphet, Darts)
pip install prophet neuralprophet darts

# 2. 딥러닝 기반 시계열 (TFT, N-BEATS)
pip install pytorch-forecasting

# 3. 경로 및 수치 최적화 (OR-Tools)
pip install ortools

# 4. 강화학습 (재고 정책 학습용)
pip install stable-baselines3 shimmy
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Multi-factor Time Series Data](./Part_1_Data.md)**: 
   - 가격, 프로모션, 날씨 등 외부 변수를 포함한 수요 데이터 정규화.
2. **[Part 2. Temporal Fusion Transformer (TFT)](./Part_2_Model.md)**: 
   - 장기적 패턴과 단기적 변동을 동시에 잡는 최신 시계열 아키텍처.
3. **[Part 3. Probabilistic Forecasting](./Part_3_Train.md)**: 
   - '얼마나 팔릴까'가 아닌 '최악의 경우 재고가 부족할 확률'을 학습하기.
4. **[Part 4. Safety Stock & Replenishment](./Part_4_Eval.md)**: 
   - 비용 함수를 이용한 최적의 안전 재고 수준(Safety Stock) 산출.
5. **[Part 5. Route Optimization & Last-mile](./Part_5_Advanced.md)**: 
   - 수만 건의 배송 건을 최단 시간으로 배차하는 TSP/VRP 문제 해결.

---

## 🧪 Quick Test: Holiday Effect Visualization

명절이나 이벤트(블랙프라이데이 등) 기간의 급격한 수요 변동을 감지하는 기초 코드입니다.

```python
import pandas as pd
from prophet import Prophet

def factor_holiday_impact(df, holidays_df):
    """
    df: ['ds', 'y'] (날짜, 판매량)
    holidays_df: ['ds', 'holiday'] (날짜, 이벤트명)
    """
    model = Prophet(holidays=holidays_df)
    model.fit(df)
    
    # 향후 30일 예측
    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)
    
    # 이벤트로 인한 추가 수요(holiday_effect) 확인
    return forecast[['ds', 'yhat', 'holidays']]
```

---

## 📚 References & Resources

- **Temporal Fusion Transformer (TFT)**: "Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting" (Lim et al., 2021) - [arXiv:1912.09363](https://arxiv.org/abs/1912.09363)
- **Prophet**: "Forecasting at Scale" (Taylor & Letham, 2017) - [PeerJ Preprints](https://peerj.com/preprints/3190/)
- **Vehicle Routing Problem (VRP)**: "The Vehicle Routing Problem" (Toth & Vigo, 2002) - [SIAM](https://epubs.siam.org/doi/book/10.1137/1.9780898718515)
- **Theory & Architecture**:
  - [C09: Transformer (시계열 변화 예측 전략 - TFT/N-BEATS)](../../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md)
  - [C14: Deep Reinforcement Learning (재고 및 경로 최적화)](../../02_Deep_Learning_Models/Chapters/C14_Deep_Reinforcement_Learning_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)

---
- **[이전 단계: 리테일 물류 직무 가이드](../../Job_guide/J14_Retail_Logistics_Inventory.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
