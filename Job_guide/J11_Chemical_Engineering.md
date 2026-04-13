# 🧪 J11. 화학 공학 및 신소재 탐색 가이드: 분자 설계의 연금술사

<p align="center">
  <img src="https://img.shields.io/badge/Job-Chemical_Engineering-red?style=flat-square" />
  <img src="https://img.shields.io/badge/Tech-Molecule_Generation_/_GNN-blueviolet?style=flat-square" />
  <img src="https://img.shields.io/badge/Platform-In--silico_Lab-orange?style=flat-square" />
</p>

> **"분자의 언어를 해석하고, 세상에 없던 물질을 설계합니다."**
> 
> 화학 공학 직무에서는 수년이 걸리던 신소재 발견 라이프사이클을 AI로 뒤바꿉니다. 분자 구조를 그래프로 모델링하여 높은 에너지 밀도의 배터리 전해질이나 고효율 탄소 포집 촉매를 가상 환경(In-silico)에서 빛의 속도로 스크리닝합니다.

---

## 1. 산업 배경 및 AI for Science의 부상
에너지 저장, 반도체 소재, 제약 등 화학 기반 산업에서의 경쟁력은 '누가 먼저 최적의 물성을 가진 물질을 찾는가'에 달려 있습니다. 기존의 시행착오식(Trial and Error) 실험 방식은 막대한 시간과 비용이 소요됩니다. 최근 **GNN(Graph Neural Networks)**과 **Diffusion** 모델을 활용한 '데이터 기반 소재 설계(Materials Informatics)'는 수백만 개의 분자 조합 중 유망 후보군을 단 몇 시간 만에 좁혀줌으로써 R&D 패러다임을 혁신하고 있습니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)
| 구분 | 내용 | 주요 기술/도구 |
|:---:|:---|:---|
| **역할** | 분자 특성 예측 및 신규 구조 생성 설계 | Materials AI Researcher |
| **모델** | 그래프 데이터 학습 및 물리 법칙 기반 AI | GNN, SchNet, Graph Diffusion, PINN |
| **데이터** | SMILES, 3D 좌표, DFT 시뮬레이션 데이터 | PubChem, Materials Project, VASP |
| **인프라** | 하이 퍼포먼스 컴퓨팅 및 자율 실험실 | HPC Clusters, Self-driving Labs (SDL) |

---

