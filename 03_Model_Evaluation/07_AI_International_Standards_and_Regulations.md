# 🌐 AI 국제 표준 및 규제 가이드 (International Standards & Regulations)

> [!IMPORTANT]
> 인공지능 모델의 품질은 더 이상 개발자의 주관적 판단 영역이 아닙니다. **ISO, IEC, NIST**와 같은 국제 공인 기구에서 제정한 표준을 준수함으로써 모델의 신뢰성(Trustworthiness)과 글로벌 경쟁력을 확보할 수 있습니다.

---

## 1. 글로벌 핵심 품질 프레임워크

### 🏛️ ISO/IEC 42001 (Artificial Intelligence Management System)
세계 최초의 **AI 경영시스템** 표준으로, 조직이 AI를 개발하고 운영할 때 갖춰야 할 프로세스를 정의합니다.
- **핵심 목표**: AI 관련 리스크 관리, 윤리적 활용, 시스템 투명성 확보.
- **실전 적용**: 모델 검수 시 '데이터 출처 기록', '알고리즘 편향성 테스트', '리스크 수용 기준 수립' 등이 이 표준에 근거합니다.

### 🧪 ISO/IEC 24029 (Robustness of Neural Networks)
**신경망 모델의 강건성**을 기술적으로 평가하기 위한 표준입니다.
- **부문 1 (Part 1)**: 통계적 방법 및 형식 검증을 통한 모델의 비정상 입력 대응력 확인.
- **부문 2 (Part 2)**: 기만적(Adversarial) 공격에 대한 방어 성능 측정 공식 및 절차 제공.

---

## 2. 품질 모델 및 리스크 관리

### 📐 ISO/IEC 25010 (SQuaRE) ➜ AI 확장
전통적인 소프트웨어 품질 모델(기능성, 효율성, 이식성 등)을 AI 특성에 맞춰 확장한 개념입니다.
- **추가 속성**: 
    - **Interpretability (해석 가능성)**: 모델의 결과 도출 과정을 설명할 수 있는가?
    - **Stability (안정성)**: 미세한 데이터 변화에도 성능이 일정하게 유지되는가?
    - **Fairness (공정성)**: 특정 그룹에 편향된 결과를 내지 않는가?

### 🛡️ NIST AI RMF (Risk Management Framework)
미국 국립표준기술연구소에서 제정한 **AI 리스크 관리 프레임워크**로, 글로벌 기업들이 가장 활발하게 도입하고 있습니다.
1. **Govern (거버넌스)**: 리스크 관리 문화 조성.
2. **Map (컨텍스트 파악)**: AI가 사용될 환경과 잠재 위험 식별.
3. **Measure (측정)**: 성능 지표(FID, F1, PPL 등)를 통해 리스크를 정량화.
4. **Manage (관리)**: 식별된 리스크를 수용 가능한 수준으로 제어.

---

## 3. 글로벌 규제 동향: EU AI Act

세계 최초의 포괄적 AI 법안으로, 위험 수준에 따라 모델을 분류하고 차별화된 의무를 부과합니다.
- **High-Risk AI**: 의료, 교육, 채용 등 사회 안전에 직결된 AI. ➜ **엄격한 품질 관리(QMS) 및 기술 문서화 필수**.
- **Generative AI (Foundational Models)**: 저작권 준수, 학습 데이터 요약 공개, 투명성 확보 의무.

---

## 💡 표준 지표와 기술 지표 매핑표

국제 표준의 요구사항을 충족하기 위해 본 라이브러리의 어떤 지표를 활용해야 하는지 정리했습니다.

| 국제 표준 요구사항 (Requirement) | 관련 기술 지표 (Technical Metrics) | 해당 문서 |
|:---:|:---|:---:|
| **신뢰성 (Reliability)** | Accuracy, F1-Score, RMSE | 01번 문서 |
| **언어적 충실성 (Faithfulness)** | ROUGE, BERTScore, Faithfulness | 02번 문서 |
| **품질 다양성 (Diversity)** | FID, IS, FVD | 03번 문서 |
| **시스템 효율성 (Efficiency)** | Latency (TTFT), VRAM Usage | 05번 문서 |
| **보안 및 개인정보 (Privacy)** | 비식별화 검사, PII 스캔 | 06번 문서 |

---

## 🧩 심화 학습: NIST AI RMF를 통한 리스크 관리 실무

NIST(미 국립표준기술연구소)에서 제안한 리스크 관리 프레임워크는 단순히 기술적인 지표 측정을 넘어, 조직 전체의 AI 거버넌스를 구축하는 데 초점을 맞춥니다.

### 1. 4가지 핵심 기능 (Core Functions)

```mermaid
graph LR
    A[Govern] --> B[Map]
    B --> C[Measure]
    C --> D[Manage]
    D --> B
```

- **Govern (거버넌스)**: 리스크 관리 정책 수립 및 책임 소재 명확화.
- **Map (매핑)**: AI 시스템이 미칠 영향(사회적, 환경적)과 잠재적 위험 요소를 식별.
- **Measure (측정)**: 본 가이드(01~05번)에서 다룬 지표들을 활용하여 정량화된 가시성 확보.
- **Manage (관리)**: 측정된 위험을 기반으로 배포 여부를 결정하고 지속적으로 모니터링($Monitoring$).

### 2. ISO/IEC 25010 기반의 AI 품질 특성
전통적인 소프트웨어의 '유지보수성'이나 '이식성'보다 AI에서는 아래의 특성이 강조됩니다.
- **강건성 (Robustness)**: 예외 데이터나 노이즈가 섞인 입력에도 예측 결과가 급변하지 않는 능력.
- **공정성 (Fairness)**: $Accuracy$가 높더라도 특정 인종, 성별 등에 편향($Bias$)된 결과를 내지 않도록 그룹별 지표 분석 필수.

---

- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: 제조 산업군별 실전 사례](./08_Manufacturing_Industry_Case_Studies.md)**


---
*Reference: ISO/IEC 42001, 24029, NIST AI RMF 1.0, EU AI Act (2024)*
