# CS06. ADAS 신뢰성(Reliability): AI의 방패 설계

> **"AI가 스스로 '자신 없다'고 판단할 때, 제어권은 즉시 사람에게 넘어가야 합니다. 이것이 안전한 ADAS의 핵심입니다."**

본 패키지는 첨단 운전자 보조 시스템(ADAS)의 핵심 기술 중 하나인 **Fail-Safe** 설계와 인공지능 모델의 **불확실성(Uncertainty) 추정** 기술을 다룹니다. 성능보다 중요한 '신뢰'에 대한 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

신뢰성 모델링 및 시뮬레이션을 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 베이지안 확률 기반 불확실성 추정
pip install torch pyro-ppl

# 2. 강건성(Robustness) 테스트용 이미지 변형
pip install imagecorruptions

# 3. 모델 가속 및 경량화 검증
pip install tensorrt onnx

# 4. 시각화 및 로그 분석
pip install seaborn matplotlib
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Data Robustness & Corruption](./Part_1_Data.md)**: 
   - 센서 오염(Noise) 및 악천후 상황 시뮬레이션 데이터셋 구축.
2. **[Part 2. Uncertainty-aware Models](./Part_2_Model.md)**: 
   - Monte Carlo Dropout 등을 활용한 모델의 자신감(Confidence) 점수 산출.
3. **[Part 3. Calibration & Confidence Train](./Part_3_Train.md)**: 
   - 실제 정확도와 모델의 확신도를 일치시키는 Calibration 학습 전략.
4. **[Part 4. Reliability Assessment Metrics](./Part_4_Eval.md)**: 
   - 기대 보정 오차(ECE) 및 위험 구역 미탐지율 평가.
5. **[Part 5. Fail-Safe System & Multi-Model](./Part_5_Advanced.md)**: 
   - AI 판단이 모호할 때 수동 모드로 전환하는 로직 및 다중 모델 교차 검증.

---

## 🧪 Quick Test: Dropout as Uncertainty

추론 시 드롭아웃을 켜서 모델의 결과값이 얼마나 요동치는지 확인하는 기초 테스트입니다.

```python
import torch
import torch.nn as nn

def get_uncertainty_score(model, input_data, iterations=10):
    # 드롭아웃을 활성화한 상태로 여러 번 추론
    model.train() 
    preds = [model(input_data) for _ in range(iterations)]
    pred_stack = torch.stack(preds)
    
    # 예측값들의 분산(Variance)이 높을수록 AI는 현재 상황을 확신하지 못하는 것임
    uncertainty = pred_stack.var(dim=0).mean()
    return uncertainty
```

---
- **[이전 단계: ADAS 신뢰성 직무 가이드](../../Job_guide/J06_ADAS_Reliability.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**

---

## 📚 References & Resources

- **MC Dropout**: "Dropout as a Bayesian Approximation: Representing Model Uncertainty in Deep Learning" (Gal & Ghahramani, 2016) - [arXiv:1506.02142](https://arxiv.org/abs/1506.02142)
- **Model Calibration**: "On Calibration of Modern Neural Networks" (Guo et al., 2017) - [arXiv:1706.04599](https://arxiv.org/abs/1706.04599)
- **Fail-Safe Systems**: *ISO 26262 Road Vehicles – Functional Safety Standard Overview*
- **Theory & Architecture**:
  - [C00: Core Fundamental Blocks (불확실성 및 기초 블록)](../../02_Deep_Learning_Models/Chapters/C00_Core_Fundamental_Blocks.md)
  - [C02: CNN (인지 기반 아키텍처)](../../02_Deep_Learning_Models/Chapters/C02_CNN_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
