# CS14 Part 5. Logistics Optimization: 마지막 1km까지 우아하게

> **"예측이 정적(Static)인 데이터 분석이라면, 최적화는 동적(Dynamic)인 자원 배분입니다. 수만 개의 배송지를 최소한의 차량과 거리로 잇는 것이 물류의 예술입니다."**

재고 관리가 끝나면 이제 가장 비용이 많이 드는 **배송(Delivery)** 차례입니다. 특히 고객의 문 앞까지 가는 **라스트 마일(Last-mile)** 최적화는 구글의 OR-Tools 같은 최적화 라이브러리와 AI의 결합이 힘을 발휘하는 영역입니다.

---

## 1. 배차 최적화 (Vehicle Routing Problem, VRP)

여러 대의 차량이 여러 배송지를 방문할 때, 전체 이동 거리나 시간을 최소화하는 경로를 찾습니다.

```python
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

def solve_vrp_delivery(distance_matrix, num_vehicles, depot_index):
    # 1. 관리 객체 및 루팅 모델 생성
    manager = pywrapcp.RoutingIndexManager(len(distance_matrix), num_vehicles, depot_index)
    routing = pywrapcp.RoutingModel(manager)
    
    # 2. 이동 비용(거리) 정의
    def distance_callback(from_index, to_index):
        return distance_matrix[manager.IndexToNode(from_index)][manager.IndexToNode(to_index)]
    
    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)
    
    # 3. 제약 조건 추가 (예: 차량별 최대 이동 거리)
    # 4. 해찾기 (Solver)
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    assignment = routing.SolveWithParameters(search_parameters)
    
    return assignment
```

---

## 2. 수요 기반 동적 재배치 (Dynamic Repositioning)

특정 지역의 수요가 폭증할 것으로 예상되면, 물류 센터 간에 재고를 선제적으로 옮기는 최적화 로직입니다.

```python
# [Conceptual Logic]
# 1. 수요 예측 AI(Part 2)가 특정 거점(Node)의 재고 부족 예고
# 2. 네트워크 최적화 알고리즘이 '이동 비용 < 기회비용'인 경우를 계산
# 3. 최적의 재고 이동 수량과 경로 추천
```

---

## 🛠️ 실무 인사이트: "시스템과 현장의 연결"

- **Traffic Prediction API**: 최적화 시 단순 직선거리를 쓰면 실패합니다. 딥러닝으로 학습된 **시간대별 실시간 교통량 예측값**을 최적화 모델의 입력(Cost Matrix)으로 사용하세요.
- **Dynamic Slotting**: 물류 창고 내부에서도 자주 팔리는 물건을 출고장 근처에 배치하는 '슬로팅(Slotting) 최적화'만으로도 작업자의 동선을 30% 이상 줄일 수 있습니다.
- **Explainable Optimization**: "왜 이 경로로 가야 하나요?"라는 기사님의 질문에 "이 경로가 가장 빠르기 때문입니다" 외에도 "다음 배송지와의 연결성과 유턴 금지 구역을 고려했습니다"라는 가이드라인을 제공할 수 있어야 합니다.

---
- **[다음 케이스: CS15. 게임 및 광고 (CTR & Action Prediction)](../CS15_GameAd/README.md)**
- **[이전 단계: Part 4. Practical Evaluation](./Part_4_Eval.md)**
