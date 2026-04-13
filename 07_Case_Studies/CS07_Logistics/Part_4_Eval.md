# CS07 Part 4. Robot Performance: 지능을 평가하는 잣대

> **"로봇이 100번 중 99번을 성공해도, 1번의 큰 충돌은 공장 전체를 멈출 수 있습니다. 성능 지표는 곧 '신뢰'의 수치입니다."**

물류 로봇의 평가는 단순한 정확도를 넘어, 물류 센터의 처리량(Throughput)과 얼마나 직결되는지를 나타내는 경제적/안전 지표를 포함해야 합니다.

---

## 1. 경로 효율성 (Path Efficiency Rate)

A*가 계산한 최적 경로 대비 실제 로봇이 강화학습으로 주행한 경로가 얼마나 짧은지 측정합니다.

```python
def calculate_path_efficiency(actual_path_length, optimal_path_length):
    """
    1.0(100%)에 가까울수록 로봇이 헤매지 않고 영리하게 이동한 것임
    """
    return optimal_path_length / actual_path_length
```

---

## 2. 충돌 및 작업 완료 메트릭

```python
def evaluate_logistics_robot(episodes):
    metrics = {
        'Success Rate': 0.0,    # 목표 지점 도달 확률
        'Collision Rate': 0.0,  # 에피소드 당 평균 충돌 횟수
        'Time to Goal': 0.0,    # 평균 도달 시간 (Step 수)
        'Idle Time': 0.0        # 복잡한 구간에서 멈춰서 고민한 시간
    }
    
    # 에피소드 통계 집계 로직
    # ...
    
    return metrics
```

---

## 🛠️ 실무 팁: "무엇이 좋은 로봇인가?"

- **Smoothness of Motion**: 경로가 짧더라도 지그재그로 급하게 움직이는 로봇은 바퀴 마모가 심하고 짐이 쏟아질 위험이 있습니다. **가속도의 급격한 변화(Jerk)**를 최소화하는 것을 평가 기준에 넣으세요.
- **Safety Margin Percentage**: 장애물에 얼마나 아슬아슬하게 붙어서 통과하는지 측정하세요. 실무에서는 **'최소 안전 이격 거리'**를 얼마나 잘 지키면서도 효율적으로 가는지(Safety-Efficiency Frontier)를 중요하게 봅니다.
- **Battery Efficiency**: 불필요한 가감속은 배터리 소모를 높여 로봇의 가동 시간을 줄입니다. 주행 거리 당 에너지 소모량도 물류 센터 운영 관점에서는 핵심 지표입니다.

---
- **[다음 단계: Part 5. Multi-Agent Coordination](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. Reinforcement Learning Control](./Part_3_Train.md)**
