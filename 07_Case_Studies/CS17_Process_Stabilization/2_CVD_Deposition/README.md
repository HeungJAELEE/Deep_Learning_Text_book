# Case 2.2: CVD 증착 코팅 두께 균일도 제어 (Soft-Sensing)
> **"보이지 않는 기체(Gas)의 흐름과 열의 분포를 데이터로 읽어, 가장 완벽한 박막을 입힙니다."**

본 사례연구는 화학 기상 증착(CVD) 공정 중 발생하는 가스 확산 불균형과 온도 편차를 AI 소프트 센서로 감지하여, 코팅 두께의 균일도(Uniformity)를 실시간으로 제어하는 기술을 다룹니다.

## 🎯 Mission
- **목표**: 박막 두께 편차(Uniformity) 1% 이내로 제어.
- **ROI**: 코팅 불량률 20% 감소 및 고가 가스 원부자재 사용 효율 최적화.
- **기술 스택**: Hybrid MLP (Physics-informed), Kalman Filter, Bayesian Regression.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(CVD): 가스 압력, 유량 및 히터 온도 프로파일링](./Part_1_Data.md)**
2. **[Part 2. 모델(Hybrid MLP): 물리 방정식과 딥러닝의 결합](./Part_2_Model.md)**
3. **[Part 3. 학습(Aging): 챔버 노후화 및 내부 오염도의 적응형 학습](./Part_3_Train.md)**
4. **[Part 4. 평가(Uniformity): 두께 산포 분석과 Cp/Cpk 지표](./Part_4_Eval.md)**
5. **[Part 5. 고도화(APC): 실시간 레시피 조정을 통한 자율 공정 제어](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 공정 개선 엔지니어](../../Job_guide/J02_Production_Technology.md)**
