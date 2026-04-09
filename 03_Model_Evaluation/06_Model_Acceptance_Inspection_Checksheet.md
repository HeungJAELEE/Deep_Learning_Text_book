# 🩺 딥러닝 모델 인수 검수 체크시트 (Model Acceptance Inspection Check Sheet)

**프로젝트 명**: [여기에 입력] / **모델 버전**: [vX.X.X] / **검수 일자**: 202X-XX-XX

---

## 1. 개요 (Overview)
본 체크시트는 개발 완료된 딥러닝 모델을 상용 환경으로 배포하기 전, 품질 요구사항 충족 여부를 최종 검증하기 위한 것입니다. 각 항목별 판정 기준(Pass/Fail)에 따라 검수를 진행합니다.

---

## 2. 검수 항목 리스트 (Inspection Items)

### A. 성능 품질 검수 (Performance Quality)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| A-1 | 예측 정확도 | Accuracy $\ge 95\%$ (또는 도메인 기준치) | 테스트 셋 'B' 교차 검증 | |
| A-2 | 분류 균형 | F1-Score $\ge 0.90$ (최소 클래스 기준) | 오차 행렬 분석 | |
| A-3 | 생성 품질 | FID $\le 20$ (비전) / PESQ $\ge 3.5$ (음성) | 전용 벤치마크 툴 실행 | |
| A-4 | 텍스트 일치 | BLEU $\ge 0.3$ / ROUGE-L $\ge 0.4$ | 정답 셋 1:1 비교 | |

### B. 시스템 안정성 검수 (System Reliability)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| B-1 | 응답 속도 | TTFT $\le 500ms$ / 전체 Latency $\le 2s$ | 100회 평균 응답 측정 | |
| B-2 | 부하 테스트 | 10 Concurrent users 처리 가능 여부 | 스트레스 테스트 툴 사용 | |
| B-3 | 메모리 누수 | 24시간 가동 시 VRAM 증가율 $5\%$ 미만 | 장기 가동 모니터링 | |
| B-4 | 예외 처리 | OOD(이상치) 입력 시 에러 없이 응답 | Edge case 데이터 입력 | |

### C. 데이터 및 보안 검수 (Data & Security)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| C-1 | 데이터 무결성 | 학습-검증 데이터 간 Data Leakage 없음 | 데이터셋 인덱스 중복 체크 | |
| C-2 | 개인정보 보호 | 출력 결과에서 PII(주소, 전화번호 등) 비식별화 | 정규표현식 스캔 | |
| C-3 | 환각 방지 | Faithfulness Score $\ge 0.8$ (RAG 한정) | Ragas 자동 평가 | |

---

## 3. 산업군별 특화 검수 모듈 (Optional Industry Modules)
*해당되는 산업군 프로젝트인 경우에만 선택하여 수행합니다.*

### Module S. 반도체 (Semiconductor)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| S-1 | FPR (과검률) | $\le 2\%$ (재검 비용 최소화) | 테스트 셋 결과 통계 | |
| S-2 | TPR (미검률) | $\ge 99.9\%$ (치명 결함 기준) | 치명 결함 데이터 전수 검사 | |
| S-3 | XAI 설명력 | Grad-CAM 영역과 결함 위치 일치 | 히트맵-어노테이션 비교 | |

### Module D. 디스플레이 (Display)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| D-1 | IoU (영역 일치) | $\ge 0.8$ (Segmentation 한정) | 픽셀 단위 마스크 비교 | |
| D-2 | CAR (분류 정확도) | 결함 유형별 Accuracy $\ge 95\%$ | Confusion Matrix 분석 | |

### Module A. 자동차 (Automotive)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| A-1 | mAP (탐지 정확도) | 도메인 목표치 이상 (예: $\ge 0.75$) | IoU threshold 0.5 기준 | |
| A-2 | E2E 지연시간 | $\le 100ms$ (실시간 제어 시스템) | 하드웨어 타겟 프로파일링 | |
| A-3 | OOD 불확실성 | 미학습 데이터 입력 시 Confidence $\le 0.3$ | 신뢰도 점수 스캔 | |

### Module P. 플랜트/화학 (Plant & Chemical)
| ID | 검수 항목 | 합격 기준 (Acceptance Criteria) | 검증 방법 | 결과 (P/F) |
|:---:|:---|:---|:---|:---:|
| P-1 | 재구성 오차 | 정상 범위 임계값(Threshold) 이내 | Reconstruction Error 분석 | |
| P-2 | 공정 강건성 | 환경 변화(Drift) 발생 시 성능 하락 $\le 5\%$ | Time-series 교차 검증 | |

---

## 4. 종합 판정 (Final Decision)

- [ ] **합격 (Acceptance)**: 모든 필수 항목(A, B, C) 충족
- [ ] **조건부 합격 (Conditional)**: 일부 항목 미달이나 보완 계획 수립됨
- [ ] **불합격 (Rejection)**: 핵심 성능 미달 및 시스템 불안정 (NCR 발행 필요)

---

## 5. 특이사항 및 조치 계획 (Notes & Action Items)
> [검수 결과 불합격 또는 조건부 합격 시 작성]
1. [ID: B-3] 24시간 가동 시 메모리 미세 증가 확인 → 가비지 컬렉터 로직 보강 필요 (기한: XX/XX)
2. ...

---
**검수자**: (서명) ____________________ / **승인자**: (서명) ____________________

---

## 🧩 심화 학습 (Strategic Insight): 부적합 보고(NCR) 및 시정 조치

검수 과정에서 **Fail** 판정이 발생할 경우, 단순히 배포를 중단하는 것을 넘어 표준화된 **NCR(Non-Conformance Report)** 절차를 따라야 합니다.

1. **상황 파악 (Identification)**: 결함이 모델 자체의 문제인가(e.g., 과적합), 아니면 입력 데이터의 품질 문제인가(e.g., 센서 노이즈)를 구분합니다.
2. **원인 분석 (Root Cause Analysis)**: 01~05번 문서의 **'개선 가이드(Action Items)'**를 참조하여 성능 저하의 핵심 원인을 기술합니다.
3. **시정 및 예방 조치 (CAPA)**: 
    - **Correction**: 즉각적인 모델 재학습 또는 파라미터 미세 조정.
    - **Preventive Action**: 향후 동일 결함 방지를 위한 학습 데이터셋 보강 및 모델 아키텍처 개선.

> [!TIP]
> **검수 팁**: 제조 현장에서는 $99\%$의 정확도보다 **미검(FN)**을 잡는 것이 더 중요할 때가 많습니다. 특히 자동차나 반도체 모듈인 S, A 섹션의 지표를 최우선으로 검토하십시오.

---
- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: AI 국제 표준 및 규제](./07_AI_International_Standards_and_Regulations.md)**

