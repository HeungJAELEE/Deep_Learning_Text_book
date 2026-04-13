# Case 1.1: 대형 모터 및 쿨링팬의 진동 기반 예지보전
> **"모터의 작은 떨림 속에서 0%의 다운타임을 설계합니다."**

본 사례연구는 산업 현장의 심장부인 '대형 모터' 및 '쿨러'의 베어링 마모와 샤프트 불정렬을 AI로 조기 탐지하는 과정을 다룹니다.

## 🎯 Mission
- **목표**: 베어링 고장 발생 최소 72시간 전 이상 징후 포착.
- **ROI**: 연간 약 3.2억 원 규모의 돌발 정지 피해 예방.
- **기술 스택**: Python, TensorFlow, LSTM-Autoencoder, Scipy (FFT).

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Vibration): 시간에서 주파수로](./Part_1_Data.md)**
2. **[Part 2. 모델(LSTM-AE): 정상의 궤적을 학습하다](./Part_2_Model.md)**
3. **[Part 3. 학습(Training): 이상 임계치(Threshold)의 설정](./Part_3_Train.md)**
4. **[Part 4. 평가(Eval): 예측이 아닌 '이상'을 진단하다](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Advanced): 엣지 디바이스 배포 전략](./Part_5_Advanced.md)**
