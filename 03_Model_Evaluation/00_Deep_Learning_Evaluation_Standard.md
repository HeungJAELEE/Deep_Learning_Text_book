# 🚀 딥러닝 품질 평가 체계 표준 가이드 (General Index)

> [!IMPORTANT]
> 본 문서는 딥러닝 모델의 성능과 품질을 다차원적으로 평가하기 위한 표준 가이드라인을 제공합니다. 82개의 전문 연구 소스를 기반으로 도메인별 최적의 평가지표를 매핑하였습니다.

---

## 🏗️ 전체 평가 체계 구조 (Evaluation Hierarchy)

딥러닝 모델의 성공 여부는 단순히 '정확도'만으로 판단할 수 없습니다. 작업의 성격(Task Type)과 하드웨어 제약 조건에 따라 다각도의 검증이 필요합니다.

| 분류 | 핵심 평가 영역 | 대표 지표 (Key Metrics) | 상세 가이드 |
|:---:|:---|:---|:---:|
| **기초** | 분류 및 회귀 | Accuracy, F1, Kappa, RMSE, $R^2$ | [바로가기](./01_Classification_Regression_Metrics.md) |
| **언어** | NLP & LLM | BLEU, ROUGE, LLM-as-a-Judge, DeCE | [바로가기](./02_NLP_and_LLM_Evaluation.md) |
| **시각** | 비전 및 생성 | FID, LPIPS, FVD, CLIPScore | [바로가기](./03_Vision_and_Generative_Models.md) |
| **음성** | 음향 및 오디오 | PESQ, FAD, Neural MOS (DNSMOS) | [바로가기](./04_Audio_and_Speech_Quality.md) |
| **시스템** | RAG 및 인프라 | Faithfulness, Latency, GPU VRAM | [바로가기](./05_RAG_and_System_Efficiency.md) |
| **품질보증** | 검수 체크시트 | FAT/SAT 양식, 실전 검수 항목 | [바로가기](./06_Model_Acceptance_Inspection_Checksheet.md) |
| **규제** | 국제 표준 | ISO/IEC, NIST RMF, EU AI Act | [바로가기](./07_AI_International_Standards_and_Regulations.md) |
| **사례** | 제조 산업군 | 반도체, 디스플레이, 자동차, 플랜트 | [바로가기](./08_Manufacturing_Industry_Case_Studies.md) |

---

## 🎯 올바른 평가지표 선택 원칙 (Selection Principles)

1. **데이터 분포 고려**: 클래스 불균형이 심할 경우 Accuracy 대신 **F1-Score**나 **Cohen's Kappa**를 우선해야 합니다.
2. **참조 데이터 유무**: 
    - **Intrusive (침습적)**: 정답(Ground Truth)과 1:1 비교 (SSIM, PSNR, BLEU).
    - **Non-Intrusive (비침습적)**: 정답 없이 분포나 신경망 예측 기반 평가 (FID, DNSMOS).
3. **인간 중심의 평가**: 정량적 수치가 높더라도 실제 사용자가 느끼는 품질과 다를 수 있으므로, **LPIPS**나 **BERTScore** 같이 인간의 인지를 모사한 지표를 병행합니다.
4. **시스템 제약 사항**: 고성능 모델이라도 **Latency**와 **Throughput**이 보장되지 않으면 실서비스 배포가 불가능합니다.

---

## 🛠️ 활용 방법
- 각 도메인별 상세 문서를 클릭하여 지표의 정의, 계산식, 그리고 실전 활용 사례를 확인하십시오.
- 실제 모델 인수 단계에서는 **[06_Model_Acceptance_Inspection_Checksheet]**를 활용하여 공식 검수를 진행하십시오.
- 글로벌 진출 또는 기업 라이브러리 표준 수립 시 **[07_AI_International_Standards_and_Regulations]**를 참조하십시오.

---
*Created by Antigravity v2.0*
