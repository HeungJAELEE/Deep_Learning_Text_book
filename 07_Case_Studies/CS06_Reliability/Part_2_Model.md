# CS06 Part 2. Reliability Models: AI의 '자신감' 측정

> **"똑똑한 AI는 정답을 맞히는 AI가 아니라, 자신이 언제 틀릴지 아는 AI입니다. 이를 통계적으로 측정하는 것이 신뢰성 모델링의 핵심입니다."**

단순한 분류 모델은 오답일지라도 99%의 확률로 확신하며 결과를 출력하곤 합니다(Over-confidence). ADAS 신뢰성 설계에서는 이를 방지하기 위해 **Epistemic Uncertainty(모델의 지식 부족으로 인한 불확실성)**를 계산합니다.

---

## 1. Monte Carlo Dropout (MC Dropout)

학습 때만 쓰던 드롭아웃을 추론(Inferencing) 시에도 사용하여, 여러 번의 실행 결과가 얼마나 일관된지 확인합니다.

```python
import torch
import torch.nn as nn

class UncertaintyModel(nn.Module):
    def __init__(self, base_model):
        super(UncertaintyModel, self).__init__()
        self.model = base_model

    def predict_with_uncertainty(self, x, n_iter=10):
        # 1. 추론 시에도 드롭아웃 활성화 (Evaluation 모드가 아님)
        self.model.train() 
        
        results = []
        for _ in range(n_iter):
            results.append(self.model(x))
            
        results = torch.stack(results) # (n_iter, batch, classes)
        
        # 2. 결과들의 평균과 분산 계산
        mean_prob = torch.mean(torch.softmax(results, dim=-1), dim=0)
        variance = torch.var(torch.softmax(results, dim=-1), dim=0)
        
        return mean_prob, variance
```

---

## 2. Bayesian Neural Networks (BNN)

가중치 자체가 고정된 숫자가 아니라 '확률 분포'로 정의된 모델입니다.

```python
import pyro
import pyro.distributions as dist
from pyro.nn import PyroModule, PyroSample

class BayesianLinear(PyroModule):
    def __init__(self, in_features, out_features):
        super().__init__()
        # 가중치를 정규분포 N(0, 1)에서 샘플링하도록 정의
        self.weight = PyroSample(dist.Normal(0, 1).expand([out_features, in_features]).to_event(2))
        self.bias = PyroSample(dist.Normal(0, 1).expand([out_features]).to_event(1))

    def forward(self, x):
        return torch.nn.functional.linear(x, self.weight, self.bias)
```

---

## 🛠️ 실무 팁: "빠른 신뢰성 판단을 위한 선택"

- **MC Dropout vs BNN**: BNN은 이론적으로 완벽하지만 학습과 추론이 매우 느리고 수학적으로 복잡합니다. **실무 자율주행 현장에서는 기존 모델에 드롭아웃 층만 추가하면 바로 쓸 수 있는 MC Dropout을 훨씬 선호**합니다.
- **Deep Ensembles**: 리소스 여유가 있다면 똑같은 모델 3~5개를 서로 다른 난수(Seed)로 학습시켜 투표하게 하세요. 모든 모델이 "저건 사람이다"라고 할 때만 믿는 방식이 가장 강력한 Fail-safe입니다.

---
- **[다음 단계: Part 3. Calibration & Confidence Train](./Part_3_Train.md)**
- **[이전 단계: Part 1. Data Robustness](./Part_1_Data.md)**
