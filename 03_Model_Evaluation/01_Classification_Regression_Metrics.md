# 📊 기초 성능 지표: 분류 및 회귀 (Classification & Regression)

> [!NOTE]
> 머신러닝의 가장 기본이 되는 지표들로, 정답 레이블($y$)과 모델의 예측값($\hat{y}$) 사이의 관계를 정량화합니다.

---

## 1. 분류 지표 (Classification Metrics)

### 🧩 오차 행렬 (Confusion Matrix)

모든 분류 지표의 기초가 되는 표입니다.

- **TP (True Positive)**: 긍정을 긍정으로 올바르게 예측
- **TN (True Negative)**: 부정을 부정으로 올바르게 예측
- **FP (False Positive)**: 부정을 긍정으로 잘못 예측 (Type I Error)
- **FN (False Negative)**: 긍정을 부정으로 잘못 예측 (Type II Error)

### 📈 핵심 공식

| 지표 명칭 | 공식 (Formula) | 주요 특징 | 관련 표준 |
|:---|:---:|:---|:---|
| **Accuracy (정확도)** | $\frac{TP + TN}{Total}$ | 전체 중 맞춘 비율 | ISO/IEC 25059 |
| **Precision (정밀도)** | $\frac{TP}{TP + FP}$ | Positive 예측 중 실제 비율 | ISO/IEC 25059 |
| **Recall (재현율)** | $\frac{TP}{TP + FN}$ | 실제 Positive 중 발견 비율 | ISO/IEC 25059 |
| **F1-Score** | $2 \cdot \frac{Prec \cdot Rec}{Prec + Rec}$ | 불균형 데이터 핵심 지표 | ISO/IEC 25059, NIST AI 100-1 |

### 🔍 고급 분류 지표

- **Cohen's Kappa**: "우연히 맞을 확률"을 배제한 일치도 측정. ($0.6$ 이상이면 우수)
- **ROC-AUC**: 모델의 클래스 변별력을 단일 수치로 표현. $1.0$에 가까울수록 완벽한 변별력을 가짐.

---

## 2. 회귀 지표 (Regression Metrics)

회귀 모델은 이산적인 클래스가 아닌 **연속적인 수치**를 예측하므로 '오차의 크기'를 측정합니다.

| 지표 | 수식 | 설명 | 관련 표준 |
|:---|:---:|:---|:---|
| **MAE** | $\frac{1}{n}\sum(y - \hat{y})$ | 이상치에 강건한 절대 오차 | ISO/IEC 25059 |
| **MSE** | $\frac{1}{n}\sum(y - \hat{y})^2$ | 오차 제곱 합 (페널티 강조) | ISO/IEC 25059 |
| **RMSE** | $\sqrt{MSE}$ | 실제 단위 기반 오차 측정 | ISO/IEC 25059, NIST AI 100-1 |
| **$R^2$ (결정계수)** | $1 - \frac{SS_{res}}{SS_{tot}}$ | 모델의 분산 설명력 ($0 \sim 1$) | ISO/IEC 25059 |

---

## 🧩 심화 학습: 불균형 데이터와 F1-Score의 심층 이해

### 1. 오차 행렬의 입체적 해석 (Confusion Matrix Deep Dive)
단순한 수치를 넘어, 모델이 어떤 클래스를 혼동하고 있는지 '흐름'을 파악해야 합니다.

```mermaid
graph TD
    A[모델 예측] --> B{실제 정답?}
    B -- Positive --> C[TP: 성공적 탐지]
    B -- Negative --> D[FP: 허위 경보 <br/>Type I Error]
    A[모델 예측] -- Negative --> E{실제 정답?}
    E -- Positive --> F[FN: 미탐지/누락 <br/>Type II Error]
    E -- Negative --> G[TN: 정상 제외]
```

### 2. 다중 클래스(Multi-class)에서의 F1 산출 방식
클래스가 3개 이상일 때, F1-Score를 평균 내는 방식에 따라 결과가 완전히 달라집니다.

