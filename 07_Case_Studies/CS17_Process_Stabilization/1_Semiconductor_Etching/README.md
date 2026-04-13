# Case 2.1: 식각 공정 플라즈마 가상 계측 (Virtual Metrology)
> **"보이지 않는 플라즈마의 파동을 데이터로 읽어, 나노 단위의 식각 깊이를 예측합니다."**

본 사례연구는 반도체 제조의 핵심인 식각(Etching) 공정에서 설비 센서 데이터를 활용하여 실제 계측 없이도 결과값을 실시간으로 예측하는 **가상 계측(Virtual Metrology)** 기술을 다룹니다.

## 🎯 Mission
- **목표**: 식각 두께(CD/Depth) 예측 오차 0.5nm 이하 달성.
- **ROI**: 계측 병목 해소로 리드타임 15% 단축 및 값비싼 물리 계측 장비 의존도 감소.
- **기술 스택**: Transformer (Encoder-only), Robust Scaler, 1D-CNN.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Sensor): 플라즈마 RF 파형과 센서 로그](./Part_1_Data.md)**
2. **[Part 2. 모델(Transformer): 다변량 시계열의 맥락 이해](./Part_2_Model.md)**
3. **[Part 3. 학습(Calibration): 설비 간 편차(Chamber mismatch) 보정](./Part_3_Train.md)**
4. **[Part 4. 평가(Metrology): 계측 데이터와의 상관관계 분석](./Part_4_Eval.md)**
5. **[Part 5. 고도화(FDC): 이상 탐지 및 분류 시스템(Fault Detection)](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 공정 기술/소자 전문가](../../Job_guide/J02_Production_Technology.md)**
