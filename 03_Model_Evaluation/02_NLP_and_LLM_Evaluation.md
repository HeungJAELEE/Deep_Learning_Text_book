# ✍️ 언어 및 대형 언어 모델 평가 (NLP & LLM Evaluation)

> [!IMPORTANT]
> 현대의 NLP 평가는 단순한 '단어 일치'를 넘어, 문맥적인 '의미 유사도'와 '지시 이행 능력'을 측정하는 방향으로 진화하고 있습니다.

---

## 1. 전통적 어휘 매칭 지표 (Lexical Metrics)

텍스트 간의 형태적 겹침(Overlap)을 측정하며, 속도가 매우 빠르고 결정적입니다.

- **BLEU (Bilingual Evaluation Understudy)**: 
    - 주로 기계 번역에 사용.
    - 예측된 N-gram이 정답에 얼마나 포함되는지(**정밀도/Precision**) 관점에서 평가.
    - **Brevity Penalty**: 모델이 너무 짧은 결과물을 내어 점수를 높이는 것을 방지.
- **ROUGE (Recall-Oriented Understudy for Gisting Evaluation)**:
    - 주로 요약 작업에 사용.
    - 정답의 핵심 단어가 모델 결과에 얼마나 포함되었는지(**재현율/Recall**) 관점에서 평가.

---

## 2. 의미론적 평가지표 (Semantic Metrics)

단어가 달라도 문맥적 의미가 같으면 높은 점수를 부여합니다.

- **BERTScore**: 사전 학습된 모델(BERT 등)의 임베딩 간 코사인 유사도를 계산. 유의어 처리에 탁월함.
- **Perplexity (PPL)**: 모델이 특정 문장을 얼마나 '놀랍지 않게(확률적으로 높게)' 예측하는지 측정. 낮을수록 모델이 언어 구조를 잘 이해하고 있음을 의미.

---

## 3. LLM 특화 평가 (LLM-as-a-Judge)

단순 수치화를 넘어 GPT-4와 같은 강력한 LLM이 직접 평가자가 되어 채점하는 방식입니다.

### ⚖️ 주요 프레임워크
| 방식 | 설명 | 관련 표준 |
|:---:|:---|:---|
| **Direct Assessment** | 루브릭($1 \sim 10$) 점수 부여 | ISO/IEC 25059, NIST AI 100-1 |
| **Pairwise Ranking** | 두 응답 중 선호도 선택 | ISO/IEC 42001 (공정성) |
| **Prometheus** | 평가 특화 오픈 LLM | NIST AI 600-1 (생성형 AI) |

### 🛠️ DeCE (Decomposed Criteria-Based Evaluation)
전문가 수준의 평가를 위해 평가 기준을 두 가지 차원으로 분해합니다.
1. **Precision (정밀도)**: 답변의 사실적 정확성과 컨텍스트 기반 타당성 (환각 제거).
2. **Recall (재현율)**: 정답(Gold Answer)에 포함된 필수 요구사항을 모두 충족했는지 여부.

---

## 💡 RAG 시스템 평가 (Retrieval Augmented Generation)

RAG 엔진의 신뢰성을 보장하기 위한 3각 검증법 (**RAGAS** 등):

1. **Faithfulness (충실성)**: 답변이 검색된 문서에만 근거하는가? (Hallucination 방지)
2. **Answer Relevancy (답변 관련성)**: 답변이 질문의 의도를 직접적으로 해결하는가?
3. **Context Precision/Recall**: 검색 엔진이 관련 있는 정보를 정확하고 빠짐없이 가져왔는가?

---

## 🧩 심화 학습: 언어 모델 평가의 수리적 원리와 최신 트렌드

### 1. Perplexity (PPL)의 수식적 이해: 모델은 얼마나 당황하는가?
PPL은 모델이 다음 단어를 예측할 때 느끼는 '당혹감'의 정도를 수치화한 것입니다.

