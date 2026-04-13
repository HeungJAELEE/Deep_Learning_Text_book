# CS03 Part 3. Balancing & Loss Engineering: 기울어진 운동장에서 학습하기

> **"1,000장의 정상 데이터보다, 1장의 불량 데이터를 제대로 학습하는 것이 QC AI의 숙명입니다."**

품질 관리 현장의 데이터는 불량이 매우 드뭅니다. 일반적인 Loss 함수(Cross Entropy)를 사용하면 모델은 "무조건 정상"이라고 답하는 게으른 모델이 되기 쉽습니다. 이 파트에서는 이를 극복하기 위한 **Focal Loss**와 **샘플링 전략**을 구현합니다.

---

## 1. Focal Loss 구현 (불량 데이터에 집중하기)

Focal Loss는 잘 맞히는 쉬운 샘플(정상)의 비중을 낮추고, 틀리기 쉬운 어려운 샘플(불량)에 큰 가중치를 부여합니다.

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

class FocalLoss(nn.Module):
    def __init__(self, alpha=0.25, gamma=2.0):
        super(FocalLoss, self).__init__()
        self.alpha = alpha
        self.gamma = gamma

    def forward(self, inputs, targets):
        # inputs: [Batch, Class], targets: [Batch]
        ce_loss = F.cross_entropy(inputs, targets, reduction='none')
        pt = torch.exp(-ce_loss) # 맞힐 확률
        
        # Focal Loss 수식: alpha * (1-pt)^gamma * CE
        focal_loss = self.alpha * (1 - pt)**self.gamma * ce_loss
        
        return torch.mean(focal_loss)

# loss_fn = FocalLoss(alpha=0.5, gamma=2.0)
```

---

## 2. Weighted Random Sampler (데이터 편식 방지)

학습 시 한 배치(Batch) 안에 불량 데이터가 최소 1~2개는 반드시 포함되도록 강제하는 샘플링 전략입니다.

```python
from torch.utils.data import WeightedRandomSampler

def get_balanced_sampler(labels):
    """
    labels: 전체 데이터의 정답 리스트 [0, 0, 0, 1, 0, ...]
    """
    class_counts = np.bincount(labels) # [정상수, 불량수]
    class_weights = 1. / torch.tensor(class_counts, dtype=torch.float)
    
    # 각 데이터 샘플에 대한 가중치 부여
    sample_weights = class_weights[labels]
    
    sampler = WeightedRandomSampler(
        weights=sample_weights,
        num_samples=len(sample_weights),
        replacement=True
    )
    
    return sampler

# train_loader = DataLoader(dataset, batch_size=32, sampler=get_balanced_sampler(all_labels))
```

---

## 🛠️ 실무 팁: Threshold Tuning

- **Recall over Precision**: QC 현장에선 "불량을 정상으로 놓치는 것(Miss)"이 "정상을 불량으로 잡는 것(Over-kill)"보다 100배 위험합니다.
- **Sigmoid Threshold**: 최종 출력층의 임계값을 기본값인 `0.5`가 아닌 `0.2`~`0.3` 정도로 낮추어, 조금이라도 의심되면 불량으로 판정하도록 튜닝하세요.

---
- **[다음 단계: Part 4. Inspection Metrics & Post-processing](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Vision Architecture (YOLO & Unet)](./Part_2_Model.md)**
