# CS06 Part 3. Calibration Strategy: AI가 정직해지는 훈련

> **"모델이 80%의 확률이라고 답했다면, 실제로 10번 중 8번을 맞혀야 '정직한 보정(Calibration)'이 된 것입니다."**

학습이 고도화된 딥러닝 모델은 흔히 자신감(Confidence)이 실제 정확도보다 비정상적으로 높게 나타납니다. 이를 **Over-confidence**라고 하며, ADAS 신뢰성에서는 이를 억제하고 정직하게 보정하는 학습 및 후처리 전략이 필수적입니다.

---

## 1. Temperature Scaling (온도 보정)

학습이 끝난 모델의 최상단 Softmax 출력 직전에 '온도(T)' 파라미터를 추가하여 확률 분포를 부드럽게(Smoothing) 만듭니다.

```python
import torch
import torch.nn as nn

class ModelWithTemperature(nn.Module):
    def __init__(self, model):
        super(ModelWithTemperature, self).__init__()
        self.model = model
        # 온도는 1.0에서 시작하며, 검증 셋을 통해 최적값으로 학습됨
        self.temperature = nn.Parameter(torch.ones(1) * 1.5)

    def forward(self, input):
        logits = self.model(input)
        # 로짓을 온도로 나누어 확률의 첨도(Peak)를 낮춤
        return logits / self.temperature
```

---

## 2. 정규화 및 평활화 (Label Smoothing)

학습 시 정답 레이블을 [1, 0]이 아닌 [0.9, 0.1]처럼 부드럽게 주어, 모델이 특정 클래스에 대해 극단적인 확신을 갖지 않도록 유도합니다.

```python
import torch.nn.functional as F

def label_smoothing_loss(pred, target, smoothing=0.1):
    """
    레이블 평활화를 적용한 Cross Entropy Loss
    """
    n_class = pred.size(1)
    one_hot = torch.full_like(pred, fill_value=smoothing / (n_class - 1))
    one_hot.scatter_(1, target.unsqueeze(1), 1.0 - smoothing)
    
    log_prob = F.log_softmax(pred, dim=1)
    loss = (-one_hot * log_prob).sum(dim=1).mean()
    
    return loss
```

---

## 🛠️ 실무 팁: "언제 보정을 수행해야 할까?"

- **Post-hoc Calibration**: 모델의 가중치를 바꾸지 않고 마지막 출력만 건드리는 Platt Scaling이나 Temperature Scaling은 **검증 세트(Validation Set)**에서 수행해야 합니다. 학습 세트에서 하면 효과가 없습니다.
- **Negative Log Likelihood vs ECE**: 학습 중에는 NLL 손실을 줄이는 데 집중하되, 최종 모델 선정 시에는 뒤이어 나올 **ECE(Expected Calibration Error)** 점수를 기준으로 '가장 정직한 모델'을 골라야 합니다.

---
- **[다음 단계: Part 4. Reliability Assessment Metrics](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Reliability Models](./Part_2_Model.md)**
