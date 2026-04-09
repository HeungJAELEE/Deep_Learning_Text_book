# 🏭 제조 산업군별 딥러닝 품질 평가 사례 (Manufacturing Industry Case Studies)

> [!NOTE]
> 제조 현장에서는 단순한 모델 정확도보다 **경제적 손실 방지(Cost Reduction)**와 **안전성(Safety)**이 최우선 지표로 작용합니다.

---

## 1. 반도체 (Semiconductor): 웨이퍼 결함 자동 검사 (AOI)

반도체 공정은 극도의 정밀도를 요구하며, 수천 단계의 공정 중 발생하는 결함을 잡는 것이 수율의 핵심입니다.

- **핵심 지표 (KPI)**:
    - **FPR (False Positive Rate)**: **2% 이하** 필수. (과검이 많으면 숙련된 작업자의 수동 재검사 비용이 기하급수적으로 증가)
    - **TPR (True Positive Rate)**: 치명 결함에 대해 **99.9% 이상** 요구.
    - **Throughput**: 12인치 웨이퍼당 검사 시간 (보통 초 단위).
- **모델 검증 포인트**:
    - **데이터 불균형**: 양불 판정 데이터 중 불량 데이터가 매우 적으므로, 단순 Accuracy 대신 **F1-Score**와 **PR-Curve**를 통해 임계값(Threshold)을 조절합니다.
    - **Explainability (XAI)**: Grad-CAM 등을 통해 모델이 결함의 '어떤 특징'을 보고 판단했는지 엔지니어가 검증해야 합니다.

---

## 2. 디스플레이 (Display): Mura(얼룩) 및 화소 결함 검출

패널 대형화와 고해상도(8K) 추세에 따라 미세한 '얼룩'을 잡아내는 것이 중요합니다.

- **핵심 지표 (KPI)**:
    - **IoU (Intersection over Union)**: 결함 영역의 정확한 추출. 세그멘테이션 면적에 따라 불량 등급(A/B/C)이 결정됩니다.
    - **CAR (Classification Accuracy Rate)**: 결함의 종류(Line, Spot, Cloud Mura 등)를 정확히 분류하는 능력.
- **모델 검증 포인트**:
    - **저대비(Low-Contrast) 대응**: Mura는 배경과 명암 차이가 거의 없으므로, **Contrast Enhancement** 전처리가 포함된 전체 파이프라인의 성능을 평가해야 합니다.

---

## 3. 자동차 (Automotive): 자율주행(ADAS) 및 배터리 진단

자동차는 생명과 직결되므로 '실시간성'과 '고신뢰성'이 필수적입니다.

- **핵심 지표 (KPI)**:
    - **mAP (mean Average Precision)**: 근거리/원거리 객체 탐지 정확도.
    - **Latency (End-to-End)**: 인지부터 판단까지의 지연 시간. (ASIL-D 등급 수준의 실시간 응답성 요구)
    - **MAE/RMSE (Battery RUL)**: 배터리 잔존 수명(Remaining Useful Life) 예측 오차.
- **모델 검증 포인트**:
    - **OOD (Out-of-Distribution)**: 학습하지 않은 기상 상황(폭설, 안개)이나 객체를 맞닥뜨렸을 때 '모름'을 출력하는 모델의 불확실성(Uncertainty)을 평가합니다.

---

## 4. 플랜트/화학 (Plant & Chemical): 설비 이상 감지 및 PDM

수많은 센서 데이터로부터 사고를 예방하는 것이 목적입니다.

- **핵심 지표 (KPI)**:
    - **Reconstruction Error**: 오토인코더 모델의 정상 상태 재구성 오차. 이 오차가 임계치를 넘으면 '이상'으로 간주합니다.
    - **MTBF (Mean Time Between Failures)**: AI 도입 후 설비 평균 고장 간격 개선율.
- **모델 검증 포인트**:
    - **공정 전이(Process Transition)**: 화학 공정은 원료나 환경에 따라 정상 데이터의 분포가 변합니다. 모델이 이러한 환경 변화(Drift)에 얼마나 강건하게 대응하는지 평가합니다.

---

## 🛠️ 제조 환경 품질 저시 시 개선 가이드 (Action Items)

| 산업군 | 문제 현상 | 개선 방향 (Solution) |
|:---:|:---|:---|
| **반도체** | 과검률(FPR) 급증 | 고해상도 학습 데이터 확보, **Grad-CAM** 분석을 통한 결함 판정 로직 미세 조정 |
| **디스플레이** | IoU 성능 저하 | 데이터 증강($Augmentation$), 마스크 정교화 학습, **LPIPS** 손실 함수 도입 |
| **자동차** | 실시간성 저하 (High Latency) | 모델 양자화($Quantization$), 가지치기($Pruning$), 온디바이스 전용 가속기(NPU) 최적화 |
| **플랜트** | 신규 결함 미탐지 (Low Recall) | **OOD** 탐지 모듈 고도화, 비지도 학습($Unsupervised \, Learning$) 기반 이상 탐지 병행 |

---

- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[이전 장: AI 국제 표준 및 규제 가이드](./07_AI_International_Standards_and_Regulations.md)**

---
*Reference: Industry Standard Analysis (Semiconductor/Display/Auto/Plant)*
