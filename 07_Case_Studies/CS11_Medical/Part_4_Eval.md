# CS11 Part 4. Clinical Evaluation: 생명을 위한 소수점 셋째 자리

> **"의료 AI의 정확도는 90%가 아니라 99.9%를 향해야 합니다. 오진의 무게를 알기에, 우리는 가장 엄격한 잣대로 모델을 검증합니다."**

의료 영상 분할 모델의 평가는 단순한 픽셀 정확도(Accuracy)를 쓰지 않습니다. 대신 실제 정답 영역과 얼마나 겹치는지(Overlapping)와 경계선이 얼마나 일치하는지를 측정합니다.

---

## 1. Dice Score (F1-Score) & IoU

두 영역의 교집합을 합집합 또는 평균 면적으로 나누어 0(불일치)에서 1(완벽 일치) 사이의 값으로 측정합니다.

```python
def calculate_dice_score(y_true, y_pred, smooth=1e-6):
    """
    y_true, y_pred: 0(배경) 또는 1(장기)로 구성된 이진 마스크
    """
    intersection = (y_true * y_pred).sum()
    dice = (2. * intersection + smooth) / (y_true.sum() + y_pred.sum() + smooth)
    return dice

def calculate_iou(y_true, y_pred, smooth=1e-6):
    intersection = (y_true * y_pred).sum()
    union = y_true.sum() + y_pred.sum() - intersection
    return (intersection + smooth) / (union + smooth)
```

---

## 2. HD95 (Hausdorff Distance 95th Percentile)

면적뿐만 아니라 **'가장 먼 경계선 사이의 거리(mm)'**를 측정합니다. 실무에서는 이상치(Outlier)를 제외한 상위 95%의 거리를 보며, 이 수치가 작을수록 실제 장기의 형태와 가깝게 따낸 것입니다.

```python
from scipy.spatial.distance import directed_hausdorff

def get_hd95(mask_true, mask_pred):
    # 실제 구현은 표면 픽셀들의 좌표를 추출하여 Hausdorff 거리 계산
    # HD95 수치가 1~2mm 이내면 의사의 숙련도와 맞먹는 수준으로 평가
    pass
```

---

## 🛠️ 실무 팁: "임상적 유효성 검증"

- **Inter-observer Variability**: 같은 영상을 보고도 의사마다 종양의 경계를 다르게 그릴 수 있습니다. AI의 성적표는 **'전문의 3명의 합의(Consensus)'**를 정답으로 하거나, **'의사보다 얼마나 일관적인가'**를 기준으로 평가해야 합니다.
- **Fail-safe Analysis**: AI가 놓친 0.1%의 케이스가 치명적인지 분석하세요. 작은 양성 종양을 놓친 것과 큰 악성 종양의 전이를 놓친 것은 차원이 다른 문제입니다.
- **ROC-AUC (Detection Task)**: 분할 전에 종양 유무를 먼저 판단하는 경우, **양성 예측도(Precision)보다는 민감도(Sensitivity/Recall)**를 우선시하여 위험군을 한 명도 놓치지 않는 방향으로 임계치를 설정합니다.

---
- **[다음 단계: Part 5. AI in Clinical Workflow & Ethics](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Training with Limited Labels](./Part_3_Train.md)**
