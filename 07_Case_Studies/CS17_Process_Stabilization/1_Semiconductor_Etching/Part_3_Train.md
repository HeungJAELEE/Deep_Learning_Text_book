# Case 2.1 Part 3. 학습과 강건함: 챔버 미스매치 보정

> **"반도체 팹(FAB) 내에는 수백 대의 챔버가 존재하며, 동일한 레시피라도 챔버마다 미세한 편차(Chamber Mismatch)가 발생합니다. 모든 챔버에 통용되는 강건한 모델을 만드는 것이 핵심입니다."**

## 1. 도메인 적응 (Domain Adaptation)
특정 챔버에서 학습된 모델을 다른 챔버에 적용할 때 발생하는 성능 저하를 막기 위해 **DANN(Domain-Adversarial Neural Networks)**이나 소량의 데이터를 활용한 **전이 학습(Transfer Learning)** 전략을 사용합니다.

## 2. 가상 계측 신뢰도 지수 (Confidence Score)
모델이 예측한 값과 함께 '이 예측을 믿을 수 있는가'에 대한 지표를 함께 산출합니다.
- **방법**: Dropout을 활용한 불확실성 측정(MC Dropout)이나 오토인코더를 통한 입력 데이터의 이상치(Out-of-distribution) 점수를 산출합니다.
- **활용**: 신뢰도가 낮은 샘플은 시스템이 자동으로 실제 계측(Metrology) 장비로 보냅니다.

---

## 🛠️ 실무 팁: "학습 데이터의 선별"
- **Golden Chamber**: 가장 안정적으로 가동되는 챔버의 데이터를 베이스라인으로 잡으세요.
- **Seasonality of PM**: 설비 예방 보전(PM) 직후와 PM 직전의 데이터 특성이 다릅니다. PM 사이클 내에서의 상대적 시간을 학습 피처로 넣어 모델이 설비의 노후화를 인지하게 하세요.

---
- **[다음 단계: Part 4. 가상 계측 평가와 상관관계](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Transformer 모델 아키텍처](./Part_2_Model.md)**
