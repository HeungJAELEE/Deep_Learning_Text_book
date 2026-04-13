# CS05. 자율주행 인지(Perception): 도로 위의 제3의 눈

> **"카메라, 레이더, 라이다의 데이터를 융합하여, AI가 비가 오는 밤거리에서도 장애물과 보행자를 정확히 식별합니다."**

본 패키지는 자율주행 시스템의 핵심인 '인지' 직무에서 다루는 시각 데이터 처리와 3D 객체 탐지 기술에 대한 **실행 가능한 코드 수준**의 실습 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

자율주행 인지 모델 구현을 위해 다음 라이브러리 설치가 권장됩니다.

```bash
# 1. 고도화된 객체 탐지 (YOLOv8, v11 등)
pip install ultralytics

# 2. 3D 포인트 클라우드 및 기하학적 처리
pip install open3d

# 3. 딥러닝 프레임워크 및 센서 융합용
pip install torch torchvision numpy opencv-python

# 4. BEV(Bird's Eye View) 변환 및 가시화
pip install matplotlib scipy
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Multi-Sensor Data Preprocessing](./Part_1_Data.md)**: 
   - 카메라 이미지와 LiDAR 포인트 클라우드 투영 및 정렬 전략.
2. **[Part 2. 3D Detection & Segmentation](./Part_2_Model.md)**: 
   - BEV 기반 3D 객체 탐지 모델 및 차선 분할(Segmentation) 아키텍처.
3. **[Part 3. Real-time Optimization & Augmentation](./Part_3_Train.md)**: 
   - 주행 환경 특화 데이터 증강(날씨, 조도) 및 실시간 추론 최적화.
4. **[Part 4. IoU & Distance Accuracy Metrics](./Part_4_Eval.md)**: 
   - 자율주행 안전을 위한 거리 오차 및 객체 점유율(IoU) 평가 지표.
5. **[Part 5. Sensor Fusion & Advanced Perception](./Part_5_Advanced.md)**: 
   - 레이더-카메라 융합(Late Fusion) 및 주행 경로 예측(Path Prediction).

---

## 🧪 Quick Test: Simulated Camera Input

모든 예제 코드는 다음 가상의 주행 영상 파이프라인을 기반으로 합니다.

```python
import cv2
import numpy as np

def get_driving_scene_sample():
    # 640x480 사이즈의 가상 주행 이미지 생성
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    
    # 가상의 지평선과 차선 그리기
    cv2.line(img, (200, 480), (300, 300), (255, 255, 255), 5) # 왼쪽 차선
    cv2.line(img, (440, 480), (340, 300), (255, 255, 255), 5) # 오른쪽 차선
    
    # 가상의 차량(Box) 배치
    cv2.rectangle(img, (300, 350), (340, 390), (0, 0, 255), -1) # 앞 차량
    
    return img
```

---

## 📚 References & Resources

- **Mask R-CNN**: "Mask R-CNN" (He et al., 2017) - [arXiv:1703.06870](https://arxiv.org/abs/1703.06870)
- **DeepLabV3+**: "Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation" (Chen et al., 2018) - [arXiv:1802.02611](https://arxiv.org/abs/1802.02611)
- **PointNet (3D Perception)**: "PointNet: Deep Learning on Point Sets for 3D Classification and Segmentation" (Qi et al., 2017) - [arXiv:1612.00593](https://arxiv.org/abs/1612.00593)
- **Theory & Architecture**:
  - [C06: YOLO (실시간 객체 탐지)](../../02_Deep_Learning_Models/Chapters/C06_YOLO_Deep_Dive.md)
  - [C02: CNN (이미지 특징 추출 기반)](../../02_Deep_Learning_Models/Chapters/C02_CNN_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)

---
- **[이전 단계: 자율주행 인지 직무 가이드](../../Job_guide/J05_Autonomous_Driving_Perception.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
