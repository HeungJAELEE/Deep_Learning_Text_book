# 🛣️ J13. 스마트 시티 및 C-ITS 인프라 가이드: 지능형 도시의 신경망 설계자

<p align="center">
  <img src="https://img.shields.io/badge/Job-Infrastructure_Planner-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Tech-Traffic_Optimization_/_Edge_AI-red?style=flat-square" />
  <img src="https://img.shields.io/badge/Platform-C--ITS_/_V2X-orange?style=flat-square" />
</p>

> **"도시의 혈관을 흐르게 하고, 데이터의 흐름으로 사고 없는 내일을 설계합니다."**
> 
> 스마트 시티 및 교통 인프라 직무에서는 도시 전체의 유동 인구와 차량 흐름을 데이터로 관리합니다. C-ITS(차세대 지능형 교통 시스템)를 통해 도로 위의 모든 요소가 대화(V2X)하며, AI가 정체를 사전에 예측하고 신호 주기를 최적화하는 '자율주행 도시'의 인프라를 구축합니다.

---

## 1. 도시 인프라 데이터의 공간적 복잡성
현대 도시의 데이터는 수천 개의 CCTV, 루프 검지기, LiDAR 센서로부터 시시각각 쏟아집니다. 이 데이터들은 단순한 수치가 아니라 도로망이라는 '그래프(Graph)' 구조 위에서 서로 유기적으로 연결되어 있습니다. 특정 교차로의 정체는 인접 도로에 즉각적인 영향을 미치기 때문에, AI 모델은 시간적 변화와 지리적 관계를 동시에 파악하는 시공간(Spatio-Temporal) 분석 능력이 필수적입니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)
| 구분 | 내용 | 주요 기술/도구 |
|:---:|:---|:---|
| **역할** | 인프라 기획 및 시공간 데이터 분석 | Infrastructure Data Scientist |
| **모델** | 시공간 그래프 신경망 및 비전 모델 | ST-GCN, T-GCN, YOLOv10 (Edge), GNN |
| **데이터** | 교통량, 사고 이력, V2X 메시지, 유동인구 | ITS Data, BSM(Basic Safety Message), LiDAR |
| **인프라** | 엣지 컴퓨팅 및 실시간 V2I 통신 | Edge Computing, MQTT, ONNX, C-ITS 5.9GHz |

---

