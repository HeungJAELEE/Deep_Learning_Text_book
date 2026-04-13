# 🛠️ J04. 설비 보전 및 예지 보전(PdM) 가이드

<p align="center">
  <img src="https://img.shields.io/badge/Job-Maintenance_Engineer-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Tech-PdM_/_RUL_Prediction-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Goal-Zero_Downtime-red?style=for-the-badge" />
</p>

> **"무음 속의 이상 징후를 듣고, 멈추지 않는 생산 라인을 수호합니다."**
>
> 설비 보전 직무는 사후 대응(Reactive)이나 정기 보전(Preventive)의 한계를 넘어, 설비의 상태를 실시간으로 진단하고 고장 시점(RUL)을 예측하여 비계획 정지(Unplanned Downtime)를 제로화하는 **'예지 보전(Predictive Maintenance)'**의 마스터 역할을 수행합니다. 데이터 기반의 의사결정으로 공장의 심장을 멈추지 않게 합니다.

---

## 1. 산업 배경 및 AI 전환의 필연성

글로벌 경쟁이 심화되는 제조 현장에서 설비의 중단은 곧 천문학적인 손실을 의미합니다.

- **다운타임 손실**: 대규모 공정(반도체, 제강 등)의 경우 설비 중단 1분당 수억 원의 기회비용 발생.
- **보전 비용 효율화**: 멀쩡한 부품을 정기적으로 교체하는 과잉 보전을 줄여 유지보수 비용 최적화 필요.
- **숙련공 부족**: 설비의 '소리'와 '진동'만으로 고장을 맞추던 베테랑 기술자들의 은퇴로 인한 기술 공백 발생.

AI 전환은 **'24/7 무인 모니터링'**과 **'잔여 수명(RUL) 예측'**을 통해 인간의 감각을 넘어서는 정밀 진단을 실현합니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)

| 구분 | 내용 | 관련 기술 |
|:---:|:---|:---|
| **역할** | 설비 건전성 모니터링 및 고장 시점 예보 | Anomaly Detection, RUL Prediction |
| **모델** | 시계열 특징 추출 및 상태 천이 학습 | **LSTM/GRU**, Autoencoder, Transformer |
| **DATA** | 진동, 전류, 온도, 음향, 압력 센서 데이터 | Time-series Sensors, Audio(WAV) |
| **출력** | 이상 점수(Anomaly Score), 잔여 수명(Day/Hour) | Probability, RUL Values, Health Index |

---

## 3. AI 도입 로드맵 (AI Roadmap)

