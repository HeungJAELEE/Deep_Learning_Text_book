# Case 1.4 Part 4. 평가와 정교화: 잔존 수명(RUL)의 정확도 측정

> **"SOH가 80%라는 수치보다 중요한 것은, '그래서 언제 교체해야 하는가?'에 대한 답입니다. RUL(Remaining Useful Life) 예측의 오차는 설비 운영의 비용과 직결됩니다."**

배터리 수명 예측의 성능은 단일 시점이 아닌, 전체 수명 궤적(Trajectory)을 얼마나 잘 따라가는지로 평가합니다.

## 1. RUL (Remaining Useful Life) 지표
- **RMSE (Root Mean Square Error)**: 실제 잔여 수량(Cycles/Days)과 예측값 사이의 거리.
- **RUL Accuracy**: 수명 종료(End of Life, 보통 SOH 80%) 시점을 얼마나 정확히 맞췄는지 %로 환산.

```python
def calculate_rul_error(y_true_eol, y_pred_eol):
    """
    수명 종료 시점(EOL) 예측 오차 계산
    """
    error = np.abs(y_true_eol - y_pred_eol)
    relative_error = (error / y_true_eol) * 100
    return relative_error # (%)
```

## 2. 신뢰 구간(Confidence Interval) 시각화
TFT 모델의 Quantile Loss를 활용하여 예측값의 상/하한선을 함께 표시함으로써, 최악의 시나리오(수명 급단축)에 대비할 수 있게 합니다.

---

# Case 1.4 Part 5. 고도화: 열폭주 전조 현상 탐지와 화재 예방

SOH 예측을 넘어, ESS의 가장 큰 잠재적 위험인 **화재(Thermal Runaway)**를 AI로 사전에 차단하는 시스템을 구축합니다.

## 1. 다각적 이상 탐지 (Multi-Criteria Detection)
- **온도 상승률 (dT/dt)**: 특정 셀의 온도가 주변 셀보다 급격히 오르는 현상 포착.
- **전압 불균형 (Voltage Imbalance)**: 셀 간 전압 차이가 벌어지는 구간의 비정상 패턴 학습.

## 2. 가상 센서 (Virtual Sensor)
물리적으로 센서를 달 수 없는 셀 내부의 온도를 전류/전압 데이터를 통해 AI가 추정하여 과부하 시 사전에 차단 명령을 내립니다.

---

## 🛠️ 실무 팁: "안전이 최우선"
- **Edge-Cloud Hybrid**: SOH 같은 장기 추세는 클라우드에서 분석하고, 열폭주 같은 초단위 이상은 엣지(BMS 가드)에서 10ms 이내로 즉시 차단하도록 이중화 설계를 하세요.
- **Explainable Safety**: "화재 위험 80%"라고 알림을 줄 때, 어떤 셀의 어떤 피처(예: 내부 저항 급증)가 원인인지 명시하여 관리자가 즉시 특정 셀을 분리할 수 있게 지원해야 합니다.

---
- **[이전 단계: Part 3. 시계열 학습 및 검증 전략](./Part_3_Train.md)**
- **[CS16 메인으로 이동](../README.md)**
