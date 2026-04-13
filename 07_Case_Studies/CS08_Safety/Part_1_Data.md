# CS08 Part 1. Skeleton Data: 사람을 선과 점으로 이해하다

> **"로봇이나 AI에게 사람은 복잡한 형체가 아니라, 17개의 점(Keypoints)들이 유기적으로 연결된 뼈대(Skeleton) 데이터입니다."**

산업 안전 분야에서 AI가 사람의 행동을 이해하기 위해서는 이미지 내에서 인체의 주요 관절 위치를 숫자로 뽑아낼 수 있어야 합니다.

---

## 1. COCO Keypoints 데이터 구조

가장 널리 쓰이는 COCO(Common Objects in Context) 데이터셋의 인체 관절 포맷을 이해합니다.

```python
# COCO Keypoints Indexing (총 17개)
keypoints_map = {
    0: "nose",
    1: "left_eye", 2: "right_eye",
    3: "left_ear", 4: "right_ear",
    5: "left_shoulder", 6: "right_shoulder",
    7: "left_elbow", 8: "right_elbow",
    9: "left_wrist", 10: "right_wrist",
    11: "left_hip", 12: "right_hip",
    13: "left_knee", 14: "right_knee",
    15: "left_ankle", 16: "right_ankle"
}

# 데이터 형식 예시: [x, y, v]
# v=0: 존재하지 않음, v=1: 가려짐(Occluded), v=2: 보임(Visible)
sample_kp = [120, 240, 2] # 코(Nose)가 (120, 240) 좌표에 명확히 보임
```

---

## 2. 데이터 전처리: 정규화 및 거리 계산

작업자가 카메라와 멀리 있든 가까이 있든 일관된 분석을 하기 위해, 관절 좌표를 **사람의 신장(Height) 또는 어깨 너비**를 기준으로 정규화합니다.

```python
def normalize_keypoints(keypoints, bbox):
    """
    keypoints: (17, 3) 랜드마크 배열
    bbox: [xmin, ymin, w, h] 사람의 바운딩 박스
    """
    x_min, y_min, w, h = bbox
    
    # 0~1 사이 값으로 정규화
    normalized_kp = keypoints.copy()
    normalized_kp[:, 0] = (keypoints[:, 0] - x_min) / w
    normalized_kp[:, 1] = (keypoints[:, 1] - y_min) / h
    
    return normalized_kp
```

---

## 🛠️ 실무 팁: "복잡한 현장에서의 데이터 품질"

- **Occlusion Handling**: 공장 설비 뒤에 가려진 다리나 팔의 경우, AI는 이를 '추측'해야 합니다. 데이터 증강 시 일부러 **신체 일부분을 마스킹(Cutout)**하여 편향되지 않은 학습을 유도하세요.
- **Low Resolution**: 높이 설치된 CCTV는 사람의 얼굴이나 관절이 뭉개져 보일 수 있습니다. **SR(Super Resolution)** 기법을 전처리에 넣거나, 뭉개진 데이터(Low-Res)를 학습 세트에 섞는 'Robustness Training'이 필수입니다.
- **Privacy Masking**: 얼굴(Nose, Eye, Ear) 키워드는 개인 정보 보호를 위해 저장 시 비식별화 처리를 하는 것이 법적 리스크 방지에 유리합니다.

---
- **[다음 단계: Part 2. Human Pose Estimation Models](./Part_2_Model.md)**
- **[이전 단계: CS08 Index](./README.md)**
