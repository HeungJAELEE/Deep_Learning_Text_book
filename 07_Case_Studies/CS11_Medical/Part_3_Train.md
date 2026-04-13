# CS11 Part 3. Medical Training: 부족한 레이블과 싸우다

> **"의료 데이터는 구하기 어렵고, 정답지를 만드는 전문의의 시간은 비쌉니다. AI는 적은 양의 데이터로도 최대의 효과를 내는 '가성비 학습' 능력이 필요합니다."**

의료 AI 학습의 최대 난제는 **레이블 부족(Label Scarcity)**입니다. 이를 해결하기 위해 의료 영상에 특화된 데이터 증강과 준지도 학습(Semi-supervised Learning) 전략을 사용합니다.

---

## 1. 의료용 데이터 증강 (Elastic Transform)

인체 장기는 고정된 형태가 아니라 유동적으로 변형될 수 있습니다. 이를 시뮬레이션하기 위해 기하학적 왜곡을 가합니다.

```python
import albumentations as A

def medical_augmentation():
    return A.Compose([
        # 1. 탄성 변형 (Elastic Transform): 장기의 유동적인 형태 시뮬레이션
        A.ElasticTransform(p=0.5, alpha=120, sigma=120 * 0.05, alpha_affine=120 * 0.03),
        
        # 2. 강도 변화 (Gamma): 촬영 장비의 셋팅 차이 대응
        A.RandomGamma(p=0.5),
        
        # 3. 미세 회정 및 스케일링
        A.ShiftScaleRotate(shift_limit=0.05, scale_limit=0.05, rotate_limit=15, p=0.5),
    ])
```

---

## 2. 준지도 학습 (Consistency Regularization)

레이블이 있는 데이터는 정답을 맞히도록 학습하고, 레이블이 없는 데이터는 '이미지를 조금 변형해도 AI의 판단이 달라지지 않아야 한다'는 일관성을 학습합니다.

```python
def consistency_loss(unlabeled_image, model):
    # 동일한 이미지에 서로 다른 증강 적용
    aug1 = apply_aug(unlabeled_image, seed=1)
    aug2 = apply_aug(unlabeled_image, seed=2)
    
    # 두 출력값이 비슷하도록 유도 (KL Divergence 등 사용)
    out1 = model(aug1)
    out2 = model(aug2)
    
    loss = nn.MSELoss()(out1, out2)
    return loss
```

---

## 🛠️ 실무 팁: "의료 학습의 디테일"

- **Cross-validation by Patient**: 동일한 환자의 여러 슬라이스가 Train/Val 세트로 나뉘면 정보 누출(Data Leakage)이 발생합니다. 반드시 **환자 ID 단위로 그룹을 나누어(GroupKFold)** 검증해야 실제 현장에서의 성능을 신뢰할 수 있습니다.
- **Mixup Augmentation**: 두 의료 영상을 섞어서 학습시키면 모델이 특정 픽셀에 과적합(Overfitting)되지 않고 전반적인 분포를 학습하는 데 큰 도움이 됩니다.
- **Imbalanced Class Weights**: 종양은 전체 이미지에서 차지하는 비중이 매우 작습니다. **Dice Loss와 Cross Entropy를 섞어서(DiceCE Loss)** 사용하거나, 종양 부근에 가중치를 주는 오버샘플링 전략이 필수입니다.

---
- **[다음 단계: Part 4. Clinical Accuracy & Dice Score](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Segmentation Architectures](./Part_2_Model.md)**
