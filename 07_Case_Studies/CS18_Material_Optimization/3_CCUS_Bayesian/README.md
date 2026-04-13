# Case 1.3: CCUS용 고효율 촉매 반응 조건 최적화 (Bayesian)
> **"최소한의 실험으로 최대의 수율을 찾아냅니다. 데이터가 부족한 화학 공정의 불확실성을 정보로 바꿉니다."**

본 사례연구는 탄소 포집 및 활용(CCUS) 기술의 핵심인 **촉매 반응 효율**을 극대화하기 위해 베이지안 최적화(Bayesian Optimization)를 도입한 실무 사례를 다룬다.

## 🎯 Mission
- **목표**: $CO_2$를 유용한 화학물질로 전환하는 반응 공정에서 수율(Yield)을 90% 이상으로 끌어올리는 최적 온도, 압력, 촉매 농도 조합 탐색.
- **ROI**: 기존 'Grid Search' 방식 대비 실험 횟수 80% 절감 및 연구 비용 약 5억 원 절약.
- **기술 스택**: Bayesian Optimization (BO), Gaussian Process (GP), Acquisition Function (Expected Improvement), Scikit-Optimize.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Experiment): 고비용 저수량 실험 데이터의 한계](./Part_1_Data.md)**
2. **[Part 2. 모델(GP): 공정 반응 곡선을 예측하는 가우스 과정 회귀](./Part_2_Model.md)**
3. **[Part 3. 학습(Acquisition): 탐색(Exploration)과 활용(Exploitation)의 균형](./Part_3_Train.md)**
4. **[Part 4. 평가(Regret): 최적점에 도달하는 속도 및 후회(Regret) 지표](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Real-time BO): 실시간 공정 제어와 연동된 다변수 최적화](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 소재 R&D 연구원](../../Job_guide/J01_Research_Development_R&D.md)**