## 3. AI 도입 로드맵: 분자 탐색 파이프라인
```mermaid
graph TD
    A[Chemical Database / SMILES] --> B[Graph Representation Learning]
    B --> C{AI Prediction & Generation}
    C -->|Prediction| D[Property Prediction: Toxicity, Solubility]
    C -->|Generation| E[De-novo Design: Targeted Properties]
    D & E --> F[DFT Simulation Verification]
    F --> G[Automated Experimental Synthesis (SDL)]
    G --> H[Final Material Characterization]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: 차세대 이차전지용 고체 전해질 대량 스크리닝
- **문제**: 전고체 배터리의 핵심인 고체 전해질은 이온 전도도가 높으면서도 화학적 안정성이 우수해야 하나, 조합 가능한 화합물 수가 너무 많음.
- **해결**: 결정 구조를 그래프로 입력받는 **GNN(SchNet 등)** 모델을 활용해 전하 이동 장벽(Activation Energy)을 실시간 예측.
- **성과**: 후보 물질 5만 개를 2일 만에 스크리닝하여 실제 합성 성공 가능성이 높은 상위 10종 도출.

### CASE 2: Diffusion 모델을 활용한 탄소 포집 촉매 설계
- **문제**: 공장 배출가스에서 이산화탄소(CO2)를 선택적으로 흡착하는 촉매 설계 시, 기존 구조의 미세 조정만으로는 획기적인 성능 향상이 어려움.
- **해결**: 타겟 흡착 에너지를 조건으로 주입하면 최적의 원자 배치 구조를 직접 생성하는 **Graph Diffusion** 모델 적용.
- **성과**: 기존 상용 촉매 대비 흡착 효율 25% 향상된 독창적인 물리 구조 발견.

### CASE 3: 물리 법칙 기반 AI(PINN)를 활용한 화학 반응기 열유체 분석
- **문제**: 반응기 내부의 유동과 열전달은 Navier-Stokes 방정식을 풀어야 하나, 복잡한 기하학적 구조에서는 계산량이 너무 많음.
- **해결**: 신경망 손실 함수에 물리 방정식을 제약 조건으로 포함한 **PINN(Physics-Informed Neural Networks)** 기술 적용.
- **성과**: 수치 해해석 대비 계산 속도 100배 향상 및 반응기 설계 최적화 시간 70% 단축.

### CASE 4: 자율 실험실(Self-driving Lab) 연동 물성 최적화
- **문제**: AI가 추천한 후보 물질을 사람이 일일이 합성하고 측정하는 과정에서 병목 현상 발생.
- **해결**: AI 모델의 추천값을 로봇 팔이 받아 자동 합성을 수행하고, 결과값을 다시 AI가 학습하는 능동 학습(Active Learning) 루프 구축.
- **성과**: 연구원의 개입 없이 24시간 연속 실험을 통해 최적 합금 배합비 도출 시간 5배 단축.

---

## 5. 성능 검증 지표 (KPI & Metrics)
| KPI | 측정 방식 | 목표 수치 |
|:---|:---|:---|
| **Property MAE** | 실험 측정값과 AI 예측값 간의 평균 절대 오차 | < 0.05 eV |
| **Novelty Rate** | 생성된 분자 중 기존 특허/DB에 없는 새로운 구조 비율 | > 75% |
| **Synthesizability Score** | 생성된 구조가 실제 합성이 가능한지에 대한 예측 점수 | > 0.8 / 1.0 |
| **Success Ratio** | AI 추천 후보군 중 실제 실험 성공 물질 비율 | > 20% |

---

## 6. 면접 대비 실전 Q&A
- **Q: 분자 데이터를 다룰 때 왜 일반적인 CNN/RNN 대신 GNN을 사용합니까?**
- **Keywords**: Permutation Invariance, Graph Connectivity
- **A**: 화학 구조는 원자와 공유 결합으로 이루어진 그래프 형태입니다. **[02. 모델 백과사전](../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md)**에서 다루듯, GNN은 원자의 순서가 바뀌어도 동일한 분자로 인식하는 **순열 불변성(Permutation Invariance)**을 가지며, 결합 관계에 있는 이웃 원자의 정보를 효과적으로 집계(Aggregation)할 수 있기 때문입니다.

- **Q: AI가 제안한 물질이 실제로 합성이 불가능한 '환각(Hallucination)'인 경우 어떻게 대처합니까?**
- **Keywords**: Synthetic Accessibility Score (SAscore), Retrosynthesis
- **A**: 생성 단계에서 **SAscore**와 같은 합성 용이성 제약 조건을 주입합니다. 또한, 생성된 분자를 역으로 분해하여 원료로부터 합성 경로가 존재하는지 검토하는 **역합성(Retrosynthesis)** AI 모델을 연동하여 실제 구현 가능성을 2차 검증합니다.

---

## 7. 추천 학습 경로 및 연동 가이드
- **그래프 딥러닝**: [C13. GNN: 원자부터 네트워크까지의 연결](../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md)
*   **생성 모델 심화**: [C12. Diffusion 모델을 활용한 구조 설계](../02_Deep_Learning_Models/Chapters/C12_Diffusion_Deep_Dive.md)
- **전처리 기법**: [01_02. 화학 데이터를 위한 SMILES 인코딩 전략](../01_Data_Preprocessing/02_02_SMILES_Preprocessing.md)

---

### 🌱 [실무자를 위한 30초 요약]
> 화학 공학 AI의 핵심은 **"데이터에 물리학의 근거를 더하는 것"**입니다. 단순히 많은 데이터를 학습시키는 것보다, **[04. 시스템 아키텍처]**의 도메인 지식 주입 가이드를 참고하여 질량 보존이나 에너지 보존 법칙을 신경망에 제약 조건으로 넣으세요. 그래야만 AI가 그린 분자가 종이 위의 그림이 아닌, 실제 실험실의 비커 속에서 탄생할 수 있습니다.

---
- **[메인 인덱스: Industry Job Map](../Industry_Map.md)**
- **[이전 직무: J10. 에너지 관리 및 전력망 안정화](./J10_Energy_Management.md)**
- **[다음 직무: J12. 환경 안전 및 ESG 공시](./J12_Climate_ESG_Sustainability.md)**
