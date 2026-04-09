# C16. Physics-Informed Neural Networks (PINN) Deep Dive

> **트러블 슈팅 가이드**: [T16. PINN 트러블 슈팅 및 전처리](../Troubleshooting_Guides/T16_PINN_Troubleshooting_Guide.md)
: 물리 법칙을 아는 인공지능

PINN은 데이터뿐만 아니라 뉴턴 역학, 유체 역학 등 인류가 정립한 '물리 법칙(미분 방정식)'을 신경망이 직접 지키도록 학습하는 모델입니다. 데이터가 부족한 과학/공학 분야에서 물리적 개연성을 갖춘 예측을 가능케 합니다.

---

## 1. 개요 및 역사 (Overview & History)

인공지능에 '상식(물리 법칙)'을 가르치기 시작한 시점입니다.

- **2017~2019년: 마지아 라이시(Maziar Raissi)의 제안**: 브라운 대학교의 연구진이 신경망의 손실 함수(Loss Function)에 물리 방정식(PDE) 항을 추가하는 방식을 제안하며 PINN이라는 용어가 확립되었습니다.
- **배경**: 기존 AI는 "데이터에만 의존"하여 물리적으로 불가능한 결과(예: 물이 거꾸로 흐름)를 내기도 했습니다. PINN은 이를 방지하기 위해 탄생했습니다.
- **현재**: 기상 예측, 항공우주 설계, 반도체 열 해석 등 고도의 정밀도가 필요한 산업 현장의 필수 기술로 부상했습니다.

---

## 2. 내부 구조 (Internal Architecture)

PINN의 핵심은 신경망 자체보다 **'손실 함수(Loss Function)'**의 설계에 있습니다.

| 구성 요소 | 역할 | 상세 설명 |
|:---|:---|:---|
| **Deep Neural Net** | **근사 함수** | 물리 현상을 나타내는 함수(예: 온도의 변화)를 흉내 내는 역할. |
| **Data Loss** | **정확도 확보** | 관측된 실제 데이터 값과 인공지능 예측값 사이의 오차. |
| **Physics Loss** | **개연성 확보** | 예측값이 해당 지점의 물리 방정식(미분 등)을 만족하는지 검사하는 오차. |
| **Automatic Diff** | **물리 계산** | 딥러닝의 자동 미분 기능을 물리 방정식의 미분 계산에 그대로 활용. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

물리 법칙을 반영하는 방식에 따라 다양하게 발전하고 있습니다.

- **PINN (2019)**: 가장 표준적인 모델로, 신경망 학습 시 미분 방정식을 제약 조건으로 겁니다.
- **DeepONet / Fourier Neural Operator (FNO)**: 단순히 값을 예측하는 게 아니라, 물리 법칙 자체를 함수 단위(Operator)로 학습하여 훨씬 복잡한 현상을 빠르게 시뮬레이션합니다.
- **Neural ODE**: 수치 해석(Differential Equation) 자체를 신경망의 층(Layer)으로 설계한 모델입니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1.  **방정식 정의**: 해결하려는 물리 법칙(예: 나비에-스토크스 방정식)을 선정합니다.
2.  **좌표 입력**: 시간($t$)과 공간($x, y, z$) 좌표를 신경망에 입력합니다.
3.  **값 예측**: 신경망이 해당 지점의 물리량(예: 압력, 속도)을 예측합니다.
4.  **물리 검증 (Automatic Differentiation)**: 예측한 값을 미분하여, 미리 정의한 물리 방정식을 대입해 봅니다.
5.  **손실 합산**: "데이터와 얼마나 다른가" + "물리 법칙을 얼마나 어겼나"를 합쳐 총 오차를 구합니다.
6.  **학습**: 이 두 가지 오차를 모두 줄이는 방향으로 신경망을 훈련시킵니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1.  **스케일링 및 정규화**: 물리량의 단위(m, kg, s)가 천차만별이므로, 학습 안정성을 위해 정교한 스케일링이 필수입니다.
    - 👉 **관련 가이드**: [01_24. 이미지 정규화 및 Z-Score](../../01_Data_Preprocessing/01_24_%EC%9D%B4%EB%AF%B8%EC%A7%80_%EC%A0%95%EA%B7%9C%ED%99%94_%EB%B0%8F_Z-Score.md) (수치형 정규화 원리 참고)
