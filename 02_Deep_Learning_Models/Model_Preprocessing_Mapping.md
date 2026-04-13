# 🗺️ 모델-전처리 가이드 매핑 테이블 (16종 확장판)

각 모델별로 반드시 거쳐야 할 핵심 전처리 과정과 관련 가이드 번호를 연결한 매칭 테이블입니다.

### 1. 전역 공통 전처리 (Foundation)
| 전처리 항목 | 관련 가 가이드 | 적용 모델 |
|:---:|:---:|:---|
| 데이터 정규화(Scaling) | 01_02 | 모든 모델 (통계 기반) |
| 레이블 인코딩/OHE | 01_02 | 분류(Classification) 모델 전체 |
| 불균형 데이터 처리(SMOTE) | 01_05 | MLP, CNN, Autoencoder 등 |

---

### 2. 분야별 특화 매핑 (Domain Clusters)

#### 📂 [Part 1] 기초 및 공통 모델 (Foundational Pillars)
| 번호 | 분석 모델 | 필수 전처리 | 전처리 가이드 링크 |
|:---:|:---|:---|:---|
| **C01** | **MLP (Perceptron)** | 데이터 정규화 및 결측치 처리 | [01_01. 결측치](../01_Data_Preprocessing/01_01_%EA%B3%A0%EA%B8%89_%EA%B2%B0%EC%B8%A1%EC%B9%98_%EC%B2%98%EB%A6%AC_%EC%8B%A4%EB%AC%B4.md) / [01_02. 인코딩](../01_Data_Preprocessing/01_02_%EA%B3%A0%EC%B9%B4%EB%94%94%EB%84%90%EB%A6%AC%ED%8B%B0_%EC%9D%B8%EC%BD%94%EB%94%A9_%EC%A0%84%EB%9E%B5.md) |
| **C02** | **CNN (Convolutional)** | 이미지 정규화 및 텐서 변환 | [02_02. 비전 전처리](../01_Data_Preprocessing/02_02_%EB%B9%84%EC%A0%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC.md) / [01_07. 텐서 변환](../01_Data_Preprocessing/06_Engineering_MLOps/01_07_Tensor%EB%B3%80%ED%99%98_%EB%B0%8F_%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A1%9C%EB%93%9C_%EC%B5%9C%EC%A0%81%ED%99%94.md) |
| **C03** | **RNN & LSTM** | 시계열 성분 분해 / Lag 데이터 | [01_06. 시계열 피처 생성](../01_Data_Preprocessing/01_06_%EC%8B%9C%EA%B3%84%EC%97%B4_%ED%94%BC%EC%B2%98_%EC%83%9D%EC%84%B1_%EB%B0%8F_Lag_%EB%8D%B0%EC%9D%B4%ED%84%B0.md) / [V7_04. 성분 분해](../01_Data_Preprocessing/05_Scientific_Specialized/V7_04_%EC%8B%9C%EA%B3%84%EC%97%B4_%EC%84%B1%EB%B6%84_%EB%B6%84%ED%95%B4.md) |
| **C04** | **Autoencoder** | 차원 축소 및 노이즈 제거 | [01_04. PCA](../01_Data_Preprocessing/05_Scientific_Specialized/01_04_PCA%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B0%A8%EC%9B%90_%EC%B6%95%EC%86%8C.md) / [01_25. 잡음 제거](../01_Data_Preprocessing/05_Scientific_Specialized/01_25_%EC%9B%A8%EC%9D%B4%EB%B8%8C%EB%A0%9B_%EB%B3%80%ED%99%98%EC%9D%84_%EC%9D%B4%EC%9A%A9%ED%95%9C_%EC%9E%A1%EC%9D%8C_%EC%A0%9C%EA%B1%B0.md) |

---

