# CS06 Part 4. Reliability Metrics: 안전을 수치화하다

> **"모델이 얼마나 똑똑한지가 아니라, 얼마나 '정직하고 강건한가'를 측정하는 것이 신뢰성 평가의 핵심입니다."**

ADAS 신뢰성 평가에서는 일반적인 정확도/정밀도 지표 외에, 모델의 확신도와 실제 성공률 사이의 차이를 나타내는 **Calibration Error**와 **Robustness** 지표를 사용합니다.

---

## 1. ECE (Expected Calibration Error)

예측 확률을 여러 구간(Bin)으로 나누고, 각 구간에서의 `평균 정확도`와 `평균 확신도` 사이의 오차를 계산합니다. 이 수치가 낮을수록 모델은 정직한 것입니다.

```python
import numpy as np

def calculate_ece(confidences, predictions, labels, n_bins=10):
    """
    confidences: 모델이 출력한 최대 확률값들
    predictions: 예측된 클래스 인덱스
    labels: 실제 정답 클래스 인덱스
    """
    bin_boundaries = np.linspace(0, 1, n_bins + 1)
    ece = 0
    
    for i in range(n_bins):
        # 현재 구간(bin)에 해당하는 인덱스 추출
        mask = (confidences > bin_boundaries[i]) & (confidences <= bin_boundaries[i+1])
        if np.sum(mask) > 0:
            avg_acc = np.mean(predictions[mask] == labels[mask])
            avg_conf = np.mean(confidences[mask])
            ece += np.sum(mask) * np.abs(avg_acc - avg_conf)
            
    return ece / len(confidences)
```

---

## 2. Reliability Diagram (신뢰성 도표)

구간별 정확도와 확신도를 시각화하여, 모델이 어느 정도 과신(Over-confident)하거나 소신(Under-confident)하는지를 한눈에 파악합니다.

```python
import matplotlib.pyplot as plt

def plot_reliability_diagram(avg_accs, avg_confs):
    plt.bar(np.arange(len(avg_accs)), avg_accs, alpha=0.5, label='Actual Accuracy')
    plt.plot(np.arange(len(avg_confs)), avg_confs, color='red', marker='o', label='Confidence')
    plt.xlabel('Confidence Bins')
    plt.ylabel('Accuracy / Confidence')
    plt.legend()
    plt.show()
```

---

## 🛠️ 실무 팁: "사고를 막는 마지막 보루 (Safety Metric)"

- **mPC (mean Performance under Corruption)**: Part 1에서 시뮬레이션한 안개, 노이즈 등 오염된 데이터셋 15종에 대한 평균 성능 점수입니다. **Clean 데이터 점수 대비 하락 폭이 20% 이내**여야 양산 수준의 신뢰성을 인정받습니다.
- **Fail-Safe Trigger Point**: ECE를 기반으로 모델이 "저는 자신 없습니다"라고 판단할 임계치(Threshold)를 설정합니다. 예를 들어, 확신도가 70% 미만으로 떨어지는 순간 ADAS는 경고음을 울리거나 운전자에게 제어권을 즉시 넘기는 로직을 설계해야 합니다.

---
- **[다음 단계: Part 5. Fail-Safe System & Multi-Model](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Calibration & Confidence Train](./Part_3_Train.md)**