```mermaid
graph TD
    A[설비 센서 데이터 실시간 스트리밍] --> B[특징 추출: FFT/Wavelet 변환]
    B --> C{이상 감지 단계}
    C -- 비정상 --> D[Classification: 고장 유형 분류]
    C -- 정상 --> E[Regression: RUL 잔여 수명 예측]
    D --> F[유지보수 티켓 자동 발행 및 부품 발주]
    E --> F
    F --> G[최적 보전 시점 스케줄링]
    G --> H[생산 가동률(OEE) 최적화]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: [회전체] 진동 및 전류 기반 베어링 결함 진단

* **배경**: 모터 베어링의 미세 균열은 육안 확인이 불가능하며, 파손 시 전체 공정 셧다운 초래.
- **AI 적용**: 가속도 센서의 진동 데이터에 FFT(Fast Fourier Transform)를 적용하여 주파수 도메인 특징을 추출, 1D-CNN 모델로 베어링 상태 분류.
- **수치 결과**: 고장 발생 7일 전 사전 알람 정확도 95% 달성, 긴급 수수 비용 60% 절감.

### CASE 2: [에너지/발전] 전력용 변압기 절연유 가스 분석 (DGA)

* **배경**: 변압기 내부 이상 시 절연유 내 특정 가스(H2, C2H2 등) 농도가 변하나, 기존 수치 기준은 오보가 잦음.
- **AI 적용**: 랜덤 포레스트와 LSTM-AE를 결합하여 가스 농도의 시계열 변화 패턴을 학습, 복합 고장 징후 탐색.
- **수치 결과**: 대규모 정전 사고 예방(연간 3건 차단), 변압기 수명 5년 연장 효과.

### CASE 3: [배터리] ESS/BMS 건전성 상태(SOH) 및 화재 예지

* **배경**: 배터리 셀의 미세한 전압 불균형이나 온도 상승은 폭발 사고로 이어질 수 있음.
- **AI 적용**: 충방전 사이클 데이터를 기반으로 배터리 열화 수준(SOH)을 예측하고, 열폭주 징후를 탐지하는 딥러닝 알고리즘 탑재.
- **수치 결과**: 화재 위험 사전 감지 성공률 99%, 배터리 교체 비용 20% 최적화.

### CASE 4: [반도체] 로봇 팔 관절부 모터 토크 이상 탐지

* **배경**: 클린룸 내부 이송 로봇의 관절 마모는 웨이퍼 파손의 주범이나 정기 점검만으로는 한계가 있음.
- **AI 적용**: 서보 모터의 토크(Torque)와 엔코더 값을 입력받아 정상 범위를 벗어나는 미세 진동을 트랜스포머(Transformer) 모델로 실시간 감시.
- **수치 결과**: 파티클 발생 원인 제거, 웨이퍼 스크랩 비용 분기당 5억 절감.

---

## 5. 성과 검증 지표 (KPI & Metrics)

| KPI | 영문 명칭 | 정의 및 산식 | 목표치 |
|:---|:---|:---|:---:|
| **가동 시간 증가** | MTBF Increase | 평균 고장 간격(Mean Time Between Failures) 증가율 | > 30% |
| **비계획 정지 감소** | Unplanned Down-time | 사고로 인한 라인 정지 시간의 감소 폭 | < 1Hr/year |
| **RUL 예측 오차** | RMSE of RUL | 실제 고장 시점 대비 예측 시점의 오차 (Days) | < 3 Days |
| **TCO 절감액** | Maintenance Cost | (과잉 보전 비용 + 사고 처리 비용)의 절감액 | > 15% |

---

## 6. 면접 대비 Q&A

**Q1. 설비 데이터는 정상 상태가 대부분이고 고장 데이터는 매우 희귀한데, 어떻게 학습시키나요?**

- **Keywords**: Semi-supervised Learning, Autoencoder, Reconstruction Error.
- **Answer**: 정상 데이터만을 사용하여 **오토인코더(Autoencoder)**를 학습시킵니다. 모델이 정상 데이터의 특징을 압축하고 복원하는 법을 배우고 나면, 고장이 발생했을 때 '복원 오차(Reconstruction Error)'가 크게 발생합니다. 이 오차 점수를 기준으로 이상 유무를 판단하는 준지도 학습 방식을 주로 사용합니다.

**Q2. 센서 데이터에 노이즈가 심해 고장이 아닌데 알람이 울리는(False Alarm) 경우는 어떻게 해결합니까?**

- **Keywords**: Moving Average, Threshold Tuning, Feature Selection.
- **Answer**: 단일 시점의 알람이 아닌, 일정 시간 동안 이상 점수가 지속적으로 임계치를 넘을 때만 알람을 울리는 'Time-window' 필터링을 적용합니다. 또한, FFT 등 주파수 변환을 통해 기계 소음 등의 저주파 노이즈를 필터링하고 고유의 고장 주파수 대역에 집중하여 정밀도를 높입니다.

---

## 7. 추천 학습 경로 (Recommended Paths)

- **시계열 모델 심화**: [C03. RNN & LSTM 기반 시계열 데이터 가이드](../02_Deep_Learning_Models/Chapters/C03_RNN_LSTM_Deep_Dive.md)
- **최신 어텐션 모델**: [C10. Transformer 기반 산업 데이터 분석](../02_Deep_Learning_Models/Chapters/C10_Transformer_Anatomy.md)
- **데이터 전처리**: [진동 및 음향 데이터의 FFT 변환과 필터링 기법](../../01_Data_Preprocessing/05_Industrial_Sensor_Refinement.md)

---

### 🌱 실무자 30초 요약
>
> 예지 보전 AI의 핵심은 **'조기 경보(Early Warning)'**입니다. 100% 정확한 고장 시점을 맞추는 것보다, 적어도 **부품 발주와 정비 인력이 수급될 시간**을 벌어주는 것이 현장에서는 더 가치 있습니다. 모델의 성능(Accuracy)보다 현장의 대응 시간(Lead Time)에 집중하세요.

---

- [💼 가이드 메인으로 돌아가기](../README.md)
- [🗺️ 산업별 AI 전지적 시점 (Mindmap)](../Industry_Map.md)