#### 📂 [Part 2] 비전 전문가 및 효율화 (CV Expert & Efficiency)
| 번호 | 분석 모델 | 필수 전처리 | 전처리 가이드 링크 |
|:---:|:---|:---|:---|
| **C05** | **ResNet & DenseNet** | 깊은 전이학습용 이미지 증강 | [02_02. 비전 전처리](../01_Data_Preprocessing/02_02_%EB%B9%84%EC%A0%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC.md) |
| **C06** | **YOLO (v1~v11)** | 객체 탐지용 좌표 및 바운딩 박스 | [V8_04. 좌표 변환](../01_Data_Preprocessing/V8_04_%EC%84%BC%EC%84%9C_%EB%B0%8F_LiDAR_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%BA%98%EB%A6%AC%EB%B8%8C%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EC%A2%8C%ED%91%9C_%EB%B3%80%ED%99%93.md) / [02_02. 비전 전처리](../01_Data_Preprocessing/02_02_%EB%B9%84%EC%A0%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC.md) |
| **C07** | **U-Net** | 마스크 데이터 및 세그멘테이션 | [02_02. 비전 전처리](../01_Data_Preprocessing/02_02_%EB%B9%84%EC%A0%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC.md) (섹션 4 참조) |
| **C08** | **EfficientNet / MobileNet** | 경량화 및 추론 최적화 | [03_03. 추론 가속화 및 양자화](../01_Data_Preprocessing/06_Engineering_MLOps/03_03_ONNX_TensorRT%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B6%94%EB%A1%A0_%EA%B0%80%EC%86%8D%ED%99%94_%EB%B0%8F_%EC%96%91%EC%9E%90%ED%99%94.md) |

---

#### 📂 [Part 3] 차세대 지능 및 생성형 (Next-Gen & Generative)
| 번호 | 분석 모델 | 필수 전처리 | 전처리 가이드 링크 |
|:---:|:---|:---|:---|
| **C09** | **Transformer & BERT** | 고급 텍스트 토크나이징 및 패딩 | [02_01. 텍스트 토크나이징](../01_Data_Preprocessing/03_Natural_Language_Processing/02_01_%EA%B3%A0%EA%B8%89_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EC%A0%84%EC%B2%98%EB%A6%AC_%ED%86%A0%ED%81%AC%EB%82%98%EC%9D%B4%EC%A7%95.md) |
| **C10** | **GPT Family & LLM** | 컨텍스트 클리닝 및 데이터 세정 | [V6_05. LLM 데이터 세정](../01_Data_Preprocessing/03_Natural_Language_Processing/V6_05_LLM_%ED%95%99%EC%8A%B5_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%84%B8%EC%A0%95.md) |
| **C11** | **GAN (Generative)** | 데이터 정규화(Tanh용) 및 노이즈 | [V0_01. 모델별 전처리 입문](../01_Data_Preprocessing/V0_01_%EC%99%95%EC%B4%88%EB%B3%B4%EB%A5%BC_%EC%9C%84%ED%95%9C_%EB%AA%A8%EB%8D%B8%EB%B3%84_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%9E%85%EB%AC%B8_%EA%B0%80%EC%9D%B4%EB%93%9C.md) |
| **C12** | **Diffusion Models** | 노이즈 도메인 변환 및 합성 | [01_21. Diffusion용 이미지 합성](../01_Data_Preprocessing/01_21_Diffusion_%EB%AA%A8%EB%8D%B8%EC%9D%84_%ED%99%9C%EC%9A%A9%ED%95%9C_%EA%B0%80%EC%83%81_%EB%B6%88%EB%9F%89_%EC%9D%B4%EB%AF%B8%EC%A7%80_%ED%95%A9%EC%84%B1.md) |
| **C13** | **GNN (Graph Neural)** | 인접 행렬 및 그래프 구축 | [01_26. 그래프 구축](../01_Data_Preprocessing/05_Scientific_Specialized/01_26_%EA%B7%B8%EB%9E%98%ED%94%84_%EC%9D%B8%EC%A0%91_%ED%96%89%EB%A0%AC_%EB%B0%8F_%ED%94%BC%EC%B2%98_%EC%A0%95%EB%AC%B8%ED%99%94.md) / [V7_01. 그래프 정규화](../01_Data_Preprocessing/05_Scientific_Specialized/V7_01_%EA%B7%B8%EB%9E%98%ED%94%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%95%EA%B7%9C%ED%99%94.md) |
| **C14** | **Reinforcement Learning** | 상태 표현 및 리워드 엔지니어링 | [V0_01. 모델별 전처리 입문](../01_Data_Preprocessing/V0_01_%EC%99%95%EC%B4%88%EB%B3%B4%EB%A5%BC_%EC%9C%84%ED%95%9C_%EB%AA%A8%EB%8D%B8%EB%B3%84_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%9E%85%EB%AC%B8_%EA%B0%80%EC%9D%B4%EB%93%9C.md) |
| **C15** | **CLIP & Multi-modal** | 시각/언어 임베딩 매핑 및 동기화 | [01_30. 멀티모달 매핑](../01_Data_Preprocessing/01_30_%EB%A9%80%ED%8B%B0%EB%AA%A8%EB%84%AC_%EC%8B%9C%EA%B0%84_%EB%8F%99%EA%B8%B0%ED%99%94_%EB%B0%8F_%EC%9E%84%EB%B2%A0%EB%94%A9_%EB%A7%A4%ED%95%91.md) |
| **C16** | **PINN (Physics Informed)** | 물리 법칙 기반 정규화 | [V0_01. 모델별 전처리 입문](../01_Data_Preprocessing/V0_01_%EC%99%95%EC%B4%88%EB%B3%B4%EB%A5%BC_%EC%9C%84%ED%95%9C_%EB%AA%A8%EB%8D%B8%EB%B3%84_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%9E%85%EB%AC%B8_%EA%B0%80%EC%9D%B4%EB%93%9C.md) |

