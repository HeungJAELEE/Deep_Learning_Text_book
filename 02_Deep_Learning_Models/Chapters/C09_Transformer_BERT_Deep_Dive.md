# C09. Transformer & BERT Deep Dive: 문맥을 파악하는 어텐션의 혁명

트랜스포머는 데이터 사이의 관계를 '어텐션(Attention)' 메커니즘으로 파악하여 병렬 처리가 가능하게 한 현대 딥러닝(LLM 등)의 근간 모델입니다. 언어의 선후 관계를 넘어서 전역적인 문맥을 한순간에 잡아내는 '언어 이해의 혁명'을 일으켰습니다.

---

## 1. 개요 및 역사 (Overview & History)

RNN의 시대가 가고 '어텐션'의 시대가 도래한 순간입니다.

- **2017년: "Attention Is All You Need"**: 구글 브레인의 아시시 바스와니(Ashish Vaswani) 등이 발표한 논문으로, RNN과 CNN 없이 오직 '어텐션'만으로 학습이 가능한 트랜스포머 아키텍처를 제안했습니다.
- **2018년: BERT(Bidirectional Encoder Representations from Transformers)**: 구글이 발표했습니다. 문장을 앞에서 뒤로, 뒤에서 앞으로 모두 읽어 문맥을 양방향으로 완벽히 이해하는 'Self-supervised' 사전 학습 방식을 정립했습니다.

---

## 2. 내부 구조 (Internal Architecture)

트랜스포머는 RNN처럼 순서대로 읽는 대신, 모든 단어를 동시에 넣고 서로의 상관관계를 계산합니다.

| 구조 요소 | 역할 | 상세 설명 |
|:---|:---|:---|
| **Self-Attention** | **맥락 파악** | 문장 내 모든 단어가 서로 얼마나 관련 있는지 점수(Query, Key, Value)를 매김. |
| **Multi-Head Attention** | **입체적 분석** | 여러 개의 어텐션을 동시에 돌려 주어, 동사, 목적어 등 다양한 문법적 관계를 포착. |
| **Positional Encoding** | **위치 부여** | 모든 단어를 동시 처리하므로, 단어의 순서 정보를 알려주기 위해 고유의 사인함수 값을 더함. |
| **Encoder/Decoder** | **이해/생성** | BERT는 인코더(이해)만 사용하고, GPT는 디코더(생성)만 사용하는 방식으로 분화됨. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

트랜스포머는 현대 자연어 처리(NLP)를 넘어 시각 인지(Vision) 모델로도 확장되었습니다.

- **BERT (2018)**: 문장 중간의 단어를 맞추는 MLM(Masked Language Model) 학습을 통해 검색, QA 성능을 비약적으로 높였습니다.
- **RoBERTa / ALBERT**: BERT를 더 길게 학습시키거나(RoBERTa), 파일 크기를 혁신적으로 줄이는(ALBERT) 최적화 모델들이 등장했습니다.
- **T5 (Text-to-Text Transfer Transformer)**: 모든 문제를 "텍스트 입력 -> 텍스트 출력"으로 통합하며 범용 인공지능의 기틀을 마련했습니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1. **임베딩 생성**: 단어를 숫자로 변환하고 위치 정보(Positional Encoding)를 더합니다.
2. **어텐션 점수 계산**: 각 단어가 정답을 맞히는 데 어떤 단어의 도움을 받아야 할지 '집중도'를 계산합니다.
3. **병렬 정보 전파**: RNN처럼 단계를 밟지 않고 모든 단어의 어텐션을 한꺼번에 계산하여 학습 속도를 획기적으로 높입니다.
4. **피드포워드(FFN)**: 파악된 관계 정보를 바탕으로 더 복잡하고 고차원적인 문맥 벡터로 변환합니다.
5. **결과 출력**: 단어 사이의 관계가 녹아든 최종 벡터를 출력하여 감정 분석, 질문 답변(QA) 등에 활용합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1. **고급 텍스트 전처리 및 토크나이징**: 트랜스포머 모델의 성능은 토크나이징(BPE, WordPiece) 품질에 직결됩니다.
    - 👉 **관련 가이드**: [02_01. 고급 텍스트 전처리 토크나이징](../../01_Data_Preprocessing/03_Natural_Language_Processing/02_01_%EA%B3%A0%EA%B8%89_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EC%A0%84%EC%B2%98%EB%A6%AC_%ED%86%A0%ED%81%AC%EB%82%98%EC%9D%B4%EC%A7%95.md)
