# 👮 J08. 산업 안전 및 지능형 감시 가이드: 현장의 수호자

<p align="center">
  <img src="https://img.shields.io/badge/Job-Safety_Planning-red?style=flat-square" />
  <img src="https://img.shields.io/badge/Tech-Action_Recognition_/_PPE_Detection-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Platform-Edge_AI-green?style=flat-square" />
</p>

> **"눈보다 빠른 감지로 사고를 막고, 데이터로 노동자의 생명을 설계합니다."**
> 
> 산업 안전 AI 직무는 단순한 영상 기록을 넘어, 위험 상황을 실시간으로 포착하고 사고 발생 전 예방적 조치(Proactive Prevention)를 가능하게 하는 '지능형 관제 시스템(VAS)'의 핵심 엔진을 구축합니다.

---

## 1. 산업 배경 및 AI 전환 필요성
중대재해처벌법 강화와 ESG 경영의 확산으로 산업 현장의 '안전'은 기업의 생존과 직결되는 요소가 되었습니다. 수백 개의 CCTV를 인간 관제사가 24시간 감시하는 것은 불가능에 가깝습니다. 비전 AI를 통한 **자동화된 위험 감지**는 감시 사각지대를 없애고, 사고 발생 시 골든타이밍을 확보하는 유일한 해법입니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)
| 구분 | 내용 | 주요 기술/도구 |
|:---:|:---|:---|
| **역할** | 객체/행동 분석을 통한 실시간 위험 감지 | Vision AI Engineer |
| **인식** | 특수 객체 및 포즈 기반 위험 분석 | YOLOv8/9 Pose, Mediapipe |
| **시계열** | 프레임 간 변화를 통한 행동 인식 | SlowFast Networks, TimeSformer |
| **최적화** | 현장 장치(Edge) 내 실시간 추론 | OpenVINO, TensorRT, Edge TPU |

---

## 3. AI 도입 로드맵: 지능형 관제 시스템 파이프라인
```mermaid
graph TD
    A[CCTV Stream Ingest] --> B[Frame Preprocessing: SR/Denoise]
    B --> C[Object & Human Detection]
    C --> D{Context Analysis}
    D -->|State| E[PPE Compliance Check]
    D -->|Action| F[Fall/Danger Zone Tracking]
    E & F --> G[Threshold-based Trigger]
    G --> H[Real-time Alert & UI Dashboard]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: 대형 건설 기계 사각지대 지능형 보행자 감지
- **문제**: 굴삭기, 지게차 등 대형 장비의 사각지대에 보행자가 침입하여 발생하는 충돌 사고 빈번.
- **해결**: 장비 전후방에 장착된 초광각(Fisheye) 카메라 영상을 왜곡 보정 후 인체 검출 모델 적용.
- **성과**: 보행자 침입 시 0.2초 이내 운전석 시각/청각 알람 발송 및 사고율 98% 저감.

### CASE 2: 밀폐 공간 내 '쓰러짐(Fall)' 및 고립 감지
- **문제**: 가스 누출이나 질식 발생 시 작업자가 쓰러져도 즉각적인 인지가 어려워 대형 참사로 이어짐.
- **해결**: Keypoint Detection 기반의 Pose 추정 모델로 작업자의 각도와 움직임 패턴(Velocity) 분석.
- **성과**: 쓰러짐 발생 시 3초 이내 중앙 관제 시스템 자동 긴급 호출.

### CASE 3: 화학 공장 내 복합 PPE(안전 장구) 미착용 감지
- **문제**: 안전모뿐만 아니라 방독면, 내산 장갑 등 공정별 필수 장구류의 상시 착용 여부 확인 필요.
- **해결**: Global-Local Attention 기법을 활용하여 인체 근처의 소형 객체(장갑, 벨트 등) 인식력 강화.
- **성과**: 95% 이상의 복합 PPE 착용 검사 정확도 확보 및 현장 상시 계도 효과.

### CASE 4: 위험 구역 침입 및 비정상 행동(폭력, 주행) 감지
- **문제**: 제한 구역 내 무단 침입이나 현장 내 작업자 간의 다툼, 급격한 달리기 등 이상 징후 포착.
- **해결**: Zero-Shot Detection 및 이상치 탐지(Anomaly Detection)를 통한 비정형 위험 행동 분류.
- **성과**: 야간 및 주말 보안 관제 인건비 40% 절감 및 실시간 대응력 향상.

---

## 5. 성과 검증 지표 (KPI & Metrics)
| KPI | 측정 방식 | 목표 수치 |
|:---|:---|:---|
| **Sensitivity (Recall)** | 실제 위험 상황을 감지해낸 비율 | > 97% |
| **False Alarm Rate** | 비위험 상황에서의 오알람 횟수 | < 1회 / 1,000hr |
| **Alert Latency** | 이벤트 발생 ~ 관제사 통보 시간 | < 500ms |
| **Scalability**| 서버당 동시 분석 가능 채널 수 | > 16 Channels (FHD) |

---

## 6. 면접 대비 실전 Q&A
- **Q: 저화질 CCTV나 광량이 부족한 야간 환경에서 인식률을 어떻게 높입니까?**
- **Keywords**: Super-Resolution, Denoising, IR Enhancement
- **A**: **[01. 전처리 가이드](../01_Data_Preprocessing/04_02_Vision_Preprocessing_Advanced.md)**의 초해상도(SR) 기법으로 픽셀을 복원하거나, 적외선(IR) 영상을 가시광선처럼 변환하는 Generative 모델을 사용하여 도메인 갭을 줄입니다. 데이터 증강(Augmentation) 시 저조도 노이즈를 의도적으로 주입한 학습이 필수적입니다.

---

## 7. 추천 학습 경로 및 연동 가이드
- **비전 전처리**: [01_04. 비전 데이터 고급 전처리 및 해상도 복원](../01_Data_Preprocessing/04_02_Vision_Preprocessing_Advanced.md)
- **행동 인식 모델**: [C03. RNN/LSTM에서 트랜스포머 시공간 분석까지](../02_Deep_Learning_Models/Chapters/C03_RNN_LSTM_Deep_Dive.md)
- **시스템 최적화**: [04. 실시간 인퍼런스 및 Edge AI 구축 전략](../04_System_Architecture/01_Realtime_Inference_Strategy.md)

---

### 🌱 [실무자를 위한 30초 요약]
> 산업 안전 AI는 **"높은 성능"**보다 **"신뢰할 수 있는 알람"**이 핵심입니다. 너무 잦은 오알람은 현장의 모니터링 피로도를 높여 결국 시스템을 끄게 만듭니다. `Precision`과 `Recall` 사이의 최적 임계값(Threshold)을 현장 상황에 맞춰 동적으로 조정하는 능력이 실무의 정수입니다.

---
- **[메인 인덱스: Industry Job Map](../Industry_Map.md)**
- **[다음 직무: J09. 플랜트 운영 및 설비 관리](./J09_Plant_Operations.md)**