---

## 🚀 데이터 도메인별 표준 전처리 파이프라인 (Order)

딥러닝 모델 개발 시, 데이터가 모델에 입력되기까지 거치는 **표준적인 실행 순서**입니다. 이 순서가 바뀌면 모델의 수렴 속도가 느려지거나 성능이 저하될 수 있습니다.

### 1. Vision (이미지 처리: CNN, YOLO, U-Net 등)
```mermaid
graph TD
    A[1. Data Loading] --> B[2. Format Unification]
    B --> C[3. Resizing / Letterboxing]
    C --> D[4. Pixel Scaling]
    D --> E[5. Standardization]
    E --> F[6. Augmentation]
    F --> G[7. Tensor Casting]
```
- **주요 포인트**: 
    - **Step 3 (Resizing)**: 모델이 원하는 해상도로 맞춥니다. YOLO는 비율 유지를 위해 검은 띠를 두르는 **Letterboxing**을 권장합니다.
    - **Step 5 (Standardization)**: ImageNet 통계량(Mean, Std)을 사용하여 색감 차이를 극복합니다.
    - **Step 6 (Augmentation)**: 학습 단계에서만 적용하며, 검증/추론 시에는 생략합니다.

### 2. NLP (자연어 처리: Transformer, BERT, LLM 등)
```mermaid
graph TD
    A[1. Noise Removal] --> B[2. Text Normalization]
    B --> C[3. Tokenization]
    C --> D[4. ID Mapping]
    D --> E[5. Special Token Addition]
    E --> F[6. Padding / Truncation]
    F --> G[7. Attention Masking]
```
- **주요 포인트**: 
    - **Step 3 (Tokenization)**: 단어를 더 작은 조각(BPE 등)으로 쪼개어 미등록 단어(OOV) 문제를 방지합니다.
    - **Step 5 (Special Token)**: 모델에 따라 `[CLS]`, `[SEP]`, `<|endoftext|>` 등을 삽입하여 문맥을 구분합니다.
    - **Step 7 (Masking)**: 패딩(0) 데이터가 모델 연산에 영향을 주지 않도록 가려줍니다.

### 3. Tabular & Time-Series (정형 및 시계열: MLP, RNN, LSTM 등)
```mermaid
graph TD
    A[1. Cleaning / Imputation] --> B[2. Outlier Treatment]
    B --> C[3. Categorical Encoding]
    C --> D[4. Feature Scaling]
    D --> E[5. Windowing / Lagging]
    E --> F[6. Tensor Conversion]
```
- **주요 포인트**: 
    - **Step 4 (Scaling)**: 정형 데이터 모델(MLP)은 피처 간 단위 차이에 매우 민감하므로 **반드시 스케일링**이 선행되어야 합니다.
    - **Step 5 (Lagging)**: 시계열 모델(RNN/LSTM)은 과거 데이터를 현재 피처로 묶는 과정이 필요합니다.
    - **Step 6 (Tensor)**: 넘파이(NumPy) 배열을 딥러닝 프레임워크용 텐서로 변환합니다.

---
> [!TIP]
> **전처리 모듈 호출 및 프레임워크 선택 최적화**  
> 전처리 과정에서의 병목을 줄이려면, **[H01. Framework Comparison](./Guides/H01_Framework_Comparison_Guide.md)**을 참고하여 `transforms.Compose`나 `tf.data` 파이프라인을 최적으로 활용하세요. 또한, 실무에서는 **[H02. Backbone Model Loading](./Guides/H02_Backbone_Model_Loading_Guide.md)**을 통해 검증된 백본을 활용하는 것이 성능 확보의 지름길입니다.
> 상세한 DataLoader 최적화 원리는 **[GPU 병목 탐지](./01_Data_Preprocessing/06_Engineering_MLOps/03_01_GPU_%EB%B3%91%EB%AA%A9_%ED%83%90%EC%A7%80_%EB%B0%8F_DataLoader_%EC%B5%9C%EC%A0%81%ED%99%94.md)**를 참고하세요.