## 3. AI 도입 로드맵: 스마트 시티 지능화 파이프라인
```mermaid
graph TD
    A[Roadside Sensors: CCTV/LiDAR] --> B[Edge AI: Individual Object Analysis]
    B --> C[V2I Communication: Edge-to-Infra]
    C --> D{Traffic Control Center}
    D -->|Prediction| E[ST-GCN: Future Fluctuation Forecast]
    D -->|Optimization| F[RL-based Signal Control]
    E & F --> G[Integrated City Dashboard]
    G --> H[End-user: Vehicle Navigation & Safety Warning]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: ST-GCN 기반 도심 교통 혼잡 선제적 대응
- **문제**: 특정 구간 정체 발생 후 신호를 조정하는 사후 대응 방식으로는 연쇄 정체(Gridlock) 차단에 한계.
- **해결**: 도로망을 노드와 엣지로 정의한 **ST-GCN** 모델을 사용하여, 현재 교통 패턴을 기반으로 15분 뒤의 정체 가능성을 90% 이상의 정확도로 예측.
- **성과**: 도심 피크 시간대 평균 통행 속도 18% 향상 및 병목 현상 사전 방지.

### CASE 2: 엣지 컴퓨팅 기반 보행자 돌발 상황 긴급 알림
- **문제**: 초저지연이 생명인 사고 예방 서비스에서 모든 영상을 중앙 서버로 보내 처리할 경우 통신 지연으로 골든타임 상실.
- **해결**: CCTV 하단에 **Edge AI** 장비를 설치하여 무단 횡단이나 낙하물을 현장에서 즉시 탐지하고, V2X 통신으로 주변 차량에 0.1초 이내 경고 송출.
- **성과**: 교차로 내 보행자 사고 발생 건수 40% 감소.

### CASE 3: 긴급 차량 우선 신호(Preemption) 시스템 최적화
- **문제**: 구급차 이동 경로의 신호를 강제로 열 때, 주변 도로에 미치는 극심한 정체 부작용 발생.
- **해결**: 구급차의 실시간 GPS와 AI 교통량 예측 모델을 결합하여, 골든타임을 확보하면서도 주변 정체를 최소화하는 '가변적 신호 웨이브' 알고리즘 적용.
- **성과**: 긴급 차량 도착 시간 25% 단축 및 인접 도로 혼잡 지수 안정화.

### CASE 4: 스마트 파킹 기반 공영 주차장 도심 수요 관리
- **문제**: 주차 공간을 찾기 위해 배회하는 차량이 도심 정체의 약 30%를 유발.
- **해결**: 시내 전역 공영 주차장 센서 데이터를 수집하여, 실시간 점유율을 분석하고 목적지 근처 최적의 주차 공간을 추천하는 강화학습 기반 예약 시스템 구축.
- **성과**: 목적지까지의 배회 주행 시간 15분 감소 및 탄소 배출량 저감.

---

## 5. 성능 검증 지표 (KPI & Metrics)
| KPI | 측정 방식 | 목표 수치 |
|:---|:---|:---|
| **Prediction MAE** | 교통량 예측 절대 오차 평균 | < 2.5 (차량 수) |
| **Detection Recall** | 보행자 및 낙하물 등 돌발 상황 탐지율 | > 98% |
| **End-to-End Latency** | 이벤트 감지 후 차량 통지까지 소요 시간 | < 100ms |
| **Congestion Relief** | AI 최적화 전후 정체 시간 감소율 | > 15% |

---

## 6. 면접 대비 실전 Q&A
- **Q: 스마트 시티 인프라에서 그래프 신경망(GNN)이 왜 필수적인가요?**
- **Keywords**: Topology, Spatial dependency, Dynamic Graph
- **A**: 도로는 선형 구조가 아니라 교차로를 노드로 삼는 복잡한 위상(Topology)을 갖습니다. **[C13. GNN 심화 학습](../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md)**에서 다루듯, GNN은 이러한 인접성 데이터를 효과적으로 학습할 수 있어 다른 머신러닝 모델보다 교통 흐름의 공간적 전파 특성을 훨씬 정교하게 반영합니다.

- **Q: 엣지 AI 기기가 수천 대 깔릴 경우, 모델 업데이트는 어떻게 관리합니까?**
- **Keywords**: MLOps, Containerization, OTA
- **A**: **[J14. MLOps 가이드](./J14_MLOps_System_AI.md)**의 아키텍처를 따라 컨테이너 기반(Docker)의 모델 배포 체계를 구축합니다. 배포 테스트가 완료된 모델을 OTA(Over-the-Air) 방식으로 전체 장비에 일괄 업데이트하며, 각 엣지에서의 추론 성능(Latency)을 중앙에서 실시간 모니터링합니다.

---

## 7. 추천 학습 경로 및 연동 가이드
- **그래프 모델 심화**: [C13. GNN: 관계를 학습하는 인공지능](../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md)
- **배포 가속화**: [H04. ONNX 및 모델 경량화 가이드](../02_Deep_Learning_Models/Guides/H04_ONNX_Interoperability_Guide.md)
- **시스템 연동**: [04_02. PyTorch 모듈화 청사진](../04_System_Architecture/02_PyTorch_Blueprint.md)

---

### 🌱 [실무자를 위한 30초 요약]
> 스마트 시티의 핵심은 **"지도의 데이터화"**입니다. 단순히 교차로 한 곳을 잘 맞추는 모델보다, **[C13. GNN]**을 활용해 도시 전체의 유기적인 역학 관계를 이해하려 노력하세요. 실제 현장에서는 모델의 정확도만큼이나 **[H04. 가속화 가이드]**에서 강조하는 '초저지연성'이 생명을 구하는 결정적인 요소가 됩니다.

---
- **[메인 인덱스: Industry Job Map](../Industry_Map.md)**
- **[이전 직무: J12. 환경 안전 및 ESG 공시 가이드](./J12_Climate_ESG_Sustainability.md)**
- **[다음 직무: J14. MLOps 및 AI 시스템 엔지니어](./J14_MLOps_System_AI.md)**
