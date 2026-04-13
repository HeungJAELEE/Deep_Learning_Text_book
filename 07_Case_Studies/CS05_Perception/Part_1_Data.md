# CS05 Part 1. Sensory Preprocessing: 데이터의 눈을 맞추다

> **"카메라는 색상을 잘 보고, 라이다는 거리를 정확히 잽니다. 이 둘을 하나로 통합하는 것이 인지의 첫걸음입니다."**

자율주행 인지 데이터는 여러 종류의 센서(Multi-modal)에서 들어옵니다. 각 센서마다 좌표계가 다르기 때문에, 이를 하나의 '주행 지도' 위로 정렬하는 작업이 가장 중요합니다.

---

## 1. 이미지와 포인트 클라우드 좌표 정렬 (Calibration)

LiDAR가 측정한 3D 점(Point)들을 카메라의 2D 픽셀 좌표로 투영합니다.

```python
import numpy as np

def project_lidar_to_camera(points_3d, intrinsic_matrix, extrinsic_matrix):
    """
    points_3d: (N, 3) LiDAR 좌표 점들
    intrinsic_matrix: 카메라 내부 파라미터
    extrinsic_matrix: LiDAR-카메라 상대 위치 정보
    """
    # 1. 3D 점들을 카메라 좌표계로 변환 (Homogeneous Coordinates)
    points_h = np.hstack((points_3d, np.ones((points_3d.shape[0], 1))))
    points_camera = points_h @ extrinsic_matrix.T
    
    # 2. 이미지 평면으로 투영
    points_img_h = points_camera[:, :3] @ intrinsic_matrix.T
    points_img = points_img_h[:, :2] / points_img_h[:, 2:]
    
    return points_img # (N, 2) 픽셀 좌표
```

---

## 2. 주행 데이터 증강 (Environmental Augmentation)

자율주행 모델은 맑은 날씨뿐만 아니라 눈, 비, 야간 상황에서도 견고해야 합니다.

```python
import cv2
import albumentations as A

def apply_weather_effect(image):
    """
    이미지에 인위적인 안개나 빗줄기를 추가하여 모델의 강건성 확보
    """
    transform = A.Compose([
        A.RandomFog(fog_coef_lower=0.3, fog_coef_upper=0.5, p=0.5),
        A.RandomRain(brightness_coefficient=0.7, p=0.5),
        A.RandomBrightnessContrast(p=0.5)
    ])
    
    augmented = transform(image=image)
    return augmented['image']
```

---

## 🛠️ 실무 팁: "시차가 발생하는 움직이는 물체"

1. **Temporal Correction**: 차량이 고속으로 달릴 때 카메라 셔터가 닫히는 순간과 라이다 빔이 물체를 맞고 돌아오는 순간에 차이가 발생(Lag)할 수 있습니다. 이를 보정하기 위해 **차량의 속도 데이터를 이용해 점들의 위치를 역으로 추정**하는 보정 단계가 필요합니다.
2. **Ground Filtering**: 라이다 데이터에서 바닥면(도로)은 객체 탐지에 방해가 될 수 있습니다. **RANSAC 알고리즘** 등을 사용하여 바닥면 점들을 먼저 제거하고, 공중에 뜬 객체들 위주로 인심을 집중하는 것이 모델 효율을 높입니다.

---
- **[다음 단계: Part 2. 3D Detection & Segmentation](./Part_2_Model.md)**
- **[이전 단계: CS05 Index](./README.md)**
