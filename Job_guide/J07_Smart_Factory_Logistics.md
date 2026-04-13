# 🤖 J07. 스마트 팩토리 및 물류 로봇(AMR) 가이드: 지능형 물류의 뇌

<p align="center">
  <img src="https://img.shields.io/badge/Job-Robotics_Engineer-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Tech-SLAM_/_Reinforcement_Learning-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Standard-ROS2_/_VDA_5050-orange?style=flat-square" />
</p>

> **"지도를 스스로 그리고, 목적지까지 최적의 동선을 설계하는 지능형 모빌리티 전문가."**
>
> 스마트 팩토리의 혈관 역할을 하는 AMR 지능화 직무는 단순 주행을 넘어, 수천 대의 로봇이 엉키지 않는 군집 제어와 인간과 공존하는 고도의 안전성 확보를 목표로 합니다.

---

## 1. 산업 배경 및 AI 전환 필요성

글로벌 물류 시장은 '인력 중심'에서 'AI 기반 무인 자동화'로 패러다임이 이동하고 있습니다. 과거의 AGV(무인반송차)는 자석 레일을 따라서만 움직였으나, 현재의 **AMR(자율이동로봇)**은 AI를 통해 실시간으로 지도를 그리고 장애물을 피해 최적 경로를 개척합니다. 이는 물동량(Throughput) 개선과 운영 비용 절감의 핵심 동력입니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)

| 구분 | 내용 | 주요 기술/도구 |
|:---:|:---|:---|
| **역할** | 로봇 위치 추정 및 지능형 경로 계획 | Robotics & AI |
| **위치/지도** | 카메라/라이다 기반 실시간 지도 생성 | Visual SLAM, LiDAR SLAM |
| **의사결정** | 동적 장애물 회피 및 다수 로봇 제어 | MARL (Multi-Agent RL) |
| **플랫폼** | 로봇 제어 미들웨어 및 시뮬레이션 | ROS2, NVIDIA Isaac Sim |

---

## 3. AI 도입 로드맵: AMR 자율 주행 아키텍처

```mermaid
graph TD
    A[Environment Sensing] --> B[Visual/Lidar Mapping]
    B --> C[Localization: Particle Filter/EKF]
    C --> D{Path Planning}
    D -->|Global| E[A* / Dijkstra / RRT*]
    D -->|Local| F[DWA / TEB Local Planner]
    E & F --> G[Motion Control: PID/MPC]
    G --> H[Digital Twin Sync]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: 군집 주행(Fleet) 물동량 최적화 (Amazon Style)

- **문제**: 수천 대의 로봇이 좁은 병목 구간(Bottleneck)에서 동선이 꼬여 물류 처리 속도 저하.
- **해결**: 중앙 관제 시스템과 로봇 간의 분산 강화학습(MARL)을 통한 선행 대기 및 우회 로직 구현.
- **성과**: 시간당 물동량 처리량(Throughput) 25% 향상.

### CASE 2: 반도체 웨이퍼 반송을 위한 정밀 진동 제어

- **문제**: 극도로 예민한 나노 공정 부품 운반 시 급가속/급제동에 의한 파손 위험.
- **해결**: MPC(Model Predictive Control) 기반의 부드러운 가감속 프로파일 설계 및 진동 감쇄 제어.
- **성과**: 운송 중 파손율(Defect Rate) 0.01% 이하로 관리.

### CASE 3: 인간-로봇 협업 공간의 Dynamic Safety Zone

- **문제**: 작업자와 로봇이 섞인 공간에서 고정된 안전 반경 설정 시 작업 효율성 극대화 불가능.
- **해결**: Semantic Segmentation으로 작업자의 작업 반격과 보행 경로를 예측하여 안전 영역을 동적으로 가변.
- **성과**: 로봇의 불필요한 일시정지(Safety Stop) 빈도 50% 감소.

### CASE 4: 데이터 기반 로봇 고장 예지 및 예방 정비 (PdM)

- **문제**: 갑작스러운 로봇 고장으로 물류 라인 전체가 멈추는 다운타임 발생.
- **해결**: 구동 모터의 전류 데이터 및 휠 슬립(Slip) 데이터를 LSTM으로 분석하여 부품 교체 시기 예측.
- **성과**: 돌발 정지 사고 80% 예방 및 유지보수 비용 30% 절감.

---

## 5. 성과 검증 지표 (KPI & Metrics)

| KPI | 측정 방식 | 목표 수치 |
|:---|:---|:---|
| **Pose Accuracy** | 맵상 좌표와 물리적 좌표 오차 | < 2cm |
| **Mission Success**| 장애물 우회 및 목적지 도달 성공률 | > 99.99% |
| **Recovery Time** | 로봇 고립(Deadlock) 시 자율 복구 시간 | < 10sec |
| **Battery Life** | 최적 경로 선택을 통한 전력 효율 향상 | > 15% |

---

## 6. 면접 대비 실전 Q&A

- **Q: Global Planning과 Local Planning의 차이는 무엇이며, 장애물 회피 시 어떤 것이 우선인가요?**
- **Keywords**: Static vs Dynamic, Static Obstacles, Immediate Reaction
- **A**: Global Planning은 지도를 기반으로 목적지까지의 큰 줄기(Static Path)를 그리며, Local Planning은 주행 중 실시간으로 나타난 동적 장애물을 회피(Immediate Reaction)하기 위해 경로를 수정합니다. 안전을 위해 **Local Planning**의 회피 로직이 즉각적으로 제어권에 개입해야 합니다.

---

## 7. 추천 학습 경로 및 연동 가이드

- **심화 모델**: [C14. 심층 강화학습(DRL) 물류 최적화](../02_Deep_Learning_Models/Chapters/C14_Deep_Reinforcement_Learning_Deep_Dive.md)
- **성능 최적화**: [04. Edge AI 및 양자화 전략](../04_System_Architecture/01_Realtime_Inference_Strategy.md)
- **데이터 분석**: [V1. 포인트 클라우드 전처리 및 필터링](../01_Data_Preprocessing/V1_Point_Cloud_Processing.md)

---

### 🌱 [실무자를 위한 30초 요약]
>
> 물류 로봇은 '잘 달리는 것'보다 **'잘 찾는 것(Localization)'**과 **'잘 피하는 것(Planning)'**의 조화가 중요합니다. ROS2 환경에서의 통신 지연(Latency)은 곧 충돌이므로, 모델 경량화와 함께 `DDS` 통신 튜닝 능력을 갖추는 것이 실무 경쟁력입니다.

---

- **[메인 인덱스: Industry Job Map](../Industry_Map.md)**
- **[다음 직무: J08. 산업 안전 AI 전문가](./J08_Industrial_Safety.md)**
