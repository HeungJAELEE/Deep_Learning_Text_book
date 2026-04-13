# Case 1.5 Part 1. 적층 데이터: 3D 형상과 출력 경로 데이터

3D 프린팅 데이터는 물체의 완성된 '모양'뿐만 아니라, 그 모양을 만들기 위해 레이저가 지나간 '시간과 경로'라는 4차원적 정보를 포함해야 합니다.

## 1. 입력 데이터의 다층 구조
- **3D Geometry**: 제품의 형상 정보 (Voxel, STL, 혹은 Point Cloud 형태).
- **Scanning Path (G-Code)**: 레이저나 노즐이 시간에 따라 움직이는 궤적 ($x, y, z, t$).
- **Process Parameters**:
    - **Laser Power (W)**: 투입되는 에너지의 양.
    - **Scan Speed (mm/s)**: 열이 머무는 시간.
    - **Layer Thickness**: 한 층의 두께.

## 2. 레이블 데이터: 변형 및 온도장 (Target)
PINN 모델에서는 물리 방정식이 라벨 역할을 대신하기도 하지만, 초기 학습과 검증을 위해 기존의 정밀 해석 데이터나 센서 데이터를 활용합니다.
- **Nodal Displacement**: 각 지점이 열에 의해 얼마나 밀려났는지를 나타내는 변위 벡터 ($u, v, w$).
- **Temperature Distribution**: 시간에 따른 내부 온도 변화 ($T(x,y,z,t)$).
- **Experimental Data**: 열화상 카메라(IR Camera)로 측정한 표면 온도 데이터.

## 3. 데이터 표현 기법: Voxel vs Graph
- **Voxel (복셀)**: 3D 공간을 작은 주사위(Voxel)들로 나누어 표현합니다. 데이터가 정형화되어 처리하기 쉽지만 공백이 많아 메모리 효율이 낮습니다.
- **Point Cloud**: 레이저가 닿는 유효 지점들만 점으로 찍어 관리합니다. 적층 제조의 복잡한 곡면을 표현하는 데 더 적합합니다.

```python
# 3차원 적층 데이터 샘플 구조 (Point Cloud 기반)
import pandas as pd

# t: 시간, x/y/z: 좌표, P: 레이저 파워, Target_T: 시뮬레이션 온도
data = {
    'time': [0.1, 0.2, 0.3, 0.4],
    'x': [10.0, 10.5, 11.0, 11.5],
    'y': [20.0, 20.0, 20.0, 20.0],
    'z': [1.0, 1.0, 1.0, 1.0],
    'power': [250, 250, 200, 200],
    'temp_label': [500, 520, 480, 460] 
}
df = pd.DataFrame(data)
```

---

## 🛠️ 실무 팁: "Scan Strategy Encoding"
- **Scan Pattern**: 레이저가 지그재그(Zig-zag)로 움직이는지, 나선형(Spiral)으로 움직이는지에 따라 열이 누적되는 양상이 완전히 달라집니다. 이러한 '패턴 정보'를 단순히 좌표가 아닌 고차원 특징(Feature)으로 임베딩하여 모델에 입력하는 것이 품질 예측의 정확도를 가르는 핵심 기술입니다.

---
- **[다음 단계: Part 2. 신경망에 물리 방정식(PDE)을 녹여내는 PINN 모델 설계](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
