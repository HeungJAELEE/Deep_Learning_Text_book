# CS08 Part 2. Pose Estimation: 디지털 뼈대를 세우다

> **"영상을 실시간으로 보면서 수십 명의 작업자 관절을 동시에 추적하려면, 무엇보다 '속도'와 '정확성'의 균형이 중요합니다."**

산업 안전 AI의 엔진은 **Human Pose Estimation(HPE)** 모델입니다. 실무적으로 가장 많이 쓰이는 두 가지 모델링 접근법을 비교하고 구현합니다.

---

## 1. YOLOv8-pose (Bottom-Up / Top-Down Hybrid)

객체 탐지(Person Detection)와 관절 추출을 한 번에 수행하여 매우 빠릅니다.

```python
from ultralytics import YOLO

def infer_pose_yolo(image_path):
    # 자세 추정 전용 모델 로드
    model = YOLO('yolov8n-pose.pt') 
    
    results = model(image_path)
    
    for r in results:
        # 각 작업자의 관절 좌표 (N_person, 17, 3)
        keypoints = r.keypoints.data.cpu().numpy()
        # 바운딩 박스
        boxes = r.boxes.xyxy.cpu().numpy()
        
    return keypoints, boxes
```

---

## 2. MediaPipe Pose (Landmark-based)

모바일이나 저사양 CPU 환경에서도 강력한 성능을 내는 구글의 라이브러리입니다.

```python
import mediapipe as mp

class IndustrialSafePose:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1, # 0, 1, 2 중 선택 (높을수록 정확하나 느림)
            min_detection_confidence=0.5
        )

    def process_frame(self, frame):
        results = self.pose.process(frame)
        if results.pose_landmarks:
            # 33개의 랜드마크 추출 (얼굴 포함 상세)
            return results.pose_landmarks
        return None
```

---

## 🛠️ 실무 팁: "공장의 특수한 자세 학습"

- **Unusual Pose**: 일반적인 보행 자세와 달리, 기계 밑으로 기어들어가거나 높은 곳에 매달린 자세는 기존 모델이 '사람이 아니다'라거나 '기괴한 관절'로 오인할 수 있습니다. 이를 위해 **산업 현장 특화 데이터로 Fine-tuning** 하는 과정이 신뢰성의 핵심입니다.
- **Occlusion-robust Models**: 한쪽 팔이 설비에 가려졌을 때 반대쪽 팔의 위치를 보고 가려진 부위를 추론하는 **HRNet(High-Resolution Net)** 아키텍처는 정확도가 매우 높지만 연산량이 많습니다. 실시간 감시에는 YOLO-pose를 추천합니다.

---
- **[다음 단계: Part 3. Action Recognition Training](./Part_3_Train.md)**
- **[이전 단계: Part 1. Skeleton Keypoints Data](./Part_1_Data.md)**
