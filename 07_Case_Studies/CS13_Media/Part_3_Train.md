# CS13 Part 3. Sequential Training: 다음 시청 영상을 맞혀라

> **"로맨틱 코미디를 본 직후의 사용자는 또 다른 웃음을 찾을까요, 아니면 분위기를 바꿔 스릴러를 선호할까요? 추천은 단순한 목록이 아니라 '흐름(Sequence)'에 대한 응답이어야 합니다."**

사용자의 시청 이력은 하나의 문장과 같습니다. **BERT4Rec**이나 **SASRec**과 같은 모델은 자연어 처리 기술을 빌려와, 사용자의 과거 행동 시퀀스로부터 다음에 올 아이템을 예측합니다.

---

## 1. BERT4Rec 기반 시퀀셜 추천

입력 데이터 중 일부 아이템을 마스킹(Masking)하고, 주변 맥락을 통해 무엇이 그 자리에 올지 맞히도록 학습합니다.

```python
# [Conceptual Logic with Transformer Encoder]
from torch.nn import TransformerEncoder, TransformerEncoderLayer

class BERT4Rec(nn.Module):
    def __init__(self, item_num, max_len, n_layers=2, n_heads=4):
        super(BERT4Rec, self).__init__()
        # 1. 아이템 임베딩 + 위치 임베딩(Positional Encoding)
        self.item_emb = nn.Embedding(item_num + 1, 64, padding_idx=0)
        self.pos_emb = nn.Embedding(max_len, 64)
        
        # 2. Transformer 레이어: 각 시점의 관계를 어텐션으로 파악
        encoder_layers = TransformerEncoderLayer(d_model=64, nhead=n_heads)
        self.transformer = TransformerEncoder(encoder_layers, n_layers)
        
        self.out = nn.Linear(64, item_num)

    def forward(self, seq_indices):
        # seq_indices: (Batch, Max_len)
        x = self.item_emb(seq_indices) + self.pos_emb(torch.arange(seq_indices.size(1)))
        x = self.transformer(x.transpose(0, 1)).transpose(0, 1)
        return self.out(x)
```

---

## 2. 세션 기반 추천 (Session-based Rec)

로그인하지 않은 사용자나 일회성 방문자의 경우, 과거 이력 없이 현재 세션의 클릭 흐름만으로 추천을 생성해야 합니다.

```python
# GRU나 RNN을 이용해 최근 N개의 클릭 아이템의 순차적 정보 반영
# hidden_state = gru(current_click_item, previous_hidden_state)
# next_item_probs = softmax(W * hidden_state)
```

---

## 🛠️ 실무 팁: "흐름을 타는 추천 전략"

- **Long-term vs Short-term Memory**: 사용자의 변치 않는 근본 취향(장기)과 지금 막 관심을 보인 토픽(단기)을 결합하세요. 장기는 고정된 임베딩으로, 단기는 어텐션이나 RNN으로 처리하여 합치는 **GRU4Rec+** 같은 모델이 효과적입니다.
- **Negative Feedback in Sequence**: 사용자가 시나리오 중 특정 영상을 'Skip'했다면, 그 정보를 강력한 부정 신호로 시퀀스에 포함시키세요. 다음 추천 리스트에서 유사 장르를 즉각 제외하는 역동적인 반응이 가능해집니다.
- **Data Augmentation (Sub-sequence)**: 하나의 긴 시청 이력을 여러 개의 짧은 조각으로 잘라 학습 데이터를 늘리세요. 모델이 다양한 취향의 변화 과정을 배울 수 있습니다.

---
- **[다음 단계: Part 4. Beyond Accuracy: Diversity & Novelty](./Part_4_Eval.md)**
- **[이전 단계: Part 2. DeepFM & CTR Prediction](./Part_2_Model.md)**
