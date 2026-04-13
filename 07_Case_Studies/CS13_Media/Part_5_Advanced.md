# CS13 Part 5. Scaling Recommendation: 수백만 명의 취향을 실시간으로 서빙하다

> **"1초에 수만 번 발생하는 추천 요청에 대해, 수백만 개의 콘텐츠 중 가장 적합한 10개를 골라내는 과정은 고도의 인프라와 알고리즘의 결합입니다."**

대규모 미디어 플랫폼의 추천은 한 번의 연산으로 끝나지 않습니다. **다단계 추천(Multi-stage Recommendation)** 파이프라인과 초고속 벡터 검색 기술이 필수입니다.

---

## 1. 2단계 추천 파이프라인

- **1단계 (Retrieval, 재현율 중심)**: 수백만 개의 아이템 중 관련성 높은 후보군 수백 개를 0.01초 안에 빠르게 뽑아냄. (벡터 검색 활용)
- **2단계 (Ranking, 정확성 중심)**: 선정된 수백 개의 후보군에 대해 정교한 딥러닝 모델(Part 2의 DeepFM 등)을 돌려 최종 순위를 매김.

---

## 2. 벡터 검색 (Vector Similarity Search)

모든 사용자와 아이템을 고차원 공간의 점(Vector)으로 표현하고, 가장 가까운 점들을 찾는 기술입니다.

```python
import faiss

def fast_vector_search(query_vector, item_vectors, top_k=10):
    """
    query_vector: 사용자의 현재 취향 벡터
    item_vectors: 모든 영상의 특징 벡터 집합
    """
    dimension = query_vector.shape[1]
    # FAISS 인덱스 구축 (L2 거리 기준)
    index = faiss.IndexFlatL2(dimension)
    index.add(item_vectors)
    
    # 초고속 근사 근접 이웃(ANN) 검색
    distances, indices = index.search(query_vector, top_k)
    return indices
```

---

## 🛠️ 실무 인사이트: "살아있는 추천 시스템"

- **Reinforcement Learning (RL)**: 사용자의 클릭 결과로부터 즉각적으로 보상(Reward)을 받아 모델을 실시간으로 업데이트하세요. "방금 본 영상이 마음에 들었나?"라는 피드백을 통해 다음 페이지의 구성을 즉시 바꾸는 **Contextual Bandit** 알고리즘이 널리 쓰입니다.
- **Filter Bubble**: AI가 너무 취향에만 맞춰 주면 사용자는 편협한 정보에 갇힙니다. 이를 방지하기 위해 **Exploration(탐색)**을 고의로 섞어주는 로직이 필요합니다. "사용자가 한 번도 안 본 장르지만, 다른 비슷한 사람들은 좋아하는 것"을 5~10% 비중으로 억제 노출하세요.
- **Model Server (Triton/TorchServe)**: 실시간 트래픽을 견디기 위해서는 전용 추론 서버를 사용해야 합니다. GPU 활용도를 극대화하고 동시 요청(Concurrent Request)을 효율적으로 처리하는 인프라 구축 능력이 시니어급 개발자의 핵심 역량입니다.

---
- **[다음 케이스: CS14. 리테일 물류 (Inventory Optimization)](../CS14_Retail/README.md)**
- **[이전 단계: Part 4. Recommendation Evaluation](./Part_4_Eval.md)**
