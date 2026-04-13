# CS14 Part 4. Practical Evaluation: 숫자로 증명하는 물류의 효율

> **"예측이 100% 맞을 수는 없습니다. 하지만 AI를 통해 재고 회전율을 10%만 높일 수 있어도, 기업은 수조 원의 현금을 확보할 수 있습니다."**

리테일 수요 예측은 단순 오차(MSE)를 넘어, 비즈니스에 실제 돈을 벌어다 주는 지표로 평가해야 합니다.

---

## 1. 가중 평균 절대 비율 오차 (wMAPE)

판매량이 많은 상품의 오차가 더 치명적이므로, 전체 판매량 대비 오차의 비중을 측정합니다.

```python
def calculate_wmape(y_true, y_pred):
    """
    y_true: 실제 판매량 리스트, y_pred: 예측 판매량 리스트
    """
    total_abs_error = np.sum(np.abs(y_true - y_pred))
    total_actual_sales = np.sum(y_true)
    
    wmape = total_abs_error / total_actual_sales
    return wmape
```

---

## 2. 재고 회전율 및 품절률 (Stock-out Rate)

- **Stock-out Rate**: 수요가 있었으나 재고가 없어 못 판 비율. (기회 손실)
- **Overstock Rate**: 수요가 없는데 재고가 남아 폐기하거나 보관료가 발생한 비율.
- **Inventory Turnover (재고 회전율)**: "재고가 창고에 머무는 시간". AI 최적화의 궁극적인 목표입니다.

```python
def evaluate_inventory_efficiency(on_hand, demand):
    """
    on_hand: 현재고, demand: 실제 수요
    """
    shortage = np.maximum(0, demand - on_hand)
    excess = np.maximum(0, on_hand - demand)
    
    stock_out_prob = np.mean(shortage > 0)
    avg_turnover_days = np.mean(on_hand / (demand + 1e-6))
    
    return stock_out_prob, avg_turnover_days
```

---

## 🛠️ 실무 팁: "리테일 평가의 관전 포인트"

- **Bias Check (편향성 확인)**: 모델이 항상 실제보다 낮게 예측(Under-forecast)하는지, 혹은 높게 예측(Over-forecast)하는지 확인하세요. 한쪽으로 쏠린 모델은 재고 관리 시스템을 망가뜨립니다.
- **Peak Accuracy**: 명절이나 이벤트 기간의 예측 정확도는 평시보다 중요합니다. 해당 기간의 가중치를 2~3배 높인 별도의 평가 지표(Event wMAPE)를 관리하세요.
- **Lead-time Aware Metrics**: 내일 당장의 예측보다, 물건이 입고되는 데 걸리는 시간(Lead-time, 예: 7일) 기간 동안의 **누적 수요(Cumulative Demand)**가 얼마나 정확한지가 발주 결정에 더 큰 영향을 줍니다.

---
- **[다음 단계: Part 5. Route Optimization & Last-mile](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Probabilistic Forecasting](./Part_3_Train.md)**
