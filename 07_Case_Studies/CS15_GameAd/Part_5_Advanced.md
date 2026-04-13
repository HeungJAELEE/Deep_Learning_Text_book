# CS15 Part 5. Game AI & RL: 게임 속에서 살아남는 딥러닝

> **"과거의 NPC가 정해진 스크립트대로 움직였다면, 이제는 플레이어의 전략을 학습하고 대응하는 '살아있는 지능'의 시대입니다. 강화학습은 게임의 재미를 한 단계 끌어올리는 마법입니다."**

게임 산업은 딥러닝, 특히 **강화학습(Reinforcement Learning, RL)**의 가장 거대한 실험장입니다. 단순히 적을 잘 물리치는 AI를 넘어, 게임의 난이도를 조절하고 품질을 검증(QA)하는 수준까지 진화하고 있습니다.

---

## 1. PPO(Proximal Policy Optimization)를 이용한 행동 학습

가장 안정적이고 널리 쓰이는 RL 알고리즘입니다. 에이전트가 환경(Game Screen/State)을 보고 보상(Reward)을 극대화하는 행동을 스스로 찾아갑니다.

```python
# [Conceptual Logic with Stable-Baselines3]
from stable_baselines3 import PPO
import gymnasium as gym

def train_game_agent(env_id="CartPole-v1"):
    # 1. 게임 환경 생성 (Unity ML-Agents와 연동 가능)
    env = gym.make(env_id)
    
    # 2. PPO 알고리즘 기반 에이전트 정의
    model = PPO("MlpPolicy", env, verbose=1, learning_rate=3e-4)
    
    # 3. 학습 시작: 수만 번의 시행착오(Trial and Error)를 거치며 전략 수립
    model.learn(total_timesteps=100000)
    
    return model
```

---

## 2. AI를 활용한 게임 QA 및 레벨 밸런싱

- **Automated QA Bot**: 인간 플레이어라면 며칠이 걸릴 탐험을 AI가 단 몇 시간 만에 수행하며 맵 밖으로 뚫고 나가는 버그나 막힌 구간을 찾아냅니다.
- **Dynamic Difficulty Adjustment (DDA)**: 플레이어가 너무 쉽게 이기면 난이도를 높이고, 너무 힘들어하면 슬쩍 낮춰주는 '몰입감 제어' AI입니다.

```python
# [Conceptual Logic]
# Reward = -1 * (Target_Win_Rate - Current_Agent_Win_Rate)^2
# 난이도 조절 변수(Monster HP, Speed 등)를 조정하여 목표 승률(예: 50%)을 맞추도록 학습
```

---

## 🛠️ 실무 인사이트: "게임 AI의 품격"

- **Human-like Behavior**: AI가 '너무' 잘하는 것은 오히려 재미를 반감시킵니다. 인위적으로 반응 속도에 지연(Delay)을 주거나, 인간처럼 실수하는 패턴을 모방하여 학습시키는 것이 중요합니다.
- **Action Abstraction**: 게임 속 컨트롤은 매우 세밀합니다. "좌로 1도 회전"보다는 "A 지점으로 이동"과 같은 하이레벨 행동(Macro)을 정의하여 계층적 강화학습(Hierarchical RL)을 수행하는 것이 학습 효율이 높습니다.
- **Fairness & Toxicity in Ad-tech**: 사행성 유도나 유해 광고 차단 역시 AI의 영역입니다. 광고 이미지를 비전 모델로 실시간 검수하여 **'안전한 미디어 환경'**을 보장하는 책임감을 가지세요.

---
- **[축하합니다! 07. Industry Deep Dive 마스터]**
- **[전체 로드맵으로 돌아가기](../../README.md)**
- **[이전 단계: Part 4. Multi-Armed Bandit](./Part_4_Eval.md)**
