# Case 1.5 Part 4. 공정 평가: 정밀 해석(FEM)과의 정합성 및 속도 검증

PINN 모델의 성능은 전통적인 수치 해석 기법인 **유한요소해석(Finite Element Method, FEM)** 결과와 얼마나 유사한지, 그리고 얼마나 더 빠른지를 기준으로 평가합니다.

## 1. 정밀도 검증 (Accuracy)
- **Error Map**: 제품의 3D 형상 전체에서 PINN이 예측한 온도/변위값과 FEM 정해 사이의 차이를 히트맵으로 그립니다.
- **Max Error**: 열변형이 가장 크게 일어나는 모서리(Edge)나 얇은 벽(Thin wall) 부위에서의 오차를 집중 점검합니다. 
- **결과**: FEM 대비 평균 3% 이내의 오차를 달성하며 물리적 타당성을 검증했습니다.

## 2. 예측 속도 혁신 (Inference Speed)
PINN의 가장 큰 존재 이유입니다.
- **Traditional FEM**: 복잡한 부품 하나를 해석하는 데 약 **8시간 ~ 24시간** 소요 (메시 생성 및 대규모 행렬 계산).
- **PINN Inference**: 학습된 모델에 좌표만 넣으면 즉시 결과 출력. 부품당 **1초 미만**.
- **Impact**: 설계 변경 즉시 변형 결과를 확인할 수 있는 '실시간 피드백' 환경을 구축했습니다.

## 3. 물리적 일관성 평가 (Consistency)
단순 MSE 점수보다 중요한 것이 물리 법칙의 위배 여부입니다.
- **Conservation of Energy**: 전체 투입된 에너지와 유출된 에너지의 균형이 맞는지 확인합니다.
- **Uncertainty Map**: 모델이 스스로 "이 부분은 물리적으로 자신이 없다"고 판단하는 영역을 추출합니다. 주로 복잡도가 너무 높은 구멍(Hole)이나 급커브 구간에서 발생하며, 이를 통해 추가 학습 데이터를 어디에 더 집중해야 할지 결정합니다.

```python
# FEM 결과와 PINN 결과 비교 시각화 (개념)
import matplotlib.pyplot as plt

def plot_comparison(fem_results, pinn_results):
    fig, ax = plt.subplots(1, 2)
    ax[0].imshow(fem_results, cmap='jet')
    ax[0].set_title('Ground Truth (FEM)')
    ax[1].imshow(pinn_results, cmap='jet')
    ax[1].set_title('Prediction (PINN)')
    plt.show()
```

---

## 🛠️ 실무 팁: "Mesh-free Evaluation"
- **Grid Independence**: FEM은 메시(Mesh)를 어떻게 조밀하게 짜느냐에 따라 결과가 달라지는 '격자 의존성' 문제가 있습니다. 반면 PINN은 격자가 없는(Mesh-free) 좌표 기반 방식이므로, 해석 공간을 무한히 잘게 나누어 연속적인 변형 곡선을 얻을 수 있다는 강력한 차별점이 있습니다.

---
- **[다음 단계: Part 5. 실시간 프린팅 경로 최적화 및 변형 보정](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. 데이터 손실과 물리 손실의 하이브리드 최적화](./Part_3_Train.md)**
