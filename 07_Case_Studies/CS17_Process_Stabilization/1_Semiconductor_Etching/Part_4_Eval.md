# Case 2.1 Part 4. 평가와 시각화: 가상 계측의 정확도 검증

> **"가상 계측(VM) 모델의 성패는 실제 계측값(Metrology)과의 상관관계(Correlation)에 달려 있습니다. 모델이 단순 평균으로 수렴(Regression to the Mean)하지 않는지 확인해야 합니다."**

## 1. 주요 성능 지표 (KPI)
- **$R^2$ Score**: 실제 계측값의 변동을 모델이 얼마나 설명하는지 측정.
- **MAPE (Mean Absolute Percentage Error)**: 나노 단위 공정이므로 상대적인 오차율 관리가 중요합니다.
- **W2W (Wafer-to-Wafer) Variations**: 웨이퍼 간 산포를 모델이 잘 따라가는지 추세 분석.

```python
from sklearn.metrics import r2_score, mean_absolute_error

def evaluate_vm_model(y_true, y_pred):
    """
    가상 계측 정확도 평가
    """
    r2 = r2_score(y_true, y_pred)
    mae = mean_absolute_error(y_true, y_pred)
    # 산점도(Scatter Plot) 시각화가 실무에서 매우 중요함
    return {"R2": r2, "MAE": mae}
```

## 2. 계측 제외 필터 (Metrology Skip Filter)
가상 계측의 실전 목표는 실제 계측을 **'얼마나 건너뛸 수 있는가'**입니다. 예측 오차가 특정 임계치 이내인 경우에만 계측을 스킵하는 로직을 평가 지표에 포함합니다.

---

# Case 2.1 Part 5. 고도화: FDC와 가상 계측의 통합

단순히 두께를 예측하는 것을 넘어, 설비의 이상 징후를 분류(Classification)하는 **FDC(Fault Detection & Classification)** 시스템으로 확장합니다.

## 1. 이상 탐지 기반의 가상 계측 보정
센서 데이터에 이상 징후(Fault)가 감지된 경우, 가상 계측 모델은 신뢰도가 급격히 떨어집니다. 이때 시스템이 자동으로 "예측 불가능: 설비 점검 필요" 알람을 발생시키도록 설계합니다.

## 2. OOC (Out of Control) 억제
가상 계측을 통해 공정 결과가 스펙(Spec)을 벗어날 것으로 예측되면, 설비 제어기(APC, Advanced Process Control)와 연동하여 다음 웨이퍼의 식각 시간을 실시간으로 조정하는 단계까지 고도화합니다.

---

## 🛠️ 실무 팁: "품질 리스크 관리"
- **Edge Deployment**: 데이터 보안과 지연 시간(Latency) 문제로 인해 공정 AI는 팹 내부의 서버나 설비 부착형 PC에 배포되는 경우가 많습니다. 모델을 **ONNX**나 **TensorRT**로 경량화하여 실시간성(ms 단위)을 확보하세요.
- **False Alarm Suppression**: 센서 노이즈로 인한 가짜 알림(False Alarm)은 현장 엔지니어의 피로도를 높입니다. 룰 기반(Rule-based) 알람과 AI 예측을 앙상블하여 정밀도를 높이세요.

---
- **[이전 단계: Part 3. 학습 및 챔버 편차 보정 전략](./Part_3_Train.md)**
- **[CS17 메인이동](../README.md)**
