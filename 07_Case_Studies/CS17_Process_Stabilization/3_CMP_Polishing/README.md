# Case 2.3: CMP 공정 실시간 종점 검출 (End-point Detection)
> **"나노 단위의 박막 연마 상태를 모터 전류의 미세한 떨림으로 읽어내어, 최적의 정지 시점을 결정합니다."**

본 사례연구는 반도체 제조 공정 중 웨이퍼 표면을 평탄화하는 **CMP(Chemical Mechanical Polishing)** 공정에서 연마 대상 박막이 모두 제거된 시점(End-point)을 데이터로 정밀하게 포착하는 기술을 다룹니다.

## 🎯 Mission
- **목표**: 박막 연마 종점 검출 오차 0.2초 이내 달성 (Over-polishing 방지).
- **ROI**: 웨이퍼 스크랩(Scrap) 발생률 10% 감소 및 연마 패드 교체 주기 최적화.
- **기술 스택**: Bayesian Change-point Detection (BCPD), Wavelet Denoising, LSTM.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Signal): Spindle 모터 전류 및 마찰 계수 데이터](./Part_1_Data.md)**
2. **[Part 2. 모델(Statistics): 변화점 탐지(CPD) 기술의 원리와 적용](./Part_2_Model.md)**
3. **[Part 3. 학습(Robustness): 신호 노이즈 제거 및 데이터 정규화](./Part_3_Train.md)**
4. **[Part 4. 평가(Sensitivity): 검출 지연 시간 및 예측 정확도 분석](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Efficiency): 연마 패드 수명 예측 및 슬러리 관리](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 반도체 공정/설비 엔지니어](../../Job_guide/J02_Production_Technology.md)**
