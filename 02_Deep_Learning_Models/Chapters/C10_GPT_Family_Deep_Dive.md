# C10. GPT Family Deep Dive: 생성형 AI의 거인

GPT(Generative Pre-trained Transformer)는 다음에 올 단어를 예측하도록 학습된 '생성형' 모델입니다. 방대한 데이터를 통해 인간의 지식을 학습하고, 채팅, 코딩, 창작 등 거의 모든 영역에서 상호작용 가능한 인공지능의 시대를 열었습니다.

---

## 1. 개요 및 역사 (Overview & History)

OpenAI가 주도한 "더 큰 데이터와 더 큰 모델이 정답이다"라는 철학의 승전보입니다.

- **2018년: GPT-1**: 트랜스포머의 디코더(Decoder)만을 사용하여, 지도 학습 없이도 사전 학습(Pre-training)만으로 유의미한 성능을 낼 수 있음을 증명했습니다.
- **2019년: GPT-2**: 모델 크기를 10배 키우자, 별도의 미세 조정(Fine-tuning) 없이도 다양한 작업(Zero-shot)을 수행하는 놀라운 능력을 보였습니다.
- **2020년: GPT-3**: '거대 언어 모델(LLM)'의 기준이 된 1,750억 개의 파라미터를 가진 모델로, 인간처럼 글을 쓰는 능력으로 전 세상을 놀라게 했습니다.
- **2022년~현재: ChatGPT & GPT-4**: RLHF(인간 피드백을 통한 강화학습)를 도입하여 AI가 인간의 의도를 더 잘 따르도록(Alignment) 개선되었으며, 최근에는 멀티모달(GPT-4o) 모델로 발전했습니다.

---

## 2. 내부 구조 (Internal Architecture)

GPT는 트랜스포머의 '디코더(Decoder)' 구조를 기반으로 하는 **Autoregressive(자기회귀)** 모델입니다.

| 구조 요소 | 역할 | 상세 설명 |
|:---|:---|:---|
| **Decoder-Only** | **문장 생성** | 앞서 나온 단어들을 보고 다음 단어를 예측하는 구조에 최적화됨. |
| **Masked Self-Attention** | **미래 차단** | 학습 시 현재 단어가 뒤에 올 단어 정보를 미리 보지 못하도록 가림으로써 '예측' 능력 강화. |
| **Zero/Few-shot** | **범용성** | 사전 학습된 지식을 바탕으로 몇 가지 예시만 보고도 처음 보는 문제를 해결함. |
| **RLHF** | **윤리/정렬** | 인간이 직접 AI의 답변 순위를 매겨, 더 유익하고 안전한 답변을 하도록 재학습함. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

GPT의 성공은 전 세계적인 LLM 경쟁을 촉발했습니다.

- **ChatGPT (InstructGPT)**: 대화형 인터페이스를 위해 지시 이행 능력을 극대화한 GPT-3.5의 변형입니다.
- **Llama / Claude / Mistral**: GPT의 독주에 맞서 메타(Llama), 앤스로픽(Claude) 등에서 선보인 강력한 경쟁 모델들입니다.
- **GPT-4o (Omni)**: 텍스트뿐만 아니라 비디오, 오디오를 실시간으로 동시에 처리하는 옴니 모델입니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1. **입력 처리 (Prompt)**: 사용자의 질문이 토큰 시퀀스로 입력됩니다.
2. **문맥 이해**: Masked Self-Attention을 통해 현재까지의 대화 흐름을 파악합니다.
3. **다음 토큰 예측**: 현재까지의 문맥에서 다음에 올 확률이 가장 높은 단어(Token)를 계산합니다.
4. **반복 생성**: 생성된 결과를 다시 입력에 포함시켜 문장이 끝날 때까지 한 글자씩 이어 붙입니다.
5. **필터링**: 모델 내부의 안전 가이드라인에 따라 유해한 답변을 걸러내고 출력합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1. **고급 텍스트 전처리 및 토크나이징**: GPT는 Byte-Pair Encoding(BPE)을 통해 텍스트를 효율적으로 압축합니다.
    - 👉 **관련 가이드**: [02_01. 고급 텍스트 전처리 토크나이징](../../01_Data_Preprocessing/03_Natural_Language_Processing/02_01_%EA%B3%A0%EA%B8%89_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EC%A0%84%EC%B2%98%EB%A6%AC_%ED%86%A0%ED%81%AC%EB%82%98%EC%9D%B4%EC%A7%95.md)
