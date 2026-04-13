# CS05 Part 4. Safety Metrics: 숫자로 증명하는 안전

> **"신뢰할 수 없는 인지는 흉기와 같습니다. 99%의 정확도보다 중요한 것은 '절대 놓쳐서는 안 될 상황'에서의 오차 범위를 아는 것입니다."**

자율주행 인지 모델의 평가는 단순한 정답률(Accuracy)을 넘어, 공간적인 거리 오차와 객체의 탐지 누락 여부를 정밀하게 측정해야 합니다.

---

## 1. 3D IoU (Intersection over Union)

예측된 3D 박스와 실제 객체의 3D 박스가 얼마나 겹치는지 측정합니다.

```python
def calculate_3d_iou(box1, box2):
    """
    3D Bounding Box (x, y, z, w, h, d) 간의 겹침 비율 계산
    """
    # 1. 2D 평면(Base)에서의 IoU 계산
    # 2. 높이(Height) 겹침 구간 계산
    # 3. Intersection volume / Union volume 반환
    pass # 실제 구현은 복잡한 기하학적 연산을 포함함
```

---

## 2. 거리별 mAP (Mean Average Precision) 분석

멀리 있는 물체는 작게 보이기 때문에 탐지가 어렵습니다. 거리(10m, 50m, 100m)에 따른 성능 변화를 분석합니다.

```python
def evaluate_by_distance(predictions, ground_truth):
    """
    거리 구간별 정밀도 분석
    """
    metrics = {
        'near (0-20m)': 0.98,   # 가깝지만 중요함 (충돌 직결)
        'mid (20-50m)': 0.92,    # 차선 변경 및 가감속 판단
        'far (50m+)': 0.75       # 조기 경보 및 장거리 전략
    }
    return metrics
```

---

## 🛠️ 실무 팁: "거짓 양성(False Positive)의 공포"

- **Ghost Objects**: 비나 창문의 반사 등으로 인해 도로 위에 아무것도 없는데 물체가 있다고 판단하는 '유령 객체'가 발생하면 급정거 사고로 이어질 수 있습니다. 이를 방지하기 위해 **Temporal Consistency(프레임 간 연속성)** 체크 기능을 넣으세요. 즉, 단 한 프레임에서만 반짝 하고 나타난 물체는 무시하는 필터를 적용합니다.
- **Safety Critical Miss**: 주행 차선을 가로지르는 보행자를 놓치는 `False Negative`는 치명적입니다. 평가 시 전체 mAP 수치뿐만 아니라, **"보행자 클래스에 대한 Recall"** 수치를 별도의 합격 기준으로 설정해야 합니다.

---
- **[다음 단계: Part 5. Sensor Fusion & Advanced Perception](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Training & Real-time](./Part_3_Train.md)**
