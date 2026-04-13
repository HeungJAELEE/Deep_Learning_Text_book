# CS07 Part 3. Reinforcement Learning: 스스로 배우는 주행 감각

> **"A*나 RRT 같은 고전적인 방식은 갑자기 튀어나오는 사람에게 유연하게 대처하기 어렵습니다. AI 로봇은 수만 번의 가상 주행을 통해 '충돌 직전의 긴장감'을 배웁니다."**

강화학습(RL)은 로봇이 어떠한 행동(Action)을 했을 때 그 보상(Reward)을 통해 최적의 전략을 찾아가는 과정입니다. 물류 로봇에서는 특히 **PPO(Proximal Policy Optimization)** 알고리즘이 안정적인 학습 성능으로 인해 널리 쓰입니다.

---

## 1. 보상 함수(Reward Function) 설계

로봇이 빨리 도착하는 것과 안전하게 가는 것 사이의 균형을 맞추는 것이 핵심입니다.

```python
def calculate_reward(robot_pos, goal_pos, collision, step_count):
    reward = 0
    
    # 1. 목적지 도달 시 큰 보상
    dist = np.linalg.norm(robot_pos - goal_pos)
    if dist < 0.2:
        reward += 100
        return reward
    
    # 2. 목적지에 가까워질수록 보상 (Dense Reward)
    reward += (previous_dist - dist) * 10
    
    # 3. 충돌 시 큰 페널티
    if collision:
        reward -= 50
        
    # 4. 시간 소모에 따른 작은 페널티 (최단 경로 유도)
    reward -= 0.1
    
    return reward
```

---

## 2. Stable Baselines3를 이용한 학습 코드

```python
from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env

# 1. 정의한 로봇 환경 로드 (Custom Gym Environment)
# env = WarehouseEnv()
# check_env(env) # 환경의 규격이 맞는지 체크

# 2. PPO 모델 정의
# MLP(Multi-Layer Perceptron) 정책 사용
model = PPO("MlpPolicy", env, learning_rate=3e-4, verbose=1)

# 3. 학습 시작 (수십만 번의 에피소드 반복)
# model.learn(total_timesteps=200000)

# 4. 모델 저장
# model.save("ppo_warehouse_robot")
```

---

## 🛠️ 실무 팁: "시뮬레이션과 현실의 간극 (Sim-to-Real)"

- **Domain Randomization**: 가상 공간(시뮬레이션)의 바닥 마찰력, 센서 노이즈, 로봇의 바퀴 무게 등을 매 판마다 조금씩 다르게 섞어주세요. 그래야 현실 세계의 불확실성에 잘 적응하는 강건한 모델이 나옵니다.
- **Incremental Learning**: 처음부터 복잡한 미로에 던져두면 로봇은 길을 찾지 못하고 멤돌기만 합니다. **장애물이 없는 빈 공간에서 목적지로 가는 법부터 가르친 뒤**, 서서히 장애물 강도를 높이는 단계적 학습법을 권장합니다.

---
- **[다음 단계: Part 4. Collision Avoidance & Efficiency Metrics](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Exploration Logic](./Part_2_Model.md)**
