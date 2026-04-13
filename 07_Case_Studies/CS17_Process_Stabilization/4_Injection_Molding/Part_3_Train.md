# Case 2.4 Part 3. 사출 학습: 배치 간 편차 및 환경 변수 보정

사출 공정은 원재료(Resin)의 로트(Lot)별 점도 차이, 주변 온습도 변화, 냉각수 온도 유동 등에 따라 압력 파형의 기준점이 끊임없이 변합니다. 모델이 이러한 '배외적 변인'에 휘둘리지 않게 하는 학습 전략이 필수적입니다.

## 1. 잔차 학습: 마스터 커브와의 비교 (Residual Learning)
절대적인 압력 수치를 학습하면 원재료 점도가 바뀔 때마다 모든 정상 파형이 불량으로 오인될 수 있습니다. 이를 방지하기 위해 공정 셋업 시 결정된 **'마스터 사이클(Master Cycle)'**과의 차이(Residual)만을 학습시킵니다.

- **데이터 변환**: $X_{train} = X_{current} - X_{master}$
- **장점**: 공정 조건(Recipe)이 바뀌더라도 마스터 커브만 새로 지정하면 모델을 재학습시키지 않고 사용 가능합니다.

## 2. 도메인 적응: 환경 변수 임베딩 (Feature Fusion)
압력 파형 외에도 금형 온도, 가습기 상태, 냉각수 유입 온도 등을 **메타 데이터(Metadata)**로 취급하여 모델의 마지막 레이어에 결합(Concatenation)합니다.

```python
import torch
import torch.nn as nn

class MultiModalInjectionModel(nn.Module):
    def __init__(self):
        super(MultiModalInjectionModel, self).__init__()
        # 파형 분석 (1D-CNN)
        self.cnn = nn.Sequential(...)
        # 환경 변수 분석 (MLP)
        self.env_mlp = nn.Sequential(
            nn.Linear(5, 16),
            nn.ReLU()
        )
        # 결합 및 최종 판단
        self.fc = nn.Linear(32 + 16, 2)

    def forward(self, wave, env_vars):
        w_feat = self.cnn(wave)
        e_feat = self.env_mlp(env_vars)
        combined = torch.cat((w_feat, e_feat), dim=1)
        return self.fc(combined)
```

---

## 🛠️ 실무 팁: "Online Baseline Tracking"
- **Moving Baseline**: 최근 50 사이클의 정상 파형 평균을 실시간으로 업데이트하여 모델의 입력으로 넣어주세요. 이를 통해 계절 변화나 설비 노후화에 의한 완만한 데이터 드리프트를 효과적으로 상쇄할 수 있습니다.

---
- **[다음 단계: Part 4. 불량 오검출률 및 품질 감도 평가](./Part_4_Eval.md)**
- **[이전 단계: Part 2. 파형의 형태적 특징을 포착하는 딥러닝 모델링](./Part_2_Model.md)**
