# Case 1.3 Part 3. 공정 학습: 탐사(Exploration)와 활용(Exploitation)의 균형

가우스 과정(GP) 모델이 학습되었다면, 이제 다음 실험 조건을 지능적으로 선택할 차례입니다. 베이지안 최적화의 핵심 두뇌인 **획득 함수(Acquisition Function)**를 다룹니다.

## 1. 실험의 딜레마
연구원은 두 가지 유혹에 빠집니다.
1. **활용 (Exploitation)**: "이미 수율이 잘 나왔던 온도 근처에서 조금만 더 바꿔보자. 더 잘 나올 거야." (보수적 접근)
2. **탐사 (Exploration)**: "아직 한 번도 안 해본 고압 영역을 찔러보자. 대박이 날지도 몰라." (모험적 접근)
- 전자에만 치중하면 **국소 최적점(Local Optima)**에 갇히고, 후자에만 치중하면 **자원 낭비**가 심해집니다.

## 2. 획득 함수 (Acquisition Function)
AI는 수식에 따라 이 딜레마를 해결합니다.
- **EI (Expected Improvement)**: 현재까지의 최고 수율보다 얼마나 더 나아질 수 있는지에 대한 '기댓값'을 계산합니다. 산업 현장에서 가장 표준적으로 쓰입니다.
- **UCB (Upper Confidence Bound)**: $\mu(x) + \kappa \sigma(x)$. 평균 점수에 불확실성을 더한 값입니다. $\kappa$ 값을 조절하여 모델의 성격을 '공격적' 혹은 '안정적'으로 바꿀 수 있습니다.

```python
# 획득 함수를 활용한 다음 실험 지점 선정 (Scikit-Optimize 예시)
from skopt import Optimizer

# 탐색 공간 정의 (온도: 100~500, 압력: 1~50)
opt = Optimizer([ (100.0, 500.0), (1.0, 50.0) ], base_estimator="gp", acq_func="EI")

# 다음 실험 후보군 5개 추출
next_x = opt.ask(n_points=5)
print(f"추천 실험 조건: {next_x}")

# 실제 실험 결과 반영 (예: 실제 실험 후 얻은 수율이 35.5%라면)
# opt.tell(next_x[0], 35.5)
```

## 3. 학습 과정 (Sequential Optimization)
1. **Model Fit**: 현재 데이터를 GP에 넣고 반응 표면을 그립니다.
2. **Maximize Acquisition**: 획득 함수값이 가장 높은 좌표 $x^{*}$를 찾습니다.
3. **Experiment**: 해당 좌표에서 실제 촉매 실험을 수행합니다.
4. **Update**: 결과를 데이터셋에 추가하고 1단계로 돌아가 반복(Iteration)합니다.

---

## 🛠️ 실무 팁: "Batch Bayesian Optimization"
- **병렬 실험**: 현실에서는 실험 장비가 여러 대 있어 한꺼번에 3~5개의 실험을 걸어 놓는 경우가 많습니다. 이때는 단순히 1등 후보만 고르지 않고, 서로 거리가 멀리 떨어진 상위 후보군들을 한꺼번에 추출하는 **Local Penalization** 기법 등을 활용하면 공정 개발 시간을 절반 이하로 줄일 수 있습니다.

---
- **[다음 단계: Part 4. 최적점에 도달하는 속도 및 후회(Regret) 지표 평가](./Part_4_Eval.md)**
- **[이전 단계: Part 2. 공정 반응 곡선을 예측하는 가우스 과정(GP) 모델링](./Part_2_Model.md)**
