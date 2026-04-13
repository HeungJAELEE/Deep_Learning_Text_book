# CS15 Part 3. LTV Training: 사용자의 가치를 미래로 투영하다

> **"오늘 만 원을 결제한 고객과, 결제는 안 했지만 1년 동안 매일 접속할 고객. 누구의 가치가 더 높을까요? AI는 단순 누적액을 넘어 '미래의 잠재력'을 학습합니다."**

게임과 광고 산업의 성공 지표는 **LTV(Lifetime Value, 생애 가치)**입니다. 사용자가 서비스에 머무는 동안 발생시킬 총수익을 예측하여, 마케팅 비용(CAC)을 효율적으로 집행하는 전략을 배웁니다.

---

## 1. LTV 예측: 회귀와 분류의 결합 (Zero-inflated Model)

대부분의 사용자는 결제를 하지 않습니다(0원). 이를 해결하기 위해 '결제 여부'를 먼저 판단하고, 결제한다면 '얼마나 할지'를 예측하는 두 가지 모델을 결합합니다.

```python
import torch.nn as nn

class LTVModel(nn.Module):
    def __init__(self, input_dim):
        super(LTVModel, self).__init__()
        self.shared_backbone = nn.Sequential(
            nn.Linear(input_dim, 128),
            nn.ReLU(),
            nn.Dropout(0.2)
        )
        
        # 1. 결제 확률 예측 (Classification)
        self.prob_head = nn.Linear(128, 1)
        
        # 2. 결제 금액 예측 (Regression)
        self.amount_head = nn.Linear(128, 1)

    def forward(self, x):
        features = self.shared_backbone(x)
        prob = torch.sigmoid(self.prob_head(features))
        amount = torch.exp(self.amount_head(features)) # 금액은 항상 양수이므로 exp 적용
        
        # 최종 LTV = 결제 확률 * 예상 금액
        return prob * amount
```

---

## 2. 이탈 징후 조기 포착 (Early Warning System)

사용자가 완전히 떠나기 전, 플레이 시간이 줄거나 특정 컨텐츠 이용 빈도가 낮아지는 미세한 변화를 학습합니다.

```python
# [Conceptual Logic]
# 1. 최근 3일간의 활동 지표 vs 지난 1개월 평균 지표 비교
# 2. 활동 하락폭(Delta)이 임계치를 넘는 경우 '이탈 위험군'으로 분류
# 3. 위험군에게 타겟 광고나 특별 보상(Coupon)을 실시간으로 발급
```

---

## 🛠️ 실무 팁: "장기적인 평화와 수익"

- **Clustering-based Segment**: LTV를 개별 숫자 하나로 보기보다는 '고래 고객(Whale)', '라이트 유저' 등 군집을 나누어 관리하세요. 각 군집별로 서로 다른 모델 가중치를 적용하면 전반적인 예측력이 향상됩니다.
- **Negative Label for Toxic Behavior**: 게임에서 욕설이나 비매너 행위(Abusing)를 하는 사용자는 매출에는 도움이 될지 몰라도 장기적으로 다른 사용자들을 이탈하게 만들어 전체 LTV를 깎아먹습니다. **사회적 비용**을 고려한 가치 산정이 필요합니다.
- **Incremental LTV**: "이 광고를 안 보여줬어도 결제했을 사람"과 "광고 덕분에 결제한 사람"을 구별하세요. 광고 집행의 순수한 효과(Lift)를 학습하는 것이 마케팅 효율화의 정수입니다.

---
- **[다음 단계: Part 4. Multi-Armed Bandit (MAB)](./Part_4_Eval.md)**
- **[이전 단계: Part 2. DeepFM & DCN for CTR](./Part_2_Model.md)**
