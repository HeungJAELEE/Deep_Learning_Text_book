# 🏭 J02. 공정 기술 및 수율 개선 가이드

<p align="center">
  <img src="https://img.shields.io/badge/Job-Process_Tech_Engineer-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Tech-Virtual_Metrology_/_APC-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Scale-High--Volume_Streaming-green?style=for-the-badge" />
</p>

> **"보이지 않는 생산 병목을 찾아 효율의 극점을 설계합니다."**
>
> 공정 기술 직무는 수만 개의 설비 센서 로깅(Log) 데이터에서 미세한 상호작용의 이상 징후를 조기에 포착하고, 핵심 공정 변수(Key Parameter)를 실시간으로 제어하여 양산 수율(Yield)을 극대화하는 것을 목표로 합니다. 단순한 모니터링을 넘어 **'예측 기반 제어(APC)'**로 진화하는 현장의 핵심 엔진입니다.

---

## 1. 산업 배경 및 AI 전환의 필연성

현대의 대규모 양산 라인(반도체, 배터리, 디스플레이 등)은 **'나노 단위의 미세 공정'**과 **'수천 단계의 연쇄 공정'**으로 이루어집니다.

- **복잡성 폭증**: 수만 개의 설비 파라미터가 얽혀 있어 인간 엔지니어의 경험만으로는 불량의 근본 원인(Root Cause)을 찾기 어려움.
- **계측의 한계**: 제품 전수를 물리적으로 측정하는 것은 시간과 비용상 불가능하며, 샘플링 검사만으로는 돌발 불량을 막을 수 없음.
- **실시간성 요구**: 불량이 발생한 후 인지하면 이미 수천 장의 웨이퍼나 배터리가 폐기되는 막대한 손실 발생.

AI 전환은 **'가상 계측(VM)'**과 **'지능형 공정 제어(APC)'**를 통해 생산 무결성을 확보합니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)

| 구분 | 내용 | 관련 기술 |
|:---:|:---|:---|
| **역할** | 공정 윈도우 최적화 및 실시간 불량 방어 | Root Cause Analysis, APC |
| **모델** | 스트리밍 데이터 기반 실시간 추론 및 해석 | **XAI (SHAP/LIME)**, LSTM-AE, XGBoost |
| **DATA** | 설비 센서(Temp, Pressure, Gas), FDC Log | Time-series Sensors, Fault Logs |
| **출력** | 가상 계측값, 이상 점수, 최적 제어 값 | Predicted Thickness, Anomaly Score |

---

## 3. AI 도입 로드맵 (AI Roadmap)

```mermaid
graph TD
    A[설비 센서/FDC 데이터 실시간 수집] --> B{이상 감지 단계}
    B -- 정상 --> C[Virtual Metrology 실시간 계측 예측]
    B -- 이상 --> D[RCA: 불량 원인 인자 분석]
    C --> E[Advanced Process Control: 공정 파라미터 보정]
    D --> F[설비 점검 및 파라미터 고정]
    E --> G[수율 극대화 및 폐기물 최소화]
    F --> G
```

---

## 4. 실무 케이스 스터디 (Real-world Deep Dive)

공정 기술 분야에서 AI는 단순히 데이터를 보는 수준을 넘어, 제품을 직접 측정하지 않고도 품질을 예측하는 **가상 계측(VM)**과 설비를 스스로 제어하는 **APC**로 진화하고 있습니다.

> [!TIP]
> **더 깊이 알아보기: 초보자를 위한 생산기술 AI 딥다이브 사례**
> - 반도체 가상 전수 검사, 배터리 슬러리 코팅 자동 제어 등 상세 분석
> - 🔗 **[CS02. 생산기술: 지능형 공정의 설계자 바로가기](../07_Case_Studies/CS02_Production_Tech_DeepDive.md)**

### 요약된 핵심 사례들:
*   **[반도체]** 설비 로그 데이터를 활용한 지능형 가상 계측(VM)으로 불량 유출 35% 감소.
*   **[배터리]** 실시간 두께 예측 기반의 APC 제어를 통해 코팅 균일도 15% 향상.
*   **[디스플레이]** 전기적 신호 패턴 학습을 통한 Aging 공정 불량 예지 정확도 90% 확보.
*   **[철강/화학]** XAI(SHAP) 기반의 근본 원인 분석(RCA)으로 분석 시간 48시간 → 1시간 단축.

---

## 5. 성과 검증 지표 (KPI & Metrics)

| KPI | 영문 명칭 | 정의 및 산식 | 목표치 |
|:---|:---|:---|:---:|
| **수율 개선도** | Yield Delta | AI 도입 후 수율(%) - 도입 전 수율(%) | > 1.5%p |
| **이상 감지 정밀도** | FDC Precision | (실제 이상을 감지한 횟수 / 전체 감지 횟수) | > 92% |
| **오검출률** | False Alarm Rate | 정상 상황을 이상으로 판단하여 라인을 세운 비중 | < 0.5% |
| **분석 리드타임** | RCA Lead-time | 불량 발생 시 원인 규명 완료까지 걸리는 시간 | < 2hr |

---

## 6. 면접 대비 Q&A

**Q1. 공정 데이터에 노이즈와 결측치가 많은데, 이를 어떻게 처리하여 모델의 신뢰성을 높입니까?**

- **Keywords**: Outlier Removal, Sensor Imputation, Domain Filtering.
- **Answer**: 설비의 '유휴 상태(Idle)'와 '생산 상태(Processing)'를 도메인 지식 기반으로 먼저 분리합니다. 센서 드리프트(Drift) 현상을 보정하기 위해 칼만 필터나 이동 평균을 적용하고, 결측치는 직전 공정의 패턴을 참조하여 단순 채우기가 아닌 시계열 보간법(Interpolation)으로 해결합니다.

**Q2. 인공지능이 제시한 최적 제어 값을 엔지니어가 거부한다면 어떻게 하겠습니까?**

- **Keywords**: Decision Support, XAI, Safe-Boundary.
- **Answer**: AI가 왜 그런 제안을 했는지 **SHAP 지표**를 통해 근거를 시각화하여 제시하겠습니다. 또한 제어 값의 변동폭을 엔지니어가 설정한 '안전 범위(Safe Boundary)' 내로 제한하는 가드레일 로직을 통해 실무자의 신뢰를 먼저 확보한 후 점진적으로 제어권을 확대하겠습니다.

---

## 7. 추천 학습 경로 (Recommended Paths)

- **데이터 전처리 기초**: [공정 데이터 노이즈 제거 및 피처 엔지니어링](../../01_Data_Preprocessing/05_Industrial_Sensor_Refinement.md)
- **알고리즘 심화**: [H03. 산업별 상황별 모델 추천 및 선정 기준](../../02_Deep_Learning_Models/Guides/H03_Practical_Recommendation_Guide.md)
- **성능 평가**: [비즈니스 가치가 반영된 AI 모델 검수 가이드](../../06_Model_Acceptance_Inspection_Checksheet.md)

---

### 🌱 실무자 30초 요약
>
> 공정 기술 AI의 핵심은 **'범인 찾기(RCA)'**와 **'미리 보기(VM)'**입니다. 좋은 모델을 만드는 것보다 중요한 것은, 센서 데이터 속에 숨겨진 **공정의 물리학적 인과관계**를 데이터로 증명해내는 것입니다. 데이터가 비즈니스 가치(수율)로 연결되는 지점을 집요하게 파고드세요.

---

- [💼 가이드 메인으로 돌아가기](../README.md)
- [🗺️ 산업별 AI 전지적 시점 (Mindmap)](../Industry_Map.md)
