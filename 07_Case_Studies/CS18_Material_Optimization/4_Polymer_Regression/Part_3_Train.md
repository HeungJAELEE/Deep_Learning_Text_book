# Case 1.4 Part 3. 품질 학습: 분포의 형태를 보존하는 손실 함수 설계

분자량 분포(MWD) 곡선을 예측할 때 가장 큰 난관은 일반적인 평균 제곱 오차(MSE)만으로는 곡선의 '모양'과 '경향'을 잡기 어렵다는 점입니다. 이를 해결하기 위한 특수 손실 함수 기법을 다룹니다.

## 1. 단순 MSE의 한계
MSE는 각 데이터 포인트(Bin)별로 차이를 계산합니다.
- **Problem**: MWD 봉우리(Peak)가 옆으로 살짝만 밀려도(Shift), MSE 입장에서는 모든 칸에서 오차가 발생한 것으로 인식하여 아주 큰 손실값($Loss$)을 줍니다. 이는 모델이 물리적인 흐름을 배우지 못하고 특정 칸의 숫자만 맞추려 들게 만듭니다.

## 2. 분포 학습을 위한 특수 손실 함수
1. **KL Divergence (Kullback-Leibler)**: 두 확률 분포 사이의 정보 손실량을 측정합니다. 예측된 곡선과 실제 측정 곡선 간의 '형태'가 얼마나 닮았는지를 직접적으로 최적화합니다.
2. **Wasserstein Loss (Earth Mover's Distance)**: 한 분포를 다른 분포로 바꾸기 위해 필요한 '최소한의 일(Work)'을 계산합니다. 봉우리가 옆으로 밀린 경우에도 '아, 살짝 밀렸구나'라는 공간적 정보를 학습에 반영할 수 있어 MWD 예측에 매우 강력합니다.
3. **Total Variation (TV) Loss**: 인접한 빈(Bin)들 사이의 급격한 값 변화를 억제하여, 예측된 MWD 곡선이 삐죽삐죽하지 않고 매끄러운 종 모양을 유지하도록 강제합니다.

## 3. 학습 세팅 (Pytorch 예시)
```python
import torch.nn.functional as F

def distribution_loss(pred, target):
    # 1. KL Divergence: 형태의 유사도
    kl_loss = F.kl_div(F.log_softmax(pred, dim=1), target, reduction='batchmean')
    
    # 2. MSE: 전체적인 양(Level)의 일치
    mse_loss = F.mse_loss(pred, target)
    
    # 두 손실 함수의 가중 합
    return 0.8 * kl_loss + 0.2 * mse_loss
```

---

## 🛠️ 실무 팁: "Log-scale Weighting"
- **High-MW Tail**: 고분자 물성에는 분자량이 아주 큰 '꼬리(Tail)' 부분이 결정적인 역할을 합니다. 학습할 때 분자량이 큰 구간에 가중치를 더 주도록 손실 함수를 설계해 보세요. 아주 미세한 꼬리 부분까지 AI가 정확히 맞출 때, 현장 엔지니어들의 신뢰를 얻을 수 있습니다.

---
- **[다음 단계: Part 4. 곡선 유사도 및 면적 평가 지표](./Part_4_Eval.md)**
- **[이전 단계: Part 2. 곡선 패턴을 인식하는 1D-CNN 모델 설계](./Part_2_Model.md)**
