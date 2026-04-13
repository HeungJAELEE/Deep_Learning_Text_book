# Case 1.5: 산업용 다관절 로봇의 감속기 상태 진단
> **"로봇의 정밀한 움직임 속에 숨겨진 미세한 마찰 변화를 포착하여 가동 중단을 막습니다."**

본 사례연구는 자동차 조립이나 물류 환경에서 사용되는 6축 다관절 로봇의 핵심 부품인 '감속기'의 마모 및 그리스(Grease) 열화 상태를 전류와 토크 데이터를 통해 진단하는 과정을 다룹니다.

## 🎯 Mission
- **목표**: 감속기 파손 전 마찰력 변화를 감지하여 정기 점검 시점 최적화.
- **ROI**: 돌발 정지 시 발생하는 라인 당 분당 1,000만 원 이상의 손실 방어.
- **기술 스택**: TCN (Temporal Convolutional Network), Dynamic Time Warping (DTW), Contrastive Learning.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Joint): 움직임의 궤적과 부하 프로파일링](./Part_1_Data.md)**
2. **[Part 2. 모델(TCN): 빠르고 정확한 시계열 특징 추출](./Part_2_Model.md)**
3. **[Part 3. 학습(Contrastive): 페이로드 변화와 고장의 구분](./Part_3_Train.md)**
4. **[Part 4. 평가(Segmentation): 어느 구간, 어느 관절이 아픈가?](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Safety): 협동 로봇의 인간 충돌 감지 가속화](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 로봇 시스템 엔지니어](../../Job_guide/J04_Maintenance_Reliability.md)**
