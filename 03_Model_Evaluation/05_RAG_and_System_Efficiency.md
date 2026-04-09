# ⚡ RAG 및 시스템 효율성 평가 (RAG & System Efficiency)

> [!IMPORTANT]
> 모델의 성능이 아무리 좋아도 **운영 효율성(Efficiency)**과 **지식 기반 답변의 신뢰성(RAG Metrics)**이 담보되지 않으면 실전 투입이 불가능합니다.

---

## 1. RAG(검색 증강 생성) 품질 매트릭스

검색(Retrieval)과 생성(Generation) 두 단계를 각각 그리고 종합적으로 정밀 검증합니다.

### 🔍 3개 핵심 축 (Ragas Framework 기준)
| 지표 (Metric) | 차원 | 관련 표준 |
|:---:|:---:|:---|
| **Faithfulness** | Generation | ISO/IEC 25059, NIST AI 600-1 |
| **Answer Relevancy** | Generation | ISO/IEC 25059 |
| **Context Recall** | Retrieval | NIST AI 100-1 |
| **Context Precision** | Retrieval | NIST AI 100-1 |

---

## 2. 시스템 효율성 지표 (Efficiency Metrics)

하드웨어 제약 조건 하에서의 모델 운영 능력을 측정합니다.

### ⏱️ 속도 관련 지표
- **Latency (지연 시간)**: 한 개의 요청을 처리하는 데 걸리는 시간 ($ms$).
    - **TTFT (Time To First Token)**: 첫 번째 토큰이 나오기까지 걸리는 시간 (사용자 체감 성능).
    - **TPOT (Time Per Output Token)**: 각 토큰을 출력하는 속도.
- **Throughput (처리량)**: 단위 시간당 처리할 수 있는 요청 수 (Tokens/sec 또는 Requests/sec).

### 💾 자원 관련 지표
- **GPU VRAM Usage**: 
    - **Param Weight**: 모델 크기에 따른 기본 메모리 점유 ($FP16$ 기준 $Parameter \cdot 2$ bytes).
    - **KV Cache**: 대화가 길어짐에 따라 증가하는 토큰 저장 메모리.
- **Computational Cost**: $FLOPs$ (Floating Point Operations)를 통한 연산 효율 측정.

---

## 3. 실전 체크리스트 (System Deployment)

1. **Quantization 가동 시**: $INT8$ 또는 $FP4$ 양자화 후 **Perplexity**가 $5\%$ 이상 증가하지 않는지 확인하십시오.
2. **Framework Overhead**: $PyTorch$ vs $vLLM$ vs $TensorRT \text{-} LLM$ 간의 **Throughput** 차이를 벤치마킹 하십시오.
3. **KV Cache Optimization**: 긴 문맥 처리 시 **PagedAttention** 사용 여부에 따른 메모리 절감 효과를 측정하십시오.

---

## 🧩 심화 학습: RAG 신뢰성 및 시스템 추론 효율성

### 1. RAGAS의 논리적 삼각 측정 (Triangulation)
단순 검색 여부를 넘어 생성의 '근거'를 수학적으로 검증합니다.

- **Faithfulness (충실도)**: 
  $$Faithfulness = \frac{|추출된 \, 클레임 \cap 컨텍스트|}{|전체 \, 추출된 \, 클레임|}$$
  - 생성된 답변의 주장이 제공된 문서 내에 존재하는지 확인하여 환각(Hallucination)을 제어합니다.

### 2. 추론 속도의 핵심: TTFT vs TPOT
사용자가 느끼는 '답답함'은 전체 응답 시간이 아니라 **첫 토큰이 나오기까지의 시간(TTFT)**에서 결정됩니다.

- **성능 시각화**:
```mermaid
sequenceDiagram
    participant U as User
    participant S as Server
    U->>S: Prompt Input
    Note over S: Prefill Phase (Prompt Processing)
    S-->>U: First Token (TTFT)
    Note over S: Decode Phase (Token Generation)
    S-->>U: Remaining Tokens (TPOT x N)
```
> [!TIP]
> **실무 Insight**: TTFT는 GPU의 연산 속도와 Prefill 엔진 성능에 좌우되며, TPOT은 메모리 대역폭(Memory Bandwidth)에 병목이 발생합니다.

### 3. 양자화(Quantization)와 Perplexity (PPL)
모델 크기를 줄일 때(W8A8, W4A16 등) 성능 저하를 측정하는 가장 예민한 지표는 **PPL**입니다.
- **PPL**: 모델이 다음 토큰을 얼마나 잘 예측하는지 나타내는 지수. 낮을수록 좋습니다.
- **교수학적 팁**: "양자화 후 PPL이 급격히 튄다면, 이는 모델이 '자신감'을 잃었다는 신호입니다."

---

## 💡 종합 평가 예시: RAG 챗봇
- **평가 1**: Faithfulness 점수가 $0.8$ 이상인가? (신뢰성)
- **평가 2**: TTFT가 $500ms$ 이내인가? (사용성)
- **평가 3**: GPU VRAM이 $24GB$ 이내에서 $Batch \, Size=4$를 수용하는가? (비용)

---

## 🏗️ 실전 분석 벤치마크 (Practical Benchmark)

사용자 경험(UX)과 비용 효율성에 직접적으로 직결되는 지표들입니다.

| 지표 | SOTA | Good | Fail | 대응 가이드 | 관련 표준 |
|:---:|:---:|:---:|:---:|:---|:---|
| **TTFT** | $200ms \downarrow$ | $200 \sim 600ms$ | $1s \uparrow$ | $Streaming$ 적용 | ISO/IEC 42001 |
| **TPOT** | $20ms \downarrow$ | $30 \sim 50ms$ | $100ms \uparrow$ | $Quantization$ 적용 | ISO/IEC 42001 |
| **Throughput** | $200tk/s \uparrow$ | $50 \sim 150tk/s$ | $20tk/s \downarrow$ | 서빙 엔진 변경 | ISO/IEC 25059 |
| **VRAM Usage** | $10\% Idle$ | $95\% \downarrow$ | $OOM$ | $KV Cache$ 최적화 | ISO/IEC 25059 |

> [!IMPORTANT]
> **검수 시 참고**: LLM 서비스에서 사용자 이탈의 가장 큰 원인은 **TTFT(첫 토큰 지연)**입니다. 실서비스에서는 지수적인 성장을 대비해 가용량의 $70\%$ 수준을 상시 유지하는 것이 이상적입니다.

## 🛠️ 품질 저하 시 모델 개선 가이드 (Action Items)

| 문제 현상 | 원인 진단 | 개선 방향 (Solution) |
|:---:|:---|:---|
| **Low Context Recall** | 검색 엔진의 정보 누락 | **Hybrid Search**(Vector+BM25) 도입, 청킹($Chunking$) 크기 최적화 |
| **Low Faithfulness** | 컨텍스트 외부 내용 생성 | **Prompt Engineering**(Hallucination Penalties), 정답 인용 강제 |
| **High TTFT** | 초기 지연 시간 과다 | **Streaming** 출력 활성화, **KV-Cache** 가속 엔진 적용 |
| **Low Throughput** | 동시 처리 능력 한계 | 모델 양자화($INT8$, $FP8$), **Speculative Decoding** 도입 |

---
- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: 모델 인수 검수 체크시트](./06_Model_Acceptance_Inspection_Checksheet.md)**

---
*Reference: NotebookLM Source [72-82]*
