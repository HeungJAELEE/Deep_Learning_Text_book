# Case 2.5: 연주 공정(Continuous Casting) 용강 온도 및 레벨 제어
> **"1,500도의 쇳물이 흐르는 몰드는 거대한 에너지의 집합체입니다. 시공간 데이터를 통해 그 흐름을 읽고 사고를 방지합니다."**

본 사례연구는 제강 공정의 핵심인 **연주(Continuous Casting)** 공정에서 몰드(Mold) 내부의 용강 수위와 온도 분포를 AI로 정밀 분석하여, 대형 사고인 **브레이크아웃(Breakout)**을 방지하고 슬래브(Slab)의 표면 품질을 안정화하는 기술을 다룹니다.

## 🎯 Mission
- **목표**: 브레이크아웃 징후 사전 감지율 100% 및 용강 온도 예측 오차(MAE) 3도 이내 관리.
- **ROI**: 사고 방지로 인한 설비 복구 비용 연간 수십억 원 절감 및 주조 속도(Casting Speed) 10% 최적화.
- **기술 스택**: ConvLSTM, Graph Neural Networks (GNN), Deep Regression.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Distribution): 몰드 수위 및 격자형 온도 센서 데이터](./Part_1_Data.md)**
2. **[Part 2. 모델(Heatmap): 시공간(Spatio-temporal) 특징을 추출하는 ConvLSTM](./Part_2_Model.md)**
3. **[Part 3. 학습(Dynamics): 정상 상태와 과도 상태(Transient) 동역학 학습](./Part_3_Train.md)**
4. **[Part 4. 평가(Index): 브레이크아웃 조기 경보 지수 및 성능 평가](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Control): 자율 레벨 제어 및 진동(Oscillation) 최적화](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 제강/연주 공정 기술 엔지니어](../../Job_guide/J02_Production_Technology.md)**
