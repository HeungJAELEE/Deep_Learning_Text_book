# Case 1.5: 3D 프린팅 열변형 예측 및 보정 (PINN)
> **"물리 법칙을 아는 AI가 제조의 한계를 넘습니다. 시뮬레이션 시간을 수십 시간에서 수 분으로 단축합니다."**

본 사례연구는 금속 및 고분자 3D 프린팅 공정 중 발생하는 **열변형(Heat Deformation)**과 **잔류 응력(Residual Stress)**을 예측하기 위해 **물리 정보를 결합한 신경망(Physics-Informed Neural Networks, PINN)**을 도입한 실무 사례를 다룬다.

## 🎯 Mission
- **목표**: 적층 제조 과정에서 제품이 휘거나 뒤틀리는 열변형 현상을 0.1mm 이내의 오차로 예측하고, 이를 사전에 보정(Compensation).
- **ROI**: 시제품 제작 실패율 30% 감소 및 CAE(Computer-Aided Engineering) 해석 시간 90% 단축.
- **기술 스택**: Physics-Informed Neural Networks (PINNs), PDE (Partial Differential Equations), Heat Equation, Navier-Stokes, PyTorch/TensorFlow.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Voxel): 적층 경로 및 3차원 형상 데이터의 특징](./Part_1_Data.md)**
2. **[Part 2. 모델(PINN): 신경망에 물리 방정식(PDE)을 녹여내는 원리](./Part_2_Model.md)**
3. **[Part 3. 학습(Loss): 데이터 손실과 물리 손실의 하이브리드 최적화](./Part_3_Train.md)**
4. **[Part 4. 평가(FEM): 유한요소해석(FEM) 결과와의 정합성 검증](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Real-time): 실시간 프린팅 경로 최적화 및 변형 보정](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 소재 R&D 연구원](../../Job_guide/J01_Research_Development_R&D.md)**
