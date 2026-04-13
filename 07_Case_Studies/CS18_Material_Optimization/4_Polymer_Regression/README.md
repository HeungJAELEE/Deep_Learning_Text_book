# Case 1.4: 고분자 분자량 분포(MWD) 곡선 예측 (Deep Regression)
> **"단일 숫자가 아닌, 소재의 정체성을 담은 '곡선' 전체를 예측합니다. 품질 분석 시간을 2시간에서 1초로 단축합니다."**

본 사례연구는 고분자(Polymer) 제품의 물성을 결정하는 핵심 지표인 **분자량 분포(Molecular Weight Distribution, MWD)** 곡선을 공정 데이터를 기반으로 실시간 예측하는 딥러닝 회귀 모델을 다룬다.

## 🎯 Mission
- **목표**: 고분자 중합 과정에서의 온도, 압력, 유량 데이터를 입력받아 GPC(Gel Permeation Chromatography) 측정 결과인 MWD 곡선을 95% 이상의 정확도로 예측.
- **ROI**: 고가의 분석 장비 사용 횟수 절감 및 실시간 품질 모니터링을 통한 불량률 15% 감소.
- **기술 스택**: 1D-CNN, ResNet, Softmax-based Distribution Regression, Kullback-Leibler Divergence.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(MWD): 수치 벡터로 표현된 품질 곡선 데이터](./Part_1_Data.md)**
2. **[Part 2. 모델(1D-CNN): 곡선 패턴 추출을 위한 1차원 컨볼루션 레이어](./Part_2_Model.md)**
3. **[Part 3. 학습(Loss): 분포 형태를 보존하는 특수 손실 함수 설계](./Part_3_Train.md)**
4. **[Part 4. 평가(R2/KL): 곡선 간의 유사성 및 면적 오차 평가](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Real-time): 공정 제어 시스템(DCS)과의 실시간 연동](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 소재 R&D 연구원](../../Job_guide/J01_Research_Development_R&D.md)**
