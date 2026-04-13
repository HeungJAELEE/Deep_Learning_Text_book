# CS14 Part 3. Probabilistic Training: 불확실성의 크기를 측정하다

> **"100개가 팔릴 것이라고 단정하는 것은 위험합니다. 대신 '90% 확률로 80~120개 사이가 팔릴 것'이라고 말하는 AI가 물류의 리스크를 줄입니다."**

리테일 현장에서는 단순히 미래의 평균값(Point Forecast)을 아는 것보다, 그 예측이 얼마나 틀릴 수 있는지(Uncertainty)를 아는 것이 훨씬 중요합니다. 이를 위해 **Quantile Loss(분위수 손실)**를 활용합니다.

---

## 1. Quantile Regression (분위수 회귀)

AI 모델이 하나의 값이 아닌, 여러 분위수(p10, p50, p90)를 동시에 출력하도록 학습합니다.

```python
# [Conceptual Logic with PyTorch Forecasting]
import torch
from pytorch_forecasting.metrics import QuantileLoss

# p10: 보수적 판매(과소 예측), p50: 중간(평균), p90: 공격적 판매(과대 예측)
loss_fn = QuantileLoss(quantiles=[0.1, 0.5, 0.9])

def training_step(batch, model, optimizer):
    x, y = batch
    y_pred = model(x)
    
    # Quantile Loss는 실제값(y)이 예측된 범위 밖에 있을 때 더 큰 패널티를 줌
    loss = loss_fn(y_pred, y)
    loss.backward()
    optimizer.step()
```

---

## 2. 확률적 재고 보충 시뮬레이션

예측된 범위를 바탕으로 '재고 부족 확률(Stock-out Probability)'을 계산하여 발주 시점과 양을 결정합니다.

```python
def estimate_stockout_risk(inventory_level, p90_forecast):
    """
    inventory_level: 현재 재고
    p90_forecast: 공격적으로 봤을 때 예상되는 최대 판매량
    """
    if inventory_level < p90_forecast:
        # 최악의 경우(수요 폭발) 재고가 부족해질 위험이 있음
        risk_score = (p90_forecast - inventory_level) / p90_forecast
        return risk_score
    return 0.0
```

---

## 🛠️ 실무 팁: "공격적 발주 vs 보수적 발주"

- **Criticality-based Quantile Selection**: 신선식품처럼 유통기한이 짧은 상품은 p50(평균) 위주로 보수적으로 발주해야 폐기 손실을 줄일 수 있습니다. 반면, 건전지나 생수처럼 비축 가능한 상품은 p90(공격적) 수준으로 발주하여 고객이 헛걸음하지 않게 해야 합니다.
- **DeepAR for Long-term Correlation**: 아마존에서 사용하는 DeepAR 모델은 RNN을 사용해 미래 판매량의 '확률 분포' 자체를 추정합니다. 데이터가 많은 대형 이커머스에서는 단순 분위수 회귀보다 더 견고한 결과를 낼 수 있습니다.
- **Backtesting with Replay**: 최선의 모델을 골랐다면, 과거 1년의 데이터로 돌아가 **"이 AI를 믿고 발주했다면 품절과 폐기가 얼마나 줄었을까?"**를 시뮬레이션(Backtesting) 하세요. 이 수치가 경영진을 설득하는 가장 강력한 무기입니다.

---
- **[다음 단계: Part 4. Safety Stock & Replenishment](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Temporal Fusion Transformer (TFT)](./Part_2_Model.md)**
