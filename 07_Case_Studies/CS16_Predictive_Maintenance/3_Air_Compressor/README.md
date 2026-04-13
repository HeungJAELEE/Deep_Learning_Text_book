# Case 1.3: 에어 컴프레서의 소리 분석 및 공기 누설 탐지
> **"산업 현장의 소음 속에서 장비의 비명소리(결함음)를 골라냅니다."**

본 사례연구는 생산 라인의 필수 설비인 '에어 컴프레서'에서 발생하는 미세 공기 누설(Leakage) 및 밸브 구동 이상을 음향 기반 AI로 탐지하는 과정을 다룹니다.

## 🎯 Mission
- **목표**: 일반 배경 소음(Background Noise)과 누설 음(Hissing Sound)을 98% 정확도로 구분.
- **ROI**: 압축 공기 누설 차단으로 연간 전력비 약 1,500만 원(대당) 절감.
- **기술 스택**: PANNs (Pretrained Audio Neural Networks), Mel-Spectrogram, Data-augmentation (Pitch Shift).

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Acoustic): 소음을 정교한 그림으로](./Part_1_Data.md)**
2. **[Part 2. 모델(CRNN): 소리의 시간적 흐름과 패턴 학습](./Part_2_Model.md)**
3. **[Part 3. 학습(Augmentation): 강건한 청각 모델을 위한 노이즈 믹싱](./Part_3_Train.md)**
4. **[Part 4. 평가(Detection): 소리 이벤트 탐지(SED)와 신뢰도](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Localization): 누설 위치를 시각화하는 초음파 비전](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 스마트 팩토리 인프라 전문가](../../Job_guide/J04_Maintenance_Reliability.md)**
