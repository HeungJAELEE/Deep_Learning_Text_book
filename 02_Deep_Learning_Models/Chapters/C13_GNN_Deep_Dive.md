# C13. GNN (Graph Neural Networks) Deep Dive

> **트러블 슈팅 가이드**: [T13. GNN 트러블 슈팅 및 전처리](../Troubleshooting_Guides/T13_GNN_Troubleshooting_Guide.md)
: 관계의 네트워크를 학습하다

그래프 신경망(GNN)은 이미지나 텍스트처럼 격자 구조가 아닌, 점(Node)과 선(Edge)으로 연결된 복잡한 관계형 데이터(그래프)를 직접 학습하는 모델입니다. "누가 누구와 관계를 맺고 있는가"가 정보의 핵심인 분야에서 강력한 위력을 발휘합니다.

---

## 1. 개요 및 역사 (Overview & History)

주변 친구들을 보면 그 사람이 누구인지 알 수 있다는 철학을 수학으로 구현했습니다.

- **2000년대 후반: 초기 연구**: 그래프 형태의 데이터를 신경망으로 처리하려는 시도는 있었으나, 연산량이 너무 많아 실용성이 떨어졌습니다.
- **2013년: 스펙트럴 그래프 이론**: 브루나(Bruna) 등이 그래프 푸리에 변환을 활용하여 컨볼루션(CNN) 개념을 그래프에 이식했습니다.
- **2016~2017년: GCN(Graph Convolutional Networks)**: 토마스 킵프(Thomas Kipf) 등이 훨씬 단순하고 효율적인 공간 기반의 GCN을 제안하며 GNN의 대중화가 시작되었습니다.
- **현재**: 신약 개발, SNS 추천 시스템, 가상 화폐 이상 거래 탐지 등 다방면에서 필수 기술로 자리 잡았습니다.

---

## 2. 내부 구조 (Internal Architecture)

GNN의 핵심은 '메시지 패싱(Message Passing)'입니다.

| 구조 요소 | 역할 | 상세 설명 |
|:---|:---|:---|
| **Node (노드)** | **개별 개체** | 사용자, 단백질 분자, 논문 등 데이터의 기본 단위. |
| **Edge (에지)** | **관계** | 친구 관계, 화학 결합, 인용 관계 등 두 노드 사이의 연결망. |
| **Adjacency Matrix** | **관계 지도** | 누가 누구와 연결되어 있는지 나타내는 행렬 정보. |
| **Message Passing** | **정보 전파** | 주변 노드들의 정보를 수집하여 현재 나의 상태(Feature)를 업데이트하는 과정. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

그래프의 특성에 따라 다양한 형태의 모델이 파생되었습니다.

- **GCN (Graph Convolutional Networks)**: 이웃 노드의 정보를 평균 내어 자신의 특징을 업데이트하는 가장 표준적인 모델입니다.
- **GraphSAGE**: 대규모 그래프에서 모든 이웃이 아닌 일부만 샘플링하여 학습하는 방식으로, 실제로 핀터레스트(Pinterest) 등에서 실용화되었습니다.
- **GAT (Graph Attention Networks)**: 모든 이웃의 정보를 똑같이 받지 않고, 어텐션(Attention)을 사용하여 더 중요한 이웃의 정보에 집중합니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1.  **그래프 생성**: 데이터 간의 연결 관계를 정의하여 노드와 에지로 구성된 그래프를 만듭니다.
2.  **초기 특징 부여**: 각 노드에 고유한 정보(예: 사용자의 나이, 성별 등)를 입력합니다.
3.  **이웃 정보 수집 (Aggregation)**: 각 노드가 자신과 연결된 이웃들로부터 정보를 보내달라고 요청합니다.
4.  **상태 업데이트 (Combine)**: 받은 정보들을 합쳐서 자신의 새로운 상태를 계산합니다.
5.  **반복**: 이 과정을 여러 번 거치면 멀리 있는 노드의 정보까지 자연스럽게 전달됩니다.
6.  **결과 도출**: 최종 노드 상태를 보고 이 사람이 사기꾼인지(분류), 혹은 어떤 상품을 좋아할지(추천) 예측합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1.  **그래프 데이터 구성 (Adjacency List)**: 데이터베이스의 관계형 데이터를 그래프 형태로 변환하는 전용 전처리가 필요합니다.
    - 👉 **관련 가이드**: [01_29. 데이터 마스킹 및 합성 데이터](../../01_Data_Preprocessing/03_Natural_Language_Processing/01_29_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EB%A7%88%EC%8A%A4%ED%82%B9_%EB%B0%8F_%ED%95%A9%EC%84%B1_%EB%8D%B0%EC%9D%B4%ED%84%B0.md) (데이터 관계 정의 참고)
