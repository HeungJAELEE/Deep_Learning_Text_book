# CS12 Part 4. Fraud Evaluation: 오탐과 미탐의 경제학

> **"110개 중 1건만 사기인 상황에서 정확도 99%는 아무 의미가 없습니다. 진짜 중요한 것은 '고객의 불편(오탐)'과 '금전적 손실(미탐)' 사이의 절묘한 균형입니다."**

사기 감지 모델의 평가는 일반적인 정확도(Accuracy) 대신 클래스 불균형에 강한 지표를 사용해야 하며, 비즈니스 관점의 비용(Cost)을 정밀하게 계산해야 합니다.

---

## 1. AUPRC (Area Under Precision-Recall Curve)

부정 거래처럼 정답(Fraud)의 비율이 극도로 적은 경우, ROC-AUC보다는 AUPRC가 모델의 변별력을 훨씬 정밀하게 보여줍니다.

```python
from sklearn.metrics import average_precision_score

def evaluate_fraud_model(y_true, y_scores):
    # AUPRC 점수 계산
    auprc = average_precision_score(y_true, y_scores)
    print(f"AUPRC (Precision-Recall AUC): {auprc:.4f}")
    return auprc
```

---

## 2. 비용 기반 평가 (Cost-Sensitive Metric)

- **미탐 비용(False Negative)**: 사기를 못 잡아 발생한 실제 금전적 손실액.
- **오탐 비용(False Positive)**: 정상 결제를 막아 발생한 고객 불만 및 향후 이탈 비용.

```python
def calculate_business_loss(y_true, y_pred, txn_amounts):
    """
    y_true: 실제 사기 여부, y_pred: 모델 예측, txn_amounts: 결제 금액
    """
    total_loss = 0
    for true, pred, amt in zip(y_true, y_pred, txn_amounts):
        if true == 1 and pred == 0: # 미탐 (사기 못 잡음)
            total_loss += amt # 결제 금액 전체가 손실
        elif true == 0 and pred == 1: # 오탐 (정상 고객 차단)
            total_loss += 50000 # 고객 불편 보상/이탈 기회비용 (가상 수치)
            
    return total_loss
```

---

## 🛠️ 실무 팁: "FDS 성능의 실체"

- **FPR (False Positive Rate) 상한선**: 실무에서는 "정상 고객 오탐률을 0.1% 이하로 유지하면서 최대한 사기를 잡아라"는 식의 제약 조건이 붙습니다. 무작정 사기를 잘 잡는 모델이 아니라, **제안된 오탐 범위를 지키는 모델**이 최고입니다.
- **Bootstrapping**: 데이터가 적은 사기 클래스에 대해 여러 번 샘플링하여 성능의 편차를 확인하세요. 특정 기간에만 잘 맞는 모델은 위험합니다.
- **Fraud Score Calibration**: 모델이 내뱉는 0~1 사이의 점수가 실제 '확률'을 의미하도록 보정(Calibration)해야 합니다. 그래야 "점수가 0.9 이상이면 즉시 차단, 0.7~0.9면 확인 전화" 같은 정밀한 대응 시나리오를 짤 수 있습니다.

---
- **[다음 단계: Part 5. Real-time Serving & Risk Control](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Graph Intelligence for AML](./Part_3_Train.md)**
