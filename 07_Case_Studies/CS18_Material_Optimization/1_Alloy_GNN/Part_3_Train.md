# Case 1.1 Part 3. 소재 학습: 가상 스크리닝 및 능동 학습(Active Learning)

신소재 데이터셋은 일반적으로 수백 건 미만으로 매우 작습니다. 이를 극복하기 위해 단순히 모델을 학습시키는 것을 넘어, 어떤 실험을 먼저 수행할지 결정하는 **능동 학습(Active Learning)** 루프가 핵심입니다.

## 1. 능동 학습 루프 (The Loop)
1. **Initial Training**: 기존의 소규모 실험 데이터(예: 100건)로 GNN 모델을 학습시킵니다.
2. **Virtual Screening**: 학습된 모델을 사용하여 수백만 개의 가상 합금 조합(Virtual Combinations)에 대한 강도를 초고속으로 예측합니다.
3. **Candidate Selection**: 단순히 예측값이 높은 것만 고르는 것이 아니라, 수식 $Acquisition(x) = f(x) + \beta \sigma(x)$ 와 같이 **예측치($f$)**와 **불확실성($\sigma$)**이 모두 높은 후보를 실험 대상으로 선정합니다.
4. **Lab Verification**: 공정 전문가와 연구원이 선정된 후보에 대해 실제 실험을 수행합니다.
5. **Feedback**: 새로운 실험 데이터를 다시 트레이닝 셋에 추가하여 모델을 갱신합니다.

## 2. 최적화 알고리즘 결합 (Optimization)
GNN 모델은 특정 배합의 점수를 매기는 '채점관' 역할을 합니다. 수많은 조합 중 최적을 찾아내는 '선수' 역할은 **유전 알고리즘(Genetic Algorithm)**이나 **베이지안 최적화**가 담당합니다.
- **Genetic Algorithm**: 우수한 강도를 보인 합금 배합비(유전자)를 교차(Crossover)시키고 변이(Mutation)를 주어 다음 세대의 가상 합금을 생성합니다. GNN은 이들이 우수한지 즉각 판정합니다.

---

## 🛠️ 실무 팁: "Data Augmentation for Crystals"
- **Symmetry Augmentation**: 결정 구조는 회전하거나 대칭시켜도 물리적 성질이 동일합니다. 학습 시 그래프 데이터를 회전(Rotation) 변환하거나 정규화하여 데이터 증강을 수행하면, 모델의 일반화 성능이 비약적으로 상승합니다.

---
- **[다음 단계: Part 4. 가상 스크리닝 및 실험실 검증 지표](./Part_4_Eval.md)**
- **[이전 단계: Part 2. 결정 구조 특징을 추출하는 GNN 모델링](./Part_2_Model.md)**
