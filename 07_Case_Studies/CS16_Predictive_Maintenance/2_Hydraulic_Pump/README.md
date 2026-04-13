# Case 1.2: 유압 펌프의 압력 파형 분석 및 캐비테이션 탐지
> **"보이지 않는 유체의 흐름 속에 숨겨진 고장의 주파수를 찾아냅니다."**

본 사례연구는 중장비 및 제조 설비의 동력원인 '유압 펌프' 내부에서 발생하는 캐비테이션(기포 발생) 및 실린더 비정상 마모를 탐지하는 과정을 다룹니다.

## 🎯 Mission
- **목표**: 펌프 소손으로 이어지는 캐비테이션 현상을 초기에 99% 확률로 탐지.
- **ROI**: 유압 시스템 전체 세척 비용(수천만 원) 및 펌프 교체 비용 절감.
- **기술 스택**: CNN (Computer Vision), Librosa (Spectrogram), Bayesian Optimization.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Pressure): 파형을 이미지로 변환하기](./Part_1_Data.md)**
2. **[Part 2. 모델(CNN): 미세한 노이즈 패턴의 시각적 학습](./Part_2_Model.md)**
3. **[Part 3. 학습(Transfer): 도메인 적응형 전이 학습 전략](./Part_3_Train.md)**
4. **[Part 4. 평가(Explanability): 왜 결함으로 판정했는가? (Grad-CAM)](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Multi-Sensor): 유온 및 청정도 데이터 결합 전략](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 설비 보전 전문가](../../Job_guide/J04_Maintenance_Reliability.md)**