2.  **노드 임베딩 및 차원 축소**: 수만 개의 노드 정보를 효율적으로 다루기 위한 임베딩 레이어 설계가 중요합니다.
    - 👉 **관련 가이드**: [01_04. PCA를 활용한 차원 축소](../../01_Data_Preprocessing/05_Scientific_Specialized/01_04_PCA%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B0%A8%EC%9B%90_%EC%B6%95%EC%86%8C.md)
3.  **트러블 슈팅 가이드**: 그래프 오버슈팅(Over-smoothing) 및 인접 행렬 메모리 부족 해결.
    - 👉 **관련 가이드**: [T13. GNN 트러블 슈팅 가이드](../Troubleshooting_Guides/T13_GNN_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 백본 활용

GNN은 일반적인 텐서 연산과 다르기 때문에 **전용 프레임워크와 백본 레이어** 선정이 중요합니다.

- **추천 프레임워크**:
    - **PyTorch Geometric (PyG)**: 가장 방대한 커뮤니티와 사전 정의된 백본 레이어(GCNConv, GATConv 등) 지원.
    - **DGL (Deep Graph Library)**: 대규모 분산 그래프 처리에 최적화.
    - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **추천 백본 레이어**:
    - **표준**: **GCNConv** (평균 기반의 안정적 학습)
    - **고성능**: **GATConv** (중요 노드에 가중치를 주는 어텐션 기반)
- **가이드 연결**:
    - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)**
    - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 신약 개발 (Drug Discovery)**: 분자 구조를 그래프로 표현하여, 이 화합물이 특정 질병에 효과가 있을지 또는 독성이 있을지 예측합니다.
- **[Case 2] 금융 사기 탐지 (Fraud Detection)**: 계좌 이체 관계를 그래프로 분석하여, 복잡하게 얽힌 자금 세탁 경로나 이상 거래 패턴을 포착합니다.
- **[Input/Output 형태]**:
    - **In**: `[Adjacency Matrix, Node Features]` (관계도와 개별 정보)
    - **Out**: `[Node Labels or Link Probabilities]` (노드 카테고리 또는 연결 확률)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)
```python
# GCN의 핵심 연산 (Message Passing)
import torch.nn.functional as F

def gcn_layer(adj_matrix, node_features, weight):
    # 1. 인접 행렬(A)과 특징(H)을 곱해 이웃 정보 수집
    neighbor_info = torch.mm(adj_matrix, node_features)
    # 2. 가중치(W)를 곱해 새로운 특징 생성
    output = torch.mm(neighbor_info, weight)
    return F.relu(output)

# 전체 노드의 특징이 주변 정보와 섞이며 업데이트됨
```

### 🎨 알고리즘 흐름도 (Flowchart)
```mermaid
graph TD
    Nodes[Nodes & Edges] --> Agg[Aggregation: 이웃 정보 수집]
    Agg --> Update[Update: 현재 상태 갱신]
    Update --> Layer2[Next Layer: 더 넓은 범위 파악]
    Layer2 --> Output[Node/Graph Classification]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]
"나뭇가지처럼 얽힌 관계 속에서 **주변 친구들의 소문을 듣고 나의 정체성을 파악**하는 **정보지 수집가**와 같습니다. 연결 그 자체에서 정답을 찾아내는 기술입니다."

---
- **[다음 장으로: 강화학습 (C14)](C14_Deep_Reinforcement_Learning_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
