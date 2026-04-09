# V8_04. 센서 및 LiDAR 데이터 캘리브레이션 및 좌표 변환

자율주행, 로보틱스, 디지털 트윈의 핵심인 LiDAR(Light Detection and Ranging) 데이터는 거대한 3차원 점군(Point Cloud) 형태입니다. 센서 자체 좌표계에서 세계 좌표계로의 변환과 딥러닝 입력을 위한 격자화(Voxelization) 과정을 다룹니다.

---

### 🔴 [문제 상황: Problem]

- **좌표계 불일치**: LiDAR 센서가 장착된 위치와 방향(Extrinsic)에 따라 데이터의 원점이 달라지므로, 이를 차량 중심이나 지도 중심 좌표계로 통일하지 않으면 학습이 불가능합니다.
- **데이터 비정형성**: 포인트 클라우드는 점의 개수가 매 순간 변하고 순서가 없는 비정형 데이터이므로, 일반적인 CNN에 직접 입력하기 어렵습니다.

---

### 🟢 [해결 코드: Solution Snippet]

- **환경**: Python 3.x / NumPy / Open3D
- **Input**: `(N, 3)` (x, y, z Point Cloud)
- **Output**: `(N, 3)` (Transformed) or `(H, W, D)` (Voxel Grid)

```python
import numpy as np

# 1. 좌표 변환 (Rotation & Translation)
def transform_point_cloud(points, rotation_matrix, translation_vector):
    """
    P_new = R * P + T
    """
    transformed_points = np.dot(points, rotation_matrix.T) + translation_vector
    return transformed_points

# 2. 보젤화 (Voxelization: 3D 격자화)
def point_cloud_to_voxels(points, voxel_size=0.1):
    """
    포인트를 3D 격자에 할당하여 정형 데이터로 변환
    """
    # 좌표를 보젤 크기로 나누어 인덱스 계산
    voxel_indices = np.floor(points / voxel_size).astype(np.int32)
    
    # 원점 이동 (음수 좌표 방지)
    voxel_indices -= voxel_indices.min(axis=0)
    
    # 보젤 그리드 생성 (이진 필터링 예시)
    grid_size = voxel_indices.max(axis=0) + 1
    voxel_grid = np.zeros(grid_size, dtype=np.uint8)
    voxel_grid[voxel_indices[:, 0], voxel_indices[:, 1], voxel_indices[:, 2]] = 1
    
    return voxel_grid

# --- 실무 적용 예시 ---
# 무작위 포인트 데이터 생성 (N=1000)
pc_data = np.random.rand(1000, 3) * 10 

# 90도 회전 행렬 (Z축 기준)
theta = np.radians(90)
R = np.array([
    [np.cos(theta), -np.sin(theta), 0],
    [np.sin(theta),  np.cos(theta), 0],
    [0,              0,             1]
])
T = np.array([5, 0, 0]) # X축으로 5 이동

# [단계 1] 센서 위치에 따른 좌표 교정(Calibration)
calibrated_pc = transform_point_cloud(pc_data, R, T)

# [단계 2] 3D CNN 대상을 위한 보젤 변환
voxels = point_cloud_to_voxels(calibrated_pc, voxel_size=0.5)

print(f"Transformed Range: {calibrated_pc.min()} ~ {calibrated_pc.max()}")
print(f"Voxel Grid Shape: {voxels.shape}")
```

---

### 💡 [핵심 설명: How it works]

- **Extrinsic Calibration**: 카메라와 LiDAR 등 서로 다른 센서의 관점을 하나로 맞추는 파라미터입니다. 회전(Rotation)과 평행이동(Translation) 행렬 연산을 통해 모든 데이터를 동일한 공간 리포지토리로 통합합니다.
- **Voxelization**: 3차원 공간을 작은 상자(Voxel) 단위로 나누고, 해당 구역에 정보가 있는지 여부를 체크합니다. 이는 포인트 클라우드의 밀도 차이를 줄여주고 3D CNN 모델이 특징을 학습할 수 있게 돕습니다.

---

### 🚀 [실무 적용 팁: Pro Tip]

- **지면 제거 (Ground Removal)**: 자율주행 시 바닥면 점들은 장애물 인식에 방해가 될 수 있습니다. 고도(Z축) 임계값이나 RANSAC 평면 추정 알고리즘을 통해 지면을 먼저 제거하면 연산 효율이 급증합니다.
- **반사 강도 (Intensity)**: x, y, z 외에도 LiDAR가 수집한 반사 강도 정보를 보젤 내의 평균값으로 담으면, 차선의 페인트와 아스팔트를 구분하는 핵심 피처가 됩니다.
- ⭐ **(+보강: NotebookLM)**: 보젤화는 메모리 소모가 크므로, 최근에는 **PointNet** 계열처럼 점을 직접 처리하거나, **Sparse Convolution**을 사용하여 빈 공간(0)에 대한 연산을 건너뛰는 방식이 선호됩니다.
