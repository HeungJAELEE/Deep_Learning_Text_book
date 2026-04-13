# CS09 Part 4. Maintenance Evaluation: AI의 가치를 증명하다

> **"AI의 성공은 정확도가 아니라, '고장을 며칠 전에 예견했는가'와 '그로 인해 얼마를 아꼈는가'로 평가되어야 합니다."**

플랜트 분야의 AI 모델 평가는 통계적 지표를 비즈니스 가치(ROI)로 전환하는 과정이 포함되어야 실무적인 설득력을 얻습니다.

---

## 1. RUL 예측 정확도 (Score Function)

NASA C-MAPSS에서 사용하는 방식으로, 늦게 예측하는 것보다 일찍 예측하는 것에 가중치를 둚으로써 보수적이고 안전한 정비를 유도합니다.

```python
import numpy as np

def score_function(y_true, y_pred):
    """
    RUL 오차에 따른 페널티 계산 (조기 예측보다 지연 예측에 큰 페널티)
    """
    diff = y_pred - y_true
    score = 0
    for d in diff:
        if d < 0: # 일찍 예측한 경우 (보수적)
            score += np.exp(-d / 13) - 1
        else: # 늦게 예측한 경우 (위험함)
            score += np.exp(d / 10) - 1
    return score
```

---

## 2. Lead Time (사전 경보 시간)

실제 고장이 나기 몇 시간/며칠 전에 AI가 이상 징후를 발견했는지 측정합니다.

```python
def calculate_lead_time(actual_failure_time, first_alert_time):
    # 단위: Hours or Days
    # 정비 팀이 부품을 준비하고 투입되는 데 필요한 최소 시간(예: 48시간) 확보 여부 확인
    return actual_failure_time - first_alert_time
```

---

## 🛠️ 실무 팁: "경영진을 설득하는 KPI"

- **Unplanned Down-time Reduction**: AI 도입 전후로 계획되지 않은 설비 정지 시간이 얼마나 줄었는지 비교하세요. 1시간의 가동 중단이 수십 억 원의 손실인 플랜트에서는 가장 강력한 지표입니다.
- **Maintenance Cost Optimization**: 멀쩡한 부품을 미리 가는 '과잉 정비'와 고장 후 고치는 '사후 정비' 사이의 최적점을 찾았는지 분석하세요. AI 기반 **필요 시 정비(Condition Based Maintenance)**를 통해 소모품 교체 주기를 10~20%만 늘려도 엄청난 비용이 절감됩니다.
- **Safety Incident Zero**: 고장 예측을 통해 화재나 가스 누출 같은 사고를 미연에 방지했다면, 이는 금액으로 환산할 수 없는 최고의 성과입니다.

---
- **[다음 단계: Part 5. Digital Twin & Hybrid Modeling](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Anomaly Detection Training](./Part_3_Train.md)**
