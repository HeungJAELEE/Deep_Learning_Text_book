# CS02 Part 5. System Integration: 365일 멈추지 않는 AI

> **"모델은 만드는 것보다, 현장의 변화에 맞춰 유지보수하는 것이 10배 더 힘듭니다."**

이 파트에서는 양산 시스템에 배포된 AI 모델의 성능 저하를 감지하는 **Data Drift 모니터링**과 현장 시스템 결합 로직을 다룹니다.

---

## 1. 모델 성능 저하 감지 (Data Drift - PSI)

센서의 특성이 변하거나 부품 교체로 인해 학습 당시의 데이터와 현재 데이터의 분포가 달라지면 모델 성능은 급격히 하락합니다. 이를 분포의 차이(PSI, Population Stability Index)로 감지합니다.

```python
import numpy as np

def calculate_psi(expected, actual, buckets=10):
    """
    공정 데이터 분포 변화 감지 (PSI)
    expected: 모델 학습 시 데이터 분포
    actual: 현재 실시간 수집 데이터 분포
    """
    def get_distribution(data, bins):
        counts, _ = np.histogram(data, bins=bins, density=True)
        return counts + 1e-10 # 0 나누기 방지
    
    # 1. 고정된 구간에 대한 분포 계산
    bins = np.linspace(min(expected.min(), actual.min()), max(expected.max(), actual.max()), buckets+1)
    exp_dist = get_distribution(expected, bins)
    act_dist = get_distribution(actual, bins)
    
    # 2. PSI 수식 계산
    psi = np.sum((act_dist - exp_dist) * np.log(act_dist / exp_dist))
    
    return psi

# psi_score = calculate_psi(training_data['Press_B'], current_data['Press_B'])
# if psi_score > 0.2: print("⚠️ Data Drift 감지 - 모델 재학습 필요")
```

---

## 2. 현장 연동: Mishap detection & Out-of-Control (OOC)

예측값이 정상 범위를 크게 벗어날 때 실시간으로 알람을 발생시키는 가드레일 로직입니다.

```python
def check_ooc_and_alarm(prediction, spec_limit_high, spec_limit_low):
    """
    공정 스펙(Spec) 기반의 알람 로직
    """
    if prediction > spec_limit_high or prediction < spec_limit_low:
        # MES(Manufacturing Execution System)에 인터락 신호 전송 로직
        status = "CRITICAL"
        message = f"Quality Prediction OOC: {prediction:.2f} (Spec: {spec_limit_low}~{spec_limit_high})"
    else:
        status = "NORMAL"
        message = "Quality within spec."
        
    return status, message
```

---

## 🛠️ 실무 트러블슈팅 팁: "어제까지 잘 맞던 모델이 왜 오늘 틀릴까?"

1. **Equipment Aging**: 설비는 늙습니다. 주기적으로 모델을 재학습(Incremental Learning)하거나 최신 데이터 가중치를 높이는 전략이 필요합니다.
2. **Maintenance Effect**: 부품 교체 직후에는 데이터의 성질이 바뀌므로, 교체 이력 데이터를 모델 입력에 포함하거나 교체 후 초기 데이터로 Fine-tuning 하세요.
3. **Data Quality Monitor**: 모델 추론 전, 누락된 피처가 있는지 또는 말도 안 되는 센서값(Outlier)이 들어왔는지 검증하는 '전처리기 검증(Input Guard)'을 반드시 설치하세요.

---

## 🌟 축하합니다!
생산기술 분야의 AI 인프라 구축을 위한 여정을 마쳤습니다. 이제 이 도구들로 현장의 수율 1%를 찾아 떠나보세요.

---
- **[이전 단계: Part 4. RCA & XAI Analysis](./Part_4_Eval.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
