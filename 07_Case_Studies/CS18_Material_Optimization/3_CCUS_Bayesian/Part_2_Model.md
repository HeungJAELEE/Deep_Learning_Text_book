# Case 1.3 Part 2. 공정 모델: 가우스 과정(Gaussian Process) 회귀

촉매 반응 곡선을 근사(Approximation)하고, 데이터가 없는 영역의 불확실성을 측정하기 위해 **가우스 과정(Gaussian Process, GP)** 모델을 사용합니다. GP는 딥러닝과 달리 매우 적은 데이터에서도 신뢰할 수 있는 예측 범위를 제공합니다.

## 1. 가우스 과정(GP)의 핵심 원리
GP는 단순히 점(Point) 하나를 예측하는 것이 아니라, 예측값의 **평균(Mean)**과 **표준편차(Uncertainty)**를 동시에 출력합니다.
- **Mean ($\mu$)**: 현재까지의 데이터를 바탕으로 할 때, 이 공정 조건에서 기대되는 수율.
- **Uncertainty ($\sigma$)**: 해당 공정 조건 근처에서 실험해 본 적이 없어서 모델이 느끼는 불안함의 정도.
- **Logic**: 실험 데이터가 있는 곳 근처에서는 불확실성이 낮고($\sigma \approx 0$), 먼 곳일수록 불확실성이 높아집니다.

## 2. 커널(Kernel) 함수: 반응 표면의 부드러움 정의
GP 모델의 성격은 **커널(Kernel)** 함수가 결정합니다. 촉매 반응과 같은 물리 현상에서는 주로 아래 커널을 사용합니다.
- **Matern Kernel**: 어느 정도의 노이즈와 급격한 변화를 허용하는 커널로, 실제 화학 공정 반응 곡선을 묘사할 때 RBF(Gauss) 커널보다 현실적입니다.
- **RBF Kernel**: 아주 매끄러운 곡선을 가정할 때 사용합니다.

```python
# 가우스 과정 회귀 모델 정의 (Scikit-Learn 기반)
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern, WhiteKernel

# Matern 커널과 노이즈를 처리하기 위한 WhiteKernel 결합
kernel = 1.0 * Matern(length_scale=1.0, nu=1.5) + WhiteKernel(noise_level=1.0)
gp = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=10)

# 학습 (X: 온도/압력/농도, y: 수율)
# gp.fit(X_train, y_train)
```

## 3. 대리 모델(Surrogate Model)로서의 역할
GP 모델은 실제 반응기(Real World)를 디지털 상에서 흉내 내는 **'대리 모델(Surrogate Model)'** 역할을 합니다. 12시간 걸리는 실험 대신, AI 모델에게 "이 조건이면 수율이 얼마일까?"라고 0.001초 만에 물어볼 수 있게 됩니다.

---

## 🛠️ 실무 팁: "Hyperparameter Optimization"
- **Kernel Length-scale**: 커널의 길이 척도는 '어느 정도 거리까지 서로 영향을 미치는가'를 결정합니다. 이를 데이터에 맞춰 자동으로 최적화(Log-Marginal Likelihood 최적화)하도록 설정하는 것이 모델 신뢰성의 관건입니다.

---
- **[다음 단계: Part 3. 탐색과 활용의 균형을 맞추는 획득 함수(Acquisition Function)](./Part_3_Train.md)**
- **[이전 단계: Part 1. 고비용 저수량 실험 데이터의 한계와 특징](./Part_1_Data.md)**
