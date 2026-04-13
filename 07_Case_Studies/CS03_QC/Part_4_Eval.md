# CS03 Part 4. Inspection Metrics & Post-processing: 검사의 완성

> **"지표(Metric)는 현장의 신뢰를 얻는 언어이며, 후처리(Post-processing)는 최후의 여과기입니다."**

이 파트에서는 품질 검사 모델의 성능을 객관적으로 평가하는 방법과, 중복 검출을 방지하는 **NMS(Non-Maximum Suppression)** 로직을 다룹니다.

---

## 1. 품질 검사 핵심 지표 (mAP & Over-kill Rate)

일반적인 Accuracy는 QC 현장에서 무의미합니다. 재현율(Recall)과 과검출(Over-kill)의 균형을 보는 것이 핵심입니다.

```python
from sklearn.metrics import precision_recall_curve, average_precision_score

def calculate_qc_metrics(y_true, y_scores):
    """
    y_true: [0, 1] 불량 여부
    y_scores: 모델의 불량 확률 (0~1)
    """
    # 1. PR Curve 및 AP 계산
    ap = average_precision_score(y_true, y_scores)
    precision, recall, thresholds = precision_recall_curve(y_true, y_scores)
    
    # 2. 실무에서는 미검출(Miss) 0%인 지점의 과검출(Over-kill) 확률을 확인
    target_recall = 1.0 # 미검출 0
    idx = np.where(recall >= target_recall)[0][-1]
    overkill_at_zero_miss = 1 - precision[idx]
    
    print(f"Average Precision (AP): {ap:.4f}")
    print(f"Over-kill Rate at Zero Miss: {overkill_at_zero_miss*100:.2f}%")
    
    return ap, overkill_at_zero_miss

# ap, ok_rate = calculate_qc_metrics(actual_labels, predicted_probs)
```

---

## 2. NMS (Non-Maximum Suppression) 구현

탐지 모델(YOLO 등)이 하나의 불량을 여러 개의 박스로 중복 검출했을 때, 가장 확률이 높은 박스 하나만 남기는 필수 후처리 로직입니다.

```python
import torch
from torchvision.ops import nms

def filter_boxes(boxes, scores, iou_threshold=0.45):
    """
    boxes: [N, 4] (x1, y1, x2, y2)
    scores: [N] (Confidence)
    """
    # 1. Confidence 기준 내림차순 정렬 후 IoU가 높은 중복 박스 제거
    keep_indices = nms(boxes, scores, iou_threshold)
    
    filtered_boxes = boxes[keep_indices]
    filtered_scores = scores[keep_indices]
    
    return filtered_boxes, filtered_scores

# final_boxes, final_scores = filter_boxes(pred_boxes, pred_conf)
```

---

## 🛠️ 실무 팁: ROI (Region of Interest) Masking

- **배경 노이즈 차단**: 제품 내부가 아닌 컨베이어 벨트나 설비 외곽에서 발생하는 오검출을 막기 위해, 실제 검사 구역(ROI)을 수동으로 지정하고 해당 구역 밖의 결과는 무시(Masking)하는 하드 코딩 가드레일을 반드시 추가하세요.
- **Size Filtering**: 너무 작은 이물은 불량으로 간주하지 않는다면, `Area` 임계치를 두어 필터링하세요.

---
- **[다음 단계: Part 5. Edge Deployment & Active Learning](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Balancing & Loss Engineering](./Part_3_Train.md)**
