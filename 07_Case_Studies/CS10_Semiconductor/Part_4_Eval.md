# CS10 Part 4. Speed & Precision: 0.1%의 수율을 찾아서

> **"반도체 검사는 시간과의 싸움입니다. 아무리 정확한 AI라도 웨이퍼 한 장 검사하는 데 1시간이 걸린다면 현장에선 쓸 수 없습니다."**

반도체 도메인의 평가는 모델의 순수한 정확도(Accuracy)뿐만 아니라, 생산 라인의 속도를 맞출 수 있는 **처리량(Throughput)**과 미세 결함을 놓치지 않는 **공격적 검출력(Recall)** 사이의 최적점을 찾는 것이 핵심입니다.

---

## 1. 정밀도-재현율 곡선 (Precision-Recall Curve)

반도체 공정에서는 결함을 놓치는 것(Type II Error)이 치명적이므로, Recall을 최대한 높게(보통 99.5% 이상) 유지하면서 오검출(Precision)을 어디까지 허용할 수 있는지 분석합니다.

```python
from sklearn.metrics import precision_recall_curve

def analyze_inspection_tradeoff(y_true, y_scores):
    precision, recall, thresholds = precision_recall_curve(y_true, y_scores)
    # Recall이 0.99 이상이 되는 시점의 Precision 확인
    target_recall_idx = np.where(recall >= 0.99)[0][-1]
    print(f"Precision at 99% Recall: {precision[target_recall_idx]:.4f}")
    return precision, recall
```

---

## 2. 추론 속도 및 지연 시간 (Throughput & Latency)

수억 개의 픽셀을 전수 검사하기 위해 1초당 처리 가능한 이미지 장수(FPS)를 측정합니다.

```python
import time

def measure_throughput(model, sample_images):
    start_time = time.time()
    for img in sample_images:
        _ = model.predict(img)
    total_time = time.time() - start_time
    
    fps = len(sample_images) / total_time
    print(f"Inspection Throughput: {fps:.2f} images/sec")
    return fps
```

---

## 🛠️ 실무 팁: "현장의 기준은 다르다"

- **Over-detection Rate (오검출률)**: AI가 결함이라고 했지만 사람이 보니 정상인 경우입니다. 이게 너무 높으면(예: 10% 초과) 검사 요원들이 너무 바빠집니다. 실무에서는 **'시간당 확인 가능한 오검출 횟수'**의 상한선을 두고 모델을 튜닝합니다.
- **Micro-Defect Loss Weighted Recall**: 픽셀 크기가 큰 결함보다 **수 픽셀 단위의 미세한 결함**을 맞혔을 때 가산점을 주는 평가 지표를 만드세요. 큰 결함은 사실 AI 없이도 찾기 쉽습니다. AI의 실력은 미세 결함에서 갈립니다.
- **TensorRT Optimization**: 실무 배포 시에는 반드시 **TensorRT나 OpenVINO** 같은 가속 엔진을 거쳐야 합니다. 최적화 전후의 성능 하락(Accuracy Drop)이 0.1% 이내인지 검증하는 과정은 필수입니다.

---
- **[다음 단계: Part 5. Root Cause Analysis (RCA)](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Anomaly Detection for Wafer](./Part_3_Train.md)**
