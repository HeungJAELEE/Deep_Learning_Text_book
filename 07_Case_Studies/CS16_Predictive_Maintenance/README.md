# CS16: 제조 및 설비 예지보전 (Predictive Maintenance)

> **"설비의 상태를 데이터로 읽고, 고장이 발생하기 전 골든타임을 확보합니다."**

이 섹션에서는 다양한 산업 현장의 핵심 설비들을 딥러닝으로 상시 모니터링하고, 이상 징후를 조기에 탐지하는 실전 사례들을 심층 분석합니다.

---

## 🏗️ 5대 핵심 설비 사례 연구 (Detailed Case Studies)

각 사례는 **[데이터 전처리 → 모델 설계 → 학습 전략 → 평가 및 시각화 → 현장 고도화]**의 5단계 정밀 공정으로 구성되어 있습니다.

### 1. [대형 모터 (Large Motor) - 진동 분석](./1_Large_Motor/README.md)
- **핵심**: LSTM-Autoencoder를 활용한 정상 패턴 학습 및 비정상 진동 탐지.

### 2. [유압 펌프 (Hydraulic Pump) - 압력 분석](./2_Hydraulic_Pump/README.md)
- **핵심**: 파형의 스펙트로그램 변환 및 CNN 기반 캐비테이션/마모 정밀 분류.

### 3. [에어 컴프레서 (Air Compressor) - 음향 분석](./3_Air_Compressor/README.md)
- **핵심**: CRNN 모델 기반의 배경 소음 overlay 및 공기 누설 음향 이벤트 탐지(SED).

### 4. [ESS 배터리 (ESS Battery) - SOH 예측](./4_ESS_Battery/README.md)
- **핵심**: TFT(Temporal Fusion Transformer) 기반 사이클 단위 배터리 잔존 수명(RUL) 예측.

### 5. [산업용 로봇 (Industrial Robot) - 관절 부하](./5_Industrial_Robot/README.md)
- **핵심**: TCN 모델 및 대조 학습(Contrastive Learning)을 통한 감속기 마찰 변화 진단.

---

## 🛠️ 공통 기술 스택 (Global Tech Stack)
- **Time-Series Models**: LSTM, GRU, TCN, Transformers(TFT).
- **Signal Processing**: FFT, STFT, Mel-Spectrogram, Wavelet Transform.
- **Anomaly Detection**: Autoencoders, Isolation Forest, GMM, Triplet Loss.

## 🎓 Career Impact
이 사례들을 마스터하면 **스마트 팩토리**, **에너지 에너지 관리(EMS)**, **로보틱스** 분야의 예지보전 전문 엔지니어 및 데이터 사이언티스트로서의 핵심 역량을 증명할 수 있습니다.

---
- **[💼 직무 가이드: 설비 보전 전문가](../../Job_guide/J04_Maintenance_Reliability.md)**
- **[⬅️ 사례연구 메인으로 돌아가기](../README.md)**