| 방식 | 계산 원리 | 특징 | 용도 |
|:---:|:---|:---|:---|
| **Micro** | 전체 TP, FP, FN을 합산 후 계산 | 다수 클래스(Major)에 유리 | 데이터 크기가 중요할 때 |
| **Macro** | 각 클래스별 F1 계산 후 산술 평균 | **소수 클래스(Minor)**에 민감 | 불균형 데이터 필수 지표 |
| **Weighted** | 각 클래스 F1에 빈도수(Support) 가중 | 데이터 비중을 반영한 평균 | 일반적인 균형 성과 측정 |

### 3. 정확도의 함정 (Accuracy Paradox)
- **현상**: 희귀 질병 탐지 데이터에서 환자가 1%일 경우, 무조건 "정상"이라고만 답해도 **정확도는 99%**가 나옵니다.
- **해결**: 이런 'Accuracy Trap'을 피하기 위해 **Macro F1-Score**나 **PR-AUC**(Precision-Recall Curve)를 사용하여 소수 클래스의 재현율을 엄격히 검증해야 합니다.

---


## 💡 실전 가이드: 어떤 지표를 써야 할까?

- **상황 1: 암 진단 모델 (Positive를 놓치면 치명적)**
  - 👉 **Recall**을 최우선으로 최적화해야 합니다. (FN 최소화)
- **상황 2: 스팸 메일 분류 (일반 메일을 스팸으로 치면 곤란함)**
  - 👉 **Precision**이 더 중요합니다. (FP 최소화)
- **상황 3: 데이터 세트의 클래스 비중이 99:1일 때**
  - 👉 **Accuracy**는 무의미합니다. **F1-Score**나 **AUC-ROC**를 확인하세요.

---

## 🏗️ 실전 분석 벤치마크 (Practical Benchmark)

실무에서 성능을 판단할 때 사용되는 대략적인 가이드라인입니다.

| 지표 | SOTA (우수) | 상용화 가능 (Good) | 보강 필요 (Fail) | 대응 가이드 |
|:---:|:---:|:---:|:---:|:---|
| **Accuracy** | $98\% \uparrow$ | $90\% \sim 95\%$ | $80\% \downarrow$ | 데이터 증강 또는 복잡한 모델 검토 |
| **F1-Score** | $0.95 \uparrow$ | $0.85 \sim 0.90$ | $0.70 \downarrow$ | 정밀도/재현율 중 낮은 쪽 원인 분석 |
| **Kappa** | $0.8 \uparrow$ | $0.6 \sim 0.8$ | $0.4 \downarrow$ | 레이블링 일관성(Human error) 재검토 |
| **MAE/RMSE** | Scale의 $2\% \downarrow$ | Scale의 $5\% \downarrow$ | Scale의 $10\% \uparrow$ | 이상치(Outlier) 제거 및 정규화 확인 |

## 🛠️ 품질 저하 시 모델 개선 가이드 (Action Items)

| 문제 현상 | 원인 진단 | 개선 방향 (Solution) |
|:---:|:---|:---|
| **Low Accuracy** | 단순 모델 또는 학습 부족 | 하이퍼파라미터 튜닝, 모델 복잡도 상향, 오버피팅 여부 확인 |
| **Low F1/Recall** | 클래스 불균형 심화 | **SMOTE**(오버샘플링), 클래스 가중치($Loss \, Weight$) 조정 |
| **High RMSE** | 이상치(Outlier) 영향 | 데이터 정규화(Scaling), 이상치 제거 또는 Robust Loss(Huber) 사용 |
| **Low Kappa** | 레이블링 일관성 결여 | 데이터 전수 검수 및 레이블링 가이드라인 재수립 |

---

- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: NLP 및 LLM 평가](./02_NLP_and_LLM_Evaluation.md)**

---
*Reference: NotebookLM Source [1-8]*
