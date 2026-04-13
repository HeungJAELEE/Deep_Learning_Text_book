# Case 2.1 Part 2. Transformer 모델: 다변량 시계열의 복합 관계 학습

> **"식각 공정의 센서 데이터는 서로 다른 시점에 발생한 이벤트들이 복합적으로 얽혀 있습니다. Transformer의 Self-Attention은 어떤 센서가 어떤 시점에 중요한지를 스스로 찾아냅니다."**

## 1. Transformer (Encoder-only) 아키텍처
가상 계측(VM)은 과거의 시퀀스를 보고 하나의 결과값(Depth/CD)을 예측하는 'Many-to-One' 구조입니다. BERT와 유사한 Encoder 구조를 사용하여 특징을 추출합니다.

```python
import torch.nn as nn

class EtchingTransformer(nn.Module):
    def __init__(self, input_dim, model_dim, nhead, nlayers):
        super().__init__()
        self.embedding = nn.Linear(input_dim, model_dim)
        encoder_layers = nn.TransformerEncoderLayer(d_model=model_dim, nhead=nhead)
        self.transformer_encoder = nn.TransformerEncoder(encoder_layers, num_layers=nlayers)
        self.fc = nn.Sequential(
            nn.Linear(model_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 1) # 예측할 식각 두께(nm)
        )

    def forward(self, x):
        # x: (Sequence_length, Batch, Input_dim)
        x = self.embedding(x)
        output = self.transformer_encoder(x)
        # 마지막 시점 또는 Pooling 결과를 사용
        return self.fc(output[-1])
```

---

# Case 2.1 Part 3. 학습과 강건함: 챔버 미스매치 보정

반도체 팹(FAB) 내에는 수동 챔버가 존재하며, 동일한 레시피라도 챔버마다 미세한 편차(Chamber Mismatch)가 발생합니다.

## 1. 도메인 적응 (Domain Adaptation)
특정 챔버에서 학습된 모델을 다른 챔버에 적용할 때 발생하는 성능 저하를 막기 위해, 소량의 타겟 챔버 데이터를 활용한 **파인튜닝(Fine-tuning)** 전략을 사용합니다.

## 2. 가상 계측 신뢰도 지수 (Confidence Score)
모델이 예측한 값과 함께 '이 예측을 믿을 수 있는가'에 대한 점수를 함께 산출합니다. 센서 값이 평소 학습 범위를 크게 벗어나면 신뢰도를 낮추어 엔지니어가 직접 계측하도록 유도합니다.

---

## 🛠️ 실무 팁: "고차원 데이터의 함정"
- **Attention Map Visualization**: 모델이 어떤 스텝(예: Main Etch의 특정 구간)을 중요하게 보는지 시각화하세요. 만약 모델이 무의미한 구간(Idle)을 보고 있다면 데이터를 다시 정렬해야 합니다.
- **Label Delay**: 가상 계측의 정답(Label)이 되는 실제 계측 데이터는 공정 후 몇 시간~며칠 뒤에 나옵니다. 이 **Time-lag**를 고려하여 모델을 업데이트하는 데이터 파이프라인(MLOps)을 설계해야 합니다.

---
- **[다음 단계: Part 4. 가상 계측 평가와 상관관계](./Part_4_Eval.md)**
- **[이전 단계: Part 1. 식각 공정 데이터 전처리](./Part_1_Data.md)**
