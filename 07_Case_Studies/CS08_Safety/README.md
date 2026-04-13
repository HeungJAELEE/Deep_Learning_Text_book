# CS08. 산업 안전(Safety): 현장을 지키는 제4의 눈

> **"쓰러진 작업자, 안전모 미착용, 위험 구역 침범... AI는 0.1초 만에 위험을 감지하여 비극을 막습니다."**

본 패키지는 제조 현장 및 건설 현장에서의 인명 사고를 예방하기 위한 **Pose Estimation(자세 추정)** 및 **Fall Detection(낙상 감지)** 기술을 다룹니다. CCTV 영상 속에서 위험 징후를 선제적으로 포착하는 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

인체 자세 분석 및 실시간 위험 감지를 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 고성능 자세 추정 (MediaPipe / YOLOv8-pose)
pip install mediapipe ultralytics

# 2. 영상 처리 및 가시화
pip install opencv-python numpy matplotlib

# 3. 행동 분석을 위한 시계열 처리
pip install torch torchvision

# 4. 실시간 경보 시스템 기초
pip install requests # 외부 API 연동용
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Skeleton Keypoints Data](./Part_1_Data.md)**: 
   - 인체 관절(17~33개) 데이터 구조 및 COCO Pose 포맷 이해.
2. **[Part 2. Human Pose Estimation Models](./Part_2_Model.md)**: 
   - 실시간 인체 랜드마크 추출 모델(MediaPipe, YOLO-pose) 비교 및 구현.
3. **[Part 3. Action Recognition Training](./Part_3_Train.md)**: 
   - 단순 자세를 넘어 '쓰러짐'이나 '위험 행동'을 분류하는 시계열 학습.
4. **[Part 4. Safety Coverage & Alarm Accuracy](./Part_4_Eval.md)**: 
   - 오경보(False Alarm)를 줄이기 위한 정밀도 평가 및 현장 적용 기준.
5. **[Part 5. Integration with Industrial IoT](./Part_5_Advanced.md)**: 
   - 위험 감지 시 현장 스피커/웨어러블 기기로 경보를 전송하는 시스템 통합.

---

## 🧪 Quick Test: Simple Pose Trace

MediaPipe를 이용해 영상에서 사람의 관절 좌표를 바로 뽑아보는 기초 테스트입니다.

```python
import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

def detect_person_pose(image):
    # RGB 변환 및 자세 추정 실행
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(image_rgb)
    
    if results.pose_landmarks:
        # 코(Nose)의 좌표 추출 예시
        nose = results.pose_landmarks.landmark[mp_pose.PoseLandmark.NOSE]
        print(f"Nose Position: x={nose.x}, y={nose.y}")
        return results.pose_landmarks
    return None
```

---

## 📚 References & Resources

- **MediaPipe Pose**: "MediaPipe: A Framework for Building Perception Pipelines" (Lugaresi et al., 2019) - [arXiv:1906.08172](https://arxiv.org/abs/1906.08172)
- **YOLOv8-pose**: *Ultralytics YOLOv8 Documentation* - [docs.ultralytics.com](https://docs.ultralytics.com/)
- **Fall Detection (Vision-based)**: "A Survey on Vision-based Fall Detection" (Mubashir et al., 2013)
- **Human Action Recognition**: "Deep Learning for Skeleton-Based Action Recognition: A Survey" (Zhang et al., 2019)
- **Theory & Architecture**:
  - [C06: YOLO (자세 추정 및 객체 탐지)](../../02_Deep_Learning_Models/Chapters/C06_YOLO_Deep_Dive.md)
  - [C02: CNN (특징 추출 및 백본 구조)](../../02_Deep_Learning_Models/Chapters/C02_CNN_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)

---
- **[이전 단계: 산업 안전 직무 가이드](../../Job_guide/J08_Industrial_Safety.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
