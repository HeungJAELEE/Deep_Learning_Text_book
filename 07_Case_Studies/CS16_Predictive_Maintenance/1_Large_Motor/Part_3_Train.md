# Case 1.1 Part 3. 학습과 임계치: 경계선을 결정하는 지혜

> **"모델이 학습을 마쳤다고 해서 시스템이 완성된 것은 아닙니다. '어느 정도의 오차부터 고장으로 볼 것인가?'라는 임계치 설정이 실제 현장의 신뢰도를 결정합니다."**

이상 탐지 시스템의 성패는 오탐(False Alarm)과 미탐(Missed Detection) 사이의 균형을 잡는 임계치(Threshold) 설정에 달려 있습니다.

---

## 1. 이상 탐지 임계치 설정 (Threshold Strategy)
학습 데이터(정상 데이터)에서 모델이 내는 오차의 최대치나 통계적 분포를 기반으로 기준선을 정합니다.

```python
# 정상 데이터에 대한 오차 분포 계산
train_pred = model.predict(X_train)
train_mae_loss = np.mean(np.abs(train_pred - X_train), axis=1)

# 방법 A: 최대값 기반 (보수적)
threshold_max = np.max(train_mae_loss)

# 방법 B: 평균 + 3 * 표준편차 (통계적, 99.7% 신뢰구간)
threshold_std = np.mean(train_mae_loss) + (3 * np.std(train_mae_loss))
```

## 2. 조기 종료(Early Stopping)와 모델 체크포인트
정상 데이터만 과적합(Overfitting)되지 않도록 검증 오차가 줄지 않으면 학습을 멈추어야 합니다.

---

# Case 1.1 Part 4. 평가와 시각화: 수치 너머의 의미 찾기

단순히 Loss가 낮다고 좋은 모델이 아닙니다. 실제 현장에서 이 알람이 얼마나 유의미했는지를 평가해야 합니다.

## 1. 잔차(Residual) 시각화
정상 구간과 고장 구간의 오차 변화를 그래프로 시각화하여 임계치가 적절한지 판단합니다.

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.plot(mae_loss, label='Reconstruction Error')
plt.axhline(y=threshold_std, color='r', linestyle='--', label='Warning Threshold')
plt.title('Vibration Anomaly Detection')
plt.legend()
plt.show()
```

## 2. 고장 조기 경보 시간 (Lead Time)
이상의 첫 징후가 포착된 시점과 실제 설비 정지 시점 사이의 간격을 측정합니다. 이 시간이 길수록 정비 리소스를 확보하기 유리합니다.

---

## 🛠️ 실무 팁: "평가의 함정 피하기"
- **Seasonal Drift**: 여름철 냉각 팬 가동으로 인한 진동 상승을 '고장'으로 오인할 수 있습니다. 계절이나 계통 부하에 따른 **Dynamic Threshold** 도입을 검토하세요.
- **Precision vs Recall**: 공장 운영팀은 '잦은 가짜 알람(Low Precision)'을 싫어하고, 정비팀은 '고장 누락(Low Recall)'을 두려워합니다. 두 부서의 합의점을 찾는 것이 알고리즘 최적화보다 중요합니다.

---
- **[다음 단계: Part 5. 엣지 배포 및 현장 적용](./Part_5_Advanced.md)**
- **[이전 단계: Part 2. 모델 설계](./Part_2_Model.md)**
