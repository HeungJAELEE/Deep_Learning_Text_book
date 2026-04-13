# CS15. 게임 및 광고(Game & Ad): 몰입과 수익의 연금술

> **"0.1초의 짧은 순간, 사용자에게 가장 적합한 광고를 노출하거나 게임 속 NPC를 가장 인간답게 행동하게 만드는 것. 이것이 디지털 콘텐츠 산업의 심장입니다."**

본 패키지는 광고 기술(Ad-tech)의 핵심인 **클릭률(CTR) 예측** 및 **실시간 입찰(RTB)**, 그리고 게임 분야의 **행동 예측(Action Prediction)**과 **보상 최적화**를 위한 딥러닝 기술을 다룹니다.

---

## 🛠️ Technical Stack & Library Setup

고성능 예측 및 강화학습을 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 광고 클릭률(CTR) 및 추천 (DeepCTR)
pip install deepctr[torch]

# 2. 강화학습 (게임 에이전트 및 입찰 최적화)
pip install gymnasium stable-baselines3 pettingzoo

# 3. 고속 로그 처리 및 서빙
pip install fastapi uvloop pyarrow

# 4. 차원 축소 및 군집화 (사용자 세그먼트 분석)
pip install umap-learn hdbscan
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Ad Log & Feature Interaction](./Part_1_Data.md)**: 
   - 실시간 광고 로그 및 변수 간의 고차원 조합(Interaction) 처리.
2. **[Part 2. DeepFM & DCN for CTR](./Part_2_Model.md)**: 
   - 광고 기술의 글로벌 표준 모델 아키텍처 이해와 구현.
3. **[Part 3. LTV & Churn Prediction](./Part_3_Train.md)**: 
   - 사용자의 생애 가치(Lifetime Value)와 이탈 징후 예측하기.
4. **[Part 4. Multi-Armed Bandit (MAB)](./Part_4_Eval.md)**: 
   - '탐색과 활용'의 균형을 유지하며 수익을 극대화하는 온라인 평가.
5. **[Part 5. Reinforcement Learning in Game](./Part_5_Advanced.md)**: 
   - 환경과 상호작용하며 성장하는 게임 NPC 및 레벨 밸런싱 AI.

---

## 🧪 Quick Test: Simple UCB for Ad Selection

여러 광고 이미지 중 어떤 것이 가장 효율적인지 실시간으로 탐색하며 결정하는 기초 로직입니다.

```python
import numpy as np

def ucb_selection(counts, rewards, total_counts):
    """
    counts: 각 광고별 시도 횟수
    rewards: 각 광고별 누적 클릭 수
    """
    n_ads = len(counts)
    ucb_values = np.zeros(n_ads)
    
    for i in range(n_ads):
        if counts[i] > 0:
            average_reward = rewards[i] / counts[i]
            # 상위 신뢰 한계(Upper Confidence Bound) 계산
            delta = np.sqrt(2 * np.log(total_counts) / counts[i])
            ucb_values[i] = average_reward + delta
        else:
            ucb_values[i] = 1e5 # 선택된 적 없는 광고는 무조건 시도
            
    return np.argmax(ucb_values)
```

---
- **[이전 단계: 게임/광고 AI 직무 가이드](../../Job_guide/J15_Game_Ad_Tech_Reinforcement_Learning.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**

---

## 📚 References & Resources

- **DeepFM**: "DeepFM: A Factorization-Machine based Neural Network for CTR Prediction" (Guo et al., 2017) - [arXiv:1703.04247](https://arxiv.org/abs/1703.04247)
- **Deep & Cross Network (DCN)**: "Deep & Cross Network for Ad Click Predictions" (Wang et al., 2017) - [arXiv:1708.05123](https://arxiv.org/abs/1708.05123)
- **Multi-Armed Bandit (MAB)**: "A Survey of Online Experimentation with Multi-Armed Bandit Algorithms" (Zhou et al., 2015)
- **Theory & Architecture**:
  - [C14: Deep Reinforcement Learning (게임 에이전트 및 입찰 정책)](../../02_Deep_Learning_Models/Chapters/C14_Deep_Reinforcement_Learning_Deep_Dive.md)
  - [C15: Recommender System (광고 클릭률 예측)](../../02_Deep_Learning_Models/Chapters/C15_Recommender_System_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
