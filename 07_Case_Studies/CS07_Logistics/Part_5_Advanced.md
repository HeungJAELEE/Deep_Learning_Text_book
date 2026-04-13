# CS07 Part 5. Swarm Intelligence: 협력하는 로봇 군단

> **"창고는 로봇 혼자만의 무대가 아닙니다. 좁은 통로에서 마주친 두 로봇이 누가 먼저 양보할지 AI가 스스로 결정합니다."**

물류의 완성은 한 대의 완벽한 로봇이 아니라, 수백 대의 로봇이 시스템적으로 맞물려 돌아가는 **군집 제어(Multi-Agent Coordination)**에 있습니다.

---

## 1. Multi-Agent Reinforcement Learning (MARL)

모든 로봇이 각자의 목표를 가지면서도 팀 전체의 보상(전체 처리량 최대화)을 위해 학습합니다. **MAPPO (Multi-Agent PPO)** 알고리즘이 대표적입니다.

```python
# Multi-agent 환경 구동 (Cooperative Logic)
def cooperative_step(actions):
    """
    actions: {agent_1: a1, agent_2: a2, ...}
    모든 로봇의 행동을 동시에 처리하고 충돌 여부를 판정
    """
    states, rewards, terminated = env.step(actions)
    
    # 협동 보상: 개인의 목적지 도달 보상 + 전체 시스템의 병목 현상 최소화 보상
    total_reward = sum(rewards.values()) - congestion_penalty
    return states, total_reward, terminated
```

---

## 2. 좁은 통로 제어 (Narrow Aisle Traffic Control)

두 대의 로봇이 동시에 지나갈 수 없는 좁은 길에서의 우선순위 제어 로직입니다.

```python
def check_deadlock(robot_a_path, robot_b_path):
    """
    미래의 경로(Path)를 겹쳐보아 데드락 발생 여부를 미리 확인
    """
    intersection = set(robot_a_path) & set(robot_b_path)
    if intersection:
        # 우선순위(Priority) 또는 작업급함에 따라 한 대를 정지시키고 대기 유도
        return "WAIT_AND_GO"
    return "PROCEED"
```

---

## 🛠️ 실무 인사이트: "중앙 통제 vs 분산 제어"

- **Centralized Dispatching**: 중앙 서버가 모든 로봇의 위치를 알고 명령을 내리는 방식입니다. 전체 최적화는 좋으나, 로봇 수가 수천 대로 늘어나면 통신 부하가 커집니다.
- **Decentralized (Distributed) Control**: 로봇이 근처에 있는 로봇들과만 직접 통신하며 스스로 판단하는 방식입니다. **현재 업계의 트렌드는 이 둘을 적절히 섞은 Hybrid 방식**입니다. (큰 경로는 중앙에서, 미세한 충돌 회피는 로봇이 스스로)
- **Predictive Maintenance for Swarms**: 특정 구역에 로봇이 몰리면 바닥 면이 빨리 마모되거나 통신이 끊길 수 있습니다. AI를 이용해 로봇의 동선을 골고루 분산시킴으로써 유지보수 비용까지 절감하는 것이 고도화된 전략입니다.

---
- **[다음 케이스: CS08. 산업 안전 (Pose Estimation)](../CS08_Safety/README.md)**
- **[이전 단계: Part 4. Robot Performance](./Part_4_Eval.md)**
