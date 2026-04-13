# CS07 Part 2. Exploration Logic: 지도를 그리며 길을 찾다

> **"로봇은 자신의 위치를 모르고, 지도는 아직 그려지지 않았습니다. 이 달걀이 먼저냐 닭이 먼저냐 하는 난제를 AI는 'SLAM'으로 해결합니다."**

물류 로봇의 지능은 크게 두 가지입니다. 하나는 내가 지금 어디 있고 주변이 어떤지 아는 **SLAM(Simultaneous Localization and Mapping)**이고, 다른 하나는 목적지까지 최단 거리를 찾는 **Pathfinding(경로 탐색)**입니다.

---

## 1. Kalman Filter 기반 위치 추정 (Localization)

엔코더 데이터(바퀴 회전수)와 IMU(관성 측정 장치) 데이터를 결합하여 로봇의 현재 위치(x, y, theta)를 추정합니다.

```python
def kalman_filter_update(mu, sigma, measurement, motion):
    """
    mu: 이전 위치 추정값 (평균)
    sigma: 이전 위치 오차 범위 (분산)
    measurement: 센서 측정값 (LiDAR 등)
    motion: 로봇 이동 명령 (v, w)
    """
    # 1. Prediction Step: 이동 명령을 통해 다음 위치 예측
    new_mu = mu + motion
    new_sigma = sigma + process_noise
    
    # 2. Update Step: 실제 센서 측정과 비교하여 예측값 보정
    gain = new_sigma / (new_sigma + measurement_error)
    corrected_mu = new_mu + gain * (measurement - new_mu)
    corrected_sigma = (1 - gain) * new_sigma
    
    return corrected_mu, corrected_sigma
```

---

## 2. A* Pathfinding (최단 경로 탐색)

격자 지도 위에서 출발지부터 목적지까지 장애물을 피해 가는 가장 빠른 길을 찾습니다.

```python
import heapq

def a_star_search(grid, start, goal):
    """
    grid: 2D numpy array (0: free, 1: blocked)
    """
    queue = [(0, start)] # (cost, current_node)
    came_from = {start: None}
    cost_so_far = {start: 0}
    
    while queue:
        _, current = heapq.heappop(queue)
        
        if current == goal: break
        
        for next_node in get_neighbors(current, grid):
            new_cost = cost_so_far[current] + 1
            if next_node not in cost_so_far or new_cost < cost_so_far[next_node]:
                cost_so_far[next_node] = new_cost
                priority = new_cost + heuristic(goal, next_node)
                heapq.heappush(queue, (priority, next_node))
                came_from[next_node] = current
                
    return reconstruct_path(came_from, start, goal)
```

---

## 🛠️ 실무 팁: "기하학적 지도 vs 위상적 지도"

- **Grid Map**: 위 예제처럼 바둑판 형식으로 나누는 방식은 좁은 지역의 정밀 제어에 적합합니다.
- **Topological Map (Graph)**: 물류 센터가 매우 넓다면, 주요 거점(분기점)만 점(Node)으로 찍고 선(Edge)으로 연결한 **그래프 구조**가 경로 계산 속도를 수천 배 빠르게 만듭니다. 대형 물류 로봇 시스템은 보통 이 두 가지를 섞어서(Hybrid) 사용합니다.

---
- **[다음 단계: Part 3. Reinforcement Learning Control](./Part_3_Train.md)**
- **[이전 단계: Part 1. Map Data & Grid Representation](./Part_1_Data.md)**
