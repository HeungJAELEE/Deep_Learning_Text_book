# CS13. 미디어 추천(Media): 취향의 지도를 그리다

> **"당신이 다음에 무엇을 볼지, AI는 이미 알고 있습니다. 수억 건의 시청 기록 속에서 개인의 '취향'이라는 바늘을 찾아내는 정교한 추천 알고리즘의 세계입니다."**

본 패키지는 넷플릭스, 유튜브 등 OTT 및 미디어 플랫폼의 핵심인 **추천 시스템(Recommender System)** 기술을 다룹니다. 사용자의 클릭 이력을 넘어 콘텐츠의 속성과 맥락을 이해하는 딥러닝 추천 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

대규모 행렬 연산 및 추천 모델링을 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 고속 행렬 연산 및 추천 엔진 (Surprise, Implicit)
pip install scikit-surprise implicit

# 2. 딥러닝 기반 추천 (DeepFM, NFM)
pip install torch torchvision

# 3. 랭킹 및 벡터 검색 (Annoy, Faiss)
pip install faiss-cpu annoy

# 4. 자연어 처리 (영상 설명/리뷰 분석용)
pip install transformers
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. User Interaction & Implicit Feedback](./Part_1_Data.md)**: 
   - 클릭, 시청 시간 등 '말하지 않아도 아는' 암시적 피드백 전처리.
2. **[Part 2. DeepFM & CTR Prediction](./Part_2_Model.md)**: 
   - 클릭률(CTR)을 극대화하는 딥러닝 모델 설계.
3. **[Part 3. Sequence Modeling (BERT4Rec)](./Part_3_Train.md)**: 
   - '어제 본 영화' 다음에 '오늘 볼 영상'을 예측하는 시퀀셜 추천 학습.
4. **[Part 4. Beyond Accuracy: Diversity & Novelty](./Part_4_Eval.md)**: 
   - 정확도를 넘어 '취향의 확장'을 위한 다양성과 참신성 지표 측정.
5. **[Part 5. Vector Search & Serving at Scale](./Part_5_Advanced.md)**: 
   - 실시간으로 수백만 콘텐츠 중 TOP 10을 뽑아내는 벡터 검색 인프라.

---

## 🧪 Quick Test: Simple Matrix Factorization

사용자와 미디어 콘텐츠 간의 관계를 낮은 차원의 잠재 벡터로 분해하는 기초 로직입니다.

```python
import numpy as np
from sklearn.decomposition import TruncatedSVD

def simple_recommend(user_item_matrix, n_components=10):
    # 1. 특이값 분해(SVD)를 통한 잠재 특징 추출
    svd = TruncatedSVD(n_components=n_components)
    latent_matrix = svd.fit_transform(user_item_matrix)
    
    # 2. 특정 사용자의 취향 벡터(Latent Vector) 확인
    # 3. 다른 콘텐츠와의 코사인 유사도 측정을 통해 추천 목록 생성
    return latent_matrix
```

---
- **[이전 단계: 미디어 추천 직무 가이드](../../Job_guide/J13_Media_Personalization.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**

---

## 📚 References & Resources

- **DeepFM**: "DeepFM: A Factorization-Machine based Neural Network for CTR Prediction" (Guo et al., 2017) - [arXiv:1703.04247](https://arxiv.org/abs/1703.04247)
- **BERT4Rec**: "BERT4Rec: Sequential Recommendation with Bidirectional Encoder Representations from Transformer" (Sun et al., 2019) - [arXiv:1904.06690](https://arxiv.org/abs/1904.06690)
- **Matrix Factorization**: "Matrix Factorization Techniques for Recommender Systems" (Koren et al., 2009)
- **Faiss (Vector Search)**: [Faiss GitHub Repository](https://github.com/facebookresearch/faiss)
- **Theory & Architecture**:
  - [C09: Transformer (시퀀셜 추천 및 BERT4Rec)](../../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md)
  - [C15: Recommender System (개인화 알고리즘)](../../02_Deep_Learning_Models/Chapters/C15_Recommender_System_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
