# ⚠️ J06. ADAS 신뢰성 및 기능 안전 가이드: AI의 방패 설계

<p align="center">
  <img src="https://img.shields.io/badge/Job-Safety_Engineering-red?style=flat-square" />
  <img src="https://img.shields.io/badge/Standard-ISO_26262_/_SOTIF-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/Test-HILS_/_SILS-blue?style=flat-square" />
</p>

> **"AI의 실수를 방어하고, 생명을 지키는 최후의 보루를 설계합니다."**
>
> ADAS(첨단 운전자 보조 시스템) 직무에서는 기능의 '성능'보다 **'신뢰성(Reliability)'**과 **'기능 안전(Functional Safety)'**이 최우선입니다. 시스템의 한계를 명확히 정의하고, 고장 시에도 안전한 상태(Safe State)를 유지하는 것이 핵심입니다.

---

## 1. 산업 배경 및 AI 전환 필요성

자율주행 레벨 3(상시 자동화) 이상의 시대를 열기 위해서는 AI 모델의 '평균 성능'이 아닌 **'최악의 상황에서의 안전성'** 증명이 필수입니다. 소프트웨어 오류나 센서 고장이 인명 사고로 직결되는 도메인 특성상, 정통 자동차 공학의 `V-Model` 프로세스와 AI의 불확실성을 결합하는 안전 엔지니어링의 중요성이 커지고 있습니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)

| 구분 | 내용 | 주요 기술/도구 |
|:---:|:---|:---|
| **역할** | 시스템 고장 분석 및 안전 무결성 검증 | Safety Specialist |
| **분석** | 위험원 분석 및 리스크 평가 | HARA, FMEA, FTA |
| **검증** | 하드웨어/소프트웨어 통합 시뮬레이션 | HILS(dSPACE), SILS |
| **AI안전** | 추론 결과의 신뢰도 수치화 | Uncertainty Estimation, Dropout |

---

## 3. AI 도입 로드맵: 신뢰성 검증 V-Model

```mermaid
graph LR
    A[Safety Requirements] --> B[SILS: Virtual Test]
    B --> C[HILS: Real-time Integration]
    C --> D[Vehicle-in-the-Loop]
    D --> E[Real-road Validation]
    E --> F[Continuous Safety Monitoring]
    
    subgraph "Verification Loop"
    B
    C
    D
    end
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: AEB(비상 제동) 시스템 시뮬레이션 가속 검증

- **문제**: 실차 테스트만으로는 갑자기 튀어나오는 보행자 등 10만 개 이상의 엣지 케이스 검증 불가.
- **해결**: Carla/IPG CarMaker 기반의 SILS 환경에서 몬테카를로 시뮬레이션 수행.
- **성과**: 99.999%의 충돌 회피 성공률 입증 및 TTC(Time to Collision) 민감도 분석 완료.

### CASE 2: 센서 오염(Mud/Flare) 상황의 SOTIF 대응

- **문제**: 라이다나 카메라 렌즈 오염 시 성능 저하를 시스템이 '인지'하지 못하는 문제(SOTIF 취약점).
- **해결**: 이미지 품질 평가(IQA) 알고리즘을 통한 센서 성능 동적 모니터링 및 성능 저하 시 경고 로직 구현.
- **성과**: 오염 발생 0.5초 이내 인지 성능 저하 감지 및 안전 모드 전환 성공.

### CASE 3: 고장 주입(Fault Injection)을 통한 Fail-Safe 검증

- **문제**: 통신 순환 중복 검사(CRC) 오류나 메모리 비트 반전 발생 시 시스템 거동 불분명.
- **해결**: HILS 장비를 이용해 의도적으로 CAN 메시지 오류를 주입하여 감지 및 방어 로직 검증.
- **성과**: ASIL-D 등급 요구사항에 부합하는 리던던시(Redundancy) 제어 로직 확보.

### CASE 4: AI 불확실성 기반 제어권 전환(Handover) 로직

- **문제**: AI 모델이 낮은 확신도로 판단을 내릴 때 강제로 제어를 지속하여 사고 발생.
- **해결**: Bayesian Neural Network 기법으로 추론 마다 'Uncertainty' 점수를 산출.
- **성과**: 불확실성 임계치 초과 시 즉시 운전자 알람 및 비상 갓길 정차 모드 트리거.

---

## 5. 성과 검증 지표 (KPI & Metrics)

| KPI | 측정 방식 | 목표 수치 |
|:---|:---|:---|
| **FPR (False Positive)** | 비위험 상황에서 제동 개입 확률 | < 0.1 / 10,000 km |
| **Safety Coverage** | 시나리오 베이스 테스트 커버리지 | > 98% |
| **ASIL Compliance** | 국제 안전 표준 기술 심사 통과 여부 | 100% Pass |
| **Fault Detection Time** | 고장 발생 후 감지 및 조치 시간 | < 100ms |

---

## 6. 면접 대비 실전 Q&A

- **Q: Fail-Safe와 Fail-Operational의 차이점은 무엇인가요?**
- **Keywords**: Stop logic, Redundancy, Availability
- **A**: **Fail-Safe**는 고장 시 시스템을 바로 멈추거나 안전한 상태로 만드는 것이며, **Fail-Operational**은 고장 후에도 최소한의 기능을 유지하며 주행을 지속하는 것입니다. 레벨 4 자율주행에서는 리던던시 설계가 포함된 Fail-Operational이 필수적입니다.

---

## 7. 추천 학습 경로 및 연동 가이드

- **품질 표준**: [03. 평가 백과사전: AI 국제 규제 및 표준](../03_Model_Evaluation/07_AI_International_Standards_and_Regulations.md)
- **아키텍처**: [04. 실시간 추론 시스템 가이드](../04_System_Architecture/01_Realtime_Inference_Strategy.md)
- **평가 기법**: [E1. 강건성 및 불확실성 측정](../03_Model_Evaluation/E1_Robustness_and_Uncertainty.md)

---

### 🌱 [실무자를 위한 30초 요약]
>
> ADAS 신뢰성 직무는 **"성능을 높이는 법"**이 아니라 **"실패를 다루는 법"**을 설계하는 과정입니다. ISO 26262가 하드웨어 고장에 집중한다면, **ISO 21448(SOTIF)**는 AI 알고리즘의 한계를 다룹니다. 면접 시 이 두 표준의 차이를 명확히 구분하여 답변하는 것이 가장 강력한 합격 포인트입니다.

---

- **[메인 인덱스: Industry Job Map](../Industry_Map.md)**
- **[다음 직무: J07. 위성/항공 이미지 분석 전문가](./J07_Satellite_Imaging.md)**
