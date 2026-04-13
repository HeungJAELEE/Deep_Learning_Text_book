# Case 2.4: 플라스틱 사출 성형 압력 파형 분석 (Pressure Profile)
> **"금형 내부의 압력 변화 곡선은 제품의 품질을 결정하는 '심전도'와 같습니다. 보이지 않는 데이터를 읽어 불량을 사전에 차단합니다."**

본 사례연구는 자동차 부품 및 전자가전 외관재 생산의 핵심인 **사출 성형(Injection Molding)** 공정에서 금형 내부의 압력(Cavity Pressure)과 온도 변화 파형을 AI로 분석하여 제품의 치수 및 외관 불량을 실시간으로 탐지하는 기술을 다룹니다.

## 🎯 Mission
- **목표**: 플래시(Flash) 및 미충전(Short-shot) 불량 검출 정확도 99% 달성.
- **ROI**: 전수 검사 비용 50% 절감 및 금형 파손 방지로 인한 설비 가동률(OEE) 15% 향상.
- **기술 스택**: functional Data Analysis (FDA), 1D-CNN, Dynamic Time Warping (DTW).

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Curve): Cavity 압력 파형 및 센서 사이클 데이터](./Part_1_Data.md)**
2. **[Part 2. 모델(Morphology): 파형의 형태적 특징을 추출하는 딥러닝 모델](./Part_2_Model.md)**
3. **[Part 3. 학습(Consistency): 배치 간 원재료 점도 변화와 환경 변수 보정](./Part_3_Train.md)**
4. **[Part 4. 평가(Sensitivity): 불량 오검출률(FAR) 및 품질 감도 분석](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Efficiency): 금형 수명 예지 및 자율 공정 제어](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 자동차 부품/정밀 제조 기술 엔지니어](../../Job_guide/J02_Production_Technology.md)**