- **수식적 정의**: $PPL(W) = P(w_1, w_2, \dots, w_n)^{-\frac{1}{n}} = 2^{H(W)}$
- **핵심 의미**: PPL은 **'선택지의 수(Branching Factor)'**와 같습니다.
    - 예: PPL이 10이라면, 모델은 다음 단어를 고를 때 10가지 선택지 사이에서 고민하는 수준이라는 뜻입니다.
- **Cross Entropy와의 관계**: 손실 함수인 Cross Entropy($H$)에 지수 함수($\exp$)를 취한 값입니다. 따라서 손실이 낮을수록 PPL도 낮아지며 모델의 확신이 강해집니다.

### 2. 환각(Hallucination) 검증 로직: NLI 함의 관계 탐색
단순 단어 일치(ROUGE)로는 거짓 정보를 잡아낼 수 없습니다. 최신 기법은 **자연어 추론(NLI)**을 통해 사실성을 검증합니다.

```mermaid
graph LR
    A[검색된 문서/지식] --> B{NLI 모델}
    C[LLM 답변] --> B
    B -- 함의/Entailment --> D[✅ 사실로 판단]
    B -- 모순/Contradiction --> E[❌ 환각으로 판단]
    B -- 중립/Neutral --> F[⚠️ 근거 부족]
```

### 3. 정렬(Alignment) 평가와 RLHF (Bradley-Terry 모델)
인간의 가치관에 맞게 답변하는지 평가하기 위해 **선호도 기반 모델**을 사용합니다.
- **원리**: 두 응답 $y_w$(승자)와 $y_l$(패자)이 있을 때, 인간이 $y_w$를 선택할 확률을 보상 함수($r$)로 모델링합니다.
- **수식**: $P(y_w \succ y_l) = \frac{\exp(r(x, y_w))}{\exp(r(x, y_w)) + \exp(r(x, y_l))}$
- **의의**: 정답이 정해져 있지 않은 창의적 작업에서 '어떤 응답이 더 인간에게 유용한가'를 수치화할 수 있게 합니다.

---

## 🏗️ 실전 분석 벤치마크 (Practical Benchmark)

언어 모델은 정답이 유동적이므로 수치 해석에 주의가 필요합니다.

| 지표 | SOTA | Good | Fail | 대응 가이드 | 관련 표준 |
|:---:|:---:|:---:|:---:|:---|:---|
| **BLEU** | $0.4 \uparrow$ | $0.2 \sim 0.3$ | $0.1 \downarrow$ | 토크나이저 점검 | ISO/IEC 25059 |
| **ROUGE-L** | $0.5 \uparrow$ | $0.3 \sim 0.4$ | $0.2 \downarrow$ | 프롬프트 강화 | ISO/IEC 25059 |
| **BERTScore** | $0.9 \uparrow$ | $0.8 \sim 0.9$ | $0.7 \downarrow$ | 백본 모델 교체 | ISO/IEC 25059 |
| **Faithfulness** | $0.95 \uparrow$ | $0.8 \uparrow$ | $0.6 \downarrow$ | **[심각]** 환각 차단 | NIST AI 600-1 |

## 🛠️ 품질 저하 시 모델 개선 가이드 (Action Items)

| 문제 현상 | 원인 진단 | 개선 방향 (Solution) |
|:---:|:---|:---|
| **Low BLEU/ROUGE** | 정답 문장과 형식 불일치 | **Prompt Engineering**(Few-shot) 제공, 데이터 전처리 정밀화 |
| **Low BERTScore** | 의미적 유사성 결여 | 더 큰 백본 모델 사용 또는 도메인 특화 데이터로 **Fine-tuning** |
| **Hallucination** | 잘못된 지식 생성 | **RAG**(검색 증강) 도입, Groundedness 강제를 위한 프롬프트 강화 |
| **Low Diversity** | 단조로운 답변 생성 | $Temperature$ 조절, $Top$-$p$ 샘플링 적용 |

---
- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: 시각 및 생성 모델 평가](./03_Vision_and_Generative_Models.md)**

---
*Reference: NotebookLM Source [9-13, 16-26]*
