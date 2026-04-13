# CS07 Part 1. Map Data & Grid: 물류의 지도를 그리다

> **"로봇에게 창고는 단순한 공간이 아니라, 가야 할 곳(0)과 가지 못할 곳(1)으로 나뉜 수억 개의 작은 칸(Grid)들의 집합입니다."**

물류 로봇 AI가 위치를 찾고 길을 가기 위해서는 주변 환경을 디지털 데이터로 변환해야 합니다. 가장 널리 쓰이는 방식은 **점유 격자 지도(Occupancy Grid Map)**입니다.

---

## 1. 점유 격자 지도 (Occupancy Grid Map) 생성

LiDAR 센서의 스캔 데이터를 바탕으로 공간을 격자(Grid) 단위로 나누고, 장애물 여부를 확률로 표현합니다.

```python
import numpy as np

def create_occupancy_grid(map_size=(100, 100), resolution=0.1):
    """
    10m x 10m 공간을 0.1m 단위로 쪼갠 빈 지도(All Free) 생성
    0: 빈 공간, 1: 장애물(벽), -1: 알 수 없는 영역
    """
    grid = np.zeros(map_size, dtype=np.int8)
    
    # 예시: 가상의 벽 설치
    grid[0:5, :] = 1 # 상단 벽
    grid[95:100, :] = 1 # 하단 벽
    grid[:, 0:5] = 1 # 좌측 벽
    grid[:, 95:100] = 1 # 우측 벽
    
    return grid
```

---

## 2. 2D LiDAR Scan 데이터 전처리

로봇 주변 360도를 스캔한 거리 데이터를 x, y 좌표로 변환합니다.

```python
import math

def scan_to_coordinates(ranges, angle_min, angle_increment):
    """
    ranges: LiDAR가 측정한 거리 리스트
    angle_min: 시작 각도 (라디안)
    angle_increment: 측정 각도 간격
    """
    points = []
    for i, r in enumerate(ranges):
        if r > 0.1 and r < 30.0: # 유효 거리 내 데이터만
            angle = angle_min + i * angle_increment
            x = r * math.cos(angle)
            y = r * math.sin(angle)
            points.append((x, y))
    return np.array(points)
```

---

## 🛠️ 실무 팁: "시시각각 변하는 창고 데이터"

- **Dynamic Obstacles**: 창고에는 고정된 선반뿐만 아니라 돌아다니는 지게차나 사람이 있습니다. 이를 정적 지도와 구분하기 위해 **'Probability Decay'**를 적용하세요. 즉, 현재 센서가 비어 있다고 판단한 곳에 과거 데이터가 벽이라고 되어 있다면, 확률적으로 점차 비우는 방식입니다.
- **Map Resolution**: 데이터가 많다고 무조건 촘촘하게(예: 1cm 단위) 나누면 로봇의 연산량이 폭증합니다. **실무적으로는 5cm~10cm 정도의 해상도**가 제어와 연산 사이의 가장 적절한 타협점입니다.

---
- **[다음 단계: Part 2. SLAM & Pathfinding Algorithms](./Part_2_Model.md)**
- **[이전 단계: CS07 Index](./README.md)**