2. **긴 문맥 슬라이딩 윈도우**: 트랜스포머의 고정 입력 크기 제한을 우회하기 위한 기법입니다.
    - 👉 **관련 가이드**: [V6_04. 긴 문맥 슬라이딩 윈도우](../../01_Data_Preprocessing/V6_04_%EA%B3%A7_%EB%AC%B8%EB%A0%A5_%EC%8A%AC%EB%9D%BC%EC%9D%B4%EB%94%A9_%EC%9C%88%EB%8F%84%EC%9A%B0.md)
3. **트러블 슈팅 가이드**: 멀티헤드 차원 불일치 및 미래 정보 마스킹 오류 해결법.
    - 👉 **관련 가이드**: [T09. Transformer 트러블 슈팅 가이드](../Troubleshooting_Guides/T09_Transformer_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 백본 활용

트랜스포머 아키텍처는 현대 NLP의 **핵심 백본(Language Backbone)**입니다.

- **프레임워크 및 라이브러리**: 트랜스포머 구현은 **HuggingFace Transformers** 라이브러리가 사실상 표준이며, PyTorch와의 연동성이 가장 우수합니다.
  - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **추천 백본 (Language Models)**:
  - **이해/분류 (BERT 계열)**: **RoBERTa-base** (BERT의 상위 호환)
  - **경량화 (Mobile)**: **DistilBERT** (핵심 성능은 유지하며 속도 향상)
  - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)**
  - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 텍스트 감정 분석**: 고객의 리뷰 텍스트를 분석하여 긍정/부정 여부를 판단하거나 주요 불만 사항을 정밀하게 요약합니다.
- **[Case 2] 지능형 검색 엔진**: 키워드 매칭이 아닌, 사용자의 '의도'와 '문맥'을 파악하여 가장 연관성 높은 문서를 찾아줍니다.
- **[Input/Output 형태]**:
  - **In**: `[Batch, Sequence_Length]` (단어 인덱스 리스트)
  - **Out**: `[Batch, Classes]` (분류 결과) 또는 `[Batch, Seq, Hidden]` (문맥 임베딩)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)

```python
# Self-Attention 핵심 로직 (PyTorch style)
def scaled_dot_product_attention(Q, K, V):
    # 1. 단어 간 유사도(Dot Product) 계산
    matmul_qk = torch.matmul(Q, K.transpose(-2, -1))
    # 2. 값의 크기를 조절하여 Gradient 안정화
    dk = Q.size(-1)
    scaled_attention_logits = matmul_qk / math.sqrt(dk)
    # 3. 확률 분포(Softmax) 적용
    attention_weights = torch.softmax(scaled_attention_logits, dim=-1)
    # 4. 중요한 정보를 가중 합산하여 결과물 도출
    output = torch.matmul(attention_weights, V)
    return output
```

### 🎨 알고리즘 흐름도 (Flowchart)

```mermaid
graph TD
    In[Input Tokens] --> Emb[Embedding + Positional Info]
    Emb --> MHA[Multi-Head Attention: 수평적 맥락 파악]
    MHA --> Norm[Add & Layer Norm]
    Norm --> FFN[Feed Forward: 수직적 특징 강화]
    FFN --> Out[Contextual Representation]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]

"문장의 모든 단어를 한꺼번에 펼쳐놓고, **중요한 단어들끼리 서로 선을 연결**해서 맥락을 파악하는 **통찰력 있는 전문가**와 같습니다."

---

- **[다음 장으로: GPT Family (C10)](C10_GPT_Family_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
