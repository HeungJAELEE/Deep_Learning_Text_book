# CS08 Part 4. Alert Eval: 생명을 구하는 평가 지표

> **"잦은 오경보는 안전 요원을 둔감하게 만들어 실제 위급 상황을 놓치게 합니다. AI의 실력은 '조용히 지키고 있다가 단 한 번의 위기를 정확히 알리는 것'에 있습니다."**

산업 안전 모델의 평가는 단순한 정확도 수치보다, 현장 운영 효율을 떨어뜨리지 않으면서도 골든타임을 확보할 수 있는지를 중심으로 측정해야 합니다.

---

## 1. FAR (False Alarm Rate, 오경보율)

1시간 또는 하루 동안 모델이 잘못된 위험 경보를 얼마나 울렸는지 측정합니다.

```python
def calculate_far(total_alarms, false_alarms, observation_hours):
    """
    현장에서는 보통 '시간당 오경보 횟수'를 핵심 지표로 봅니다.
    """
    far_per_hour = false_alarms / observation_hours
    return far_per_hour # 예: 0.1 (10시간에 한 번 꼴)
```

---

## 2. Miss Rate (미검지율) 및 지연 시간(Latency)

실제 위험 상황이 발생했을 때 이를 놓치지 않았는지(Recall), 그리고 감지 후 경보 발송까지 몇 초가 걸렸는지 측정합니다.

```python
def evaluate_emergency_response(event_start_time, alert_time):
    # 골든타임 이내(예: 3초 이내) 경보 발송 여부
    response_latency = alert_time - event_start_time
    is_safe_response = response_latency < 3.0
    return response_latency, is_safe_response
```

---

## 🛠️ 실무 팁: "현장 도입을 위한 마지막 관문"

- **Criticality Weighting**: 안전모 미착용(경고 수준)과 작업자 추락(응급 수준)의 미검지 페널티는 달라야 합니다. **치명적인 사고일수록 Recall을 100%에 가깝게** 세팅하고, 경미한 규칙 위반은 오경보를 줄이는 쪽으로 정밀하게 튜닝합니다.
- **Occlusion Confidence**: 작업자의 신체 절반 이상이 가려졌을 때 모델이 출력하는 결과는 신뢰하지 않도록 하세요. 억지로 추측하다가 발생하는 오경보가 가장 빈번한 문제입니다.
- **Environmental Stress Test**: 공장의 용접 불꽃, 갑작스러운 전등 꺼짐, 지게차의 전조등 등은 Vision AI의 가장 큰 적입니다. 이런 상황에서도 **'무반응'**하거나 **'안전하게 대기'**하는지 테스트해야 합니다.

---
- **[다음 단계: Part 5. Integration with Industrial IoT](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Action Recognition Training](./Part_3_Train.md)**