2. **긴 문맥 슬라이딩 윈도우**: 아주 긴 문서를 요약하거나 참고할 때 필수적인 창(Window) 제어 기법입니다.
    - 👉 **관련 가이드**: [V6_04. 긴 문맥 슬라이딩 윈도우](../../01_Data_Preprocessing/V6_04_%EA%B3%A7_%EB%AC%B8%EB%A0%A5_%EC%8A%AC%EB%9D%BC%EC%9D%B4%EB%94%A9_%EC%9C%88%EB%8F%84%EC%9A%B0.md)
3. **트러블 슈팅 가이드**: LLM 할루시네이션 및 추론 최적화 해결법.
    - 👉 **관련 가이드**: [T10. GPT/LLM 트러블 슈팅 가이드](../Troubleshooting_Guides/T10_GPT_LLM_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 백본 활용

GPT 계열의 LLM은 **거대 규모의 디코더 백본**을 어떻게 효율적으로 로드하고 튜닝하느냐가 핵심입니다.

- **프레임워크 및 라이브러리**: **HuggingFace Transformers**가 산업 표준이며, 대규모 모델을 위해 **DeepSpeed**나 **bitsandbytes** (Q LoRA) 등을 병행 활용합니다.
  - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **추천 백본 (LLM Backbones)**:
  - **소규모/학습용**: **GPT-2 small** (구조 이해용)
  - **중형/실무용**: **Llama-3-8B** 또는 **Mistral-7B** (최고의 가성비와 성능)
  - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)**
  - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 코딩 비서 (Co-Pilot)**: 사용자가 원하는 기능을 설명하면 실시간으로 코드를 생성하거나 버그를 찾아 수정합니다.
- **[Case 2] 전문 컨설팅 서비스**: 법률, 세무, 의료 지식을 바탕으로 사용자의 복합적인 질문에 전문적인 답변을 초안 형태로 제공합니다.
- **[Input/Output 형태]**:
  - **In**: `"점심 메뉴 추천해줘"` (프롬프트)
  - **Out**: `"비가 오니 따뜻한 칼국수는 어떠신가요?"` (생성된 문장)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)

```python
# GPT의 핵심 루프: 하나씩 생성 (Autoregressive)
def generate_text(prompt, max_len=50):
    tokens = tokenize(prompt)
    for _ in range(max_len):
        # 현재까지의 토큰으로 다음 토큰의 확률 분포 계산
        logits = model(tokens)
        next_token = sample_from_prob(logits[-1])
        # 생성된 토큰을 입력 끝에 추가
        tokens.append(next_token)
        if next_token == EOS: break # 문장 끝이면 종료
    return detokenize(tokens)
```

### 🎨 알고리즘 흐름도 (Flowchart)

```mermaid
graph TD
    User[User Prompt] --> Token[Tokenization]
    Token --> Decoder[Transformer Decoder: 문맥 분석]
    Decoder --> Prob[Probability Distribution]
    Prob --> Select[Next Token Selection]
    Select --> Loop{Repeat?}
    Loop -- Yes --> Token
    Loop -- No --> Output[Final Response]
```

---

### 🌱 [왕왕초보를 위한 30초 요약]

"다음에 올 단어를 맞히는 퀴즈를 수천억 번 푼 끝에, **세상의 모든 지식을 연결해서 말을 지어내는** **천재적인 이야기꾼**과 같습니다."

---

- **[다음 장으로: GAN (C11)](C11_GAN_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
