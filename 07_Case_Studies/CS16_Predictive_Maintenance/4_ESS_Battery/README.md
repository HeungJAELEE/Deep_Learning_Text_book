# Case 1.4: ESS 배터리 효율 모델링 및 SOH 예측
> **"수천 개의 셀로 이루어진 에너지 저장 장치의 수명을 디지털 트윈으로 정밀하게 추적합니다."**

본 사례연구는 신재생 에너지 저장 시스템(ESS)의 핵심인 리튬 이온 배터리의 **SOH (State of Health, 건강 상태)**를 예측하고, 잔존 수명(RUL)을 관리하는 시계열 AI 모델링 과정을 다룹니다.

## 🎯 Mission
- **목표**: 배터리 잔존 수명(RUL) 예측 오차 ±5% 이내 확보.
- **ROI**: 교체 주기 최적화를 통한 운영 비용 20% 절감 및 화재 사전 예방.
- **기술 스택**: Temporal Fusion Transformer (TFT), DeepAR, Scikit-learn (Preprocessing).

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Battery): 전압과 전류의 시계열 프로파일링](./Part_1_Data.md)**
2. **[Part 2. 모델(TFT): 장기 시계열 종속성 학습](./Part_2_Model.md)**
3. **[Part 3. 학습(Validation): 시계열 교차 검증과 데이터 불균형](./Part_3_Train.md)**
4. **[Part 4. 평가(RUL): 잔존 수명 예측의 정확성과 불확실성](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Safety): 열폭주 전조 현상 탐지 로직](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 에너지 저장 장치 전문가](../../Job_guide/J04_Maintenance_Reliability.md)**