2.  **SHAP 기반 센서 중요도 분석**: 어떤 물리 변수가 결과에 큰 영향을 미치는지 사전에 파악하여 물리 방정식을 간소화할 수 있습니다.
    - 👉 **관련 가이드**: [01_17. SHAP을 활용한 시각화](../../01_Data_Preprocessing/01_17_SHAP%EC%9D%B4%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B4%88%EA%B8%B0_%EC%8B%9C%EA%B0%81%ED%99%94.md)
3.  **트러블 슈팅 가이드**: PDE 손실 수렴 실패 및 경계 조건 충돌 오류 해결.
    - 👉 **관련 가이드**: [T16. PINN 트러블 슈팅 가이드](../Troubleshooting_Guides/T16_PINN_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 백본 활용

PINN은 자동 미분과 물리 방정식 병합이 핵심이므로 **수치 해석 라이브러리** 활용이 권장됩니다.

- **추천 프레임워크**:
    - **DeepXDE**: PINN 구현에 최적화된 고수준 라이브러리 (PyTorch/JAX/TF 백엔드 지원).
    - **NVIDIA Modulus**: GPU 가속 기반의 대규모 물리 시뮬레이션 전용 솔루션.
    - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **추천 백본**:
    - 기본적으로 **깊은 MLP (Multi-Layer Perceptron)**를 백본으로 사용하며, 최근에는 **FNO (Fourier Neural Operator)**가 주목받고 있습니다.
- **가이드 연결**:
    - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)**
    - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 발전소 열 분산 예측**: 센서 데이터가 부족한 보일러 내부의 온도 분포를 물리 법칙을 바탕으로 정밀하게 추정합니다.
- **[Case 2] 기상 및 해류 예측**: 유체 역학 법칙을 학습하여, 관측되지 않은 지역의 태풍 경로를 물리적으로 타당하게 예측합니다.
- **[Input/Output 형태]**:
    - **In**: `[x, y, z, t]` (공간 좌표 및 시간)
    - **Out**: `[u, v, w, p]` (각 지점의 속도 성분 및 압력)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)
```python
# PINN의 핵심: Physics Loss 계산
def physics_loss(model, x, t):
    # 1. 좌표를 넣고 물리량(u) 예측
    u = model(x, t)
    # 2. 자동 미분을 통해 u_t, u_x 등 미분항 계산
    u_t = grad(u, t)
    u_x = grad(u, x)
    u_xx = grad(u_x, x)
    # 3. 물리 방정식(예: 열방정식) 대입 오차 계산
    f = u_t - k * u_xx # f가 0에 가까워야 함
    return mse_loss(f, 0)
```

### 🎨 알고리즘 흐름도 (Flowchart)
```mermaid
graph TD
    Coords[Input: x, y, t] --> NN[Deep Neural Network]
    NN --> Pred[Predicted Values: u]
    Pred --> DataLoss[Data Loss: 관측치 비교]
    Pred --> AutoDiff[Automatic Diff: 미분 계산]
    AutoDiff --> Eq[Physics Equation]
    Eq --> PhysLoss[Physics Loss: 법칙 위배 검사]
    DataLoss --> Total[Total Loss]
    PhysLoss --> Total
    Total --> Opt[Optimizer]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]
"데이터만 보고 답을 찍는 게 아니라, **'중력은 아래로 작용한다' 같은 우주의 법칙(물리 방정식)**을 머릿속에 넣고 문제를 푸는 **이과 출신 AI**와 같습니다."

---
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
