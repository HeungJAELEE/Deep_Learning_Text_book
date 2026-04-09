# 🚀 Deep Learning Model Deep Dive: 3부작 대백과사전 (v2.1)

이 문서는 딥러닝 전문가로서 갖추어야 할 **16가지 핵심 아키텍처**를 다룹니다. 특히 여러 모델이 공유하는 **[핵심 공통 기술(Engine)](./Chapters/C00_Core_Fundamental_Blocks.md)**을 먼저 이해하면 학습 효율이 2배로 높아집니다.

---

## 🤔 "이 16개만 알면 딥러닝은 다 아는 건가요?"

**정답은 "기초 체력은 완벽하지만, 실전 경기는 이제 시작"입니다.**

이 16개 모델은 인공지능 세계의 **'알파벳'이자 '문법'**입니다. 하지만 실제 딥러닝은 이를 활용한 더 넓은 세계를 포함합니다:
1.  **훈련 전략**: 어떤 Optimizer(Adam, SGD)와 Loss Function(MSE, CrossEntropy)을 쓸 것인가?
2.  **데이터 품질**: 쓰레기를 넣으면 쓰레기가 나온다(GIGO). 데이터 정제가 모델 구조보다 중요할 때가 많습니다.
3.  **최적화(Quantization)**: 완성된 모델을 모바일 기기에서 돌아가게 아주 작게 만드는 기술.
4.  **윤리 및 정렬(Alignment)**: AI가 인간에게 해를 끼치지 않도록 가르치는 기술.

따라서 이 16개의 지도를 나침반 삼아, 현업의 다양한 문제를 해결하며 자신만의 '응용력'을 키워가는 것이 진짜 전문가의 길입니다.

---

## 📂 [Part 1] 기초 및 공통 모델 (Foundational Pillars)
신경망의 근간이 되는 모델들입니다.

| 번호 | 모델 (Model) | 핵심 키워드 | 왕왕초보를 위한 비유 | 상세 링크 | 트러블 슈팅 |
|:---:|:---|:---|:---|:---:|:---:|
| **C01** | **MLP (Perceptron)** | 신경망의 근간, 오차 역전파 | 표 데이터에서 규칙 찾기 | [상세 분석](./Chapters/C01_MNIST_MLP_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T01_MLP_Troubleshooting_Guide.md) |
| **C02** | **CNN (Convolutional)** | 공간의 특징 추출 | 돋보기로 그림 훑어보기 | [상세 분석](./Chapters/C02_CNN_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T02_CNN_Troubleshooting_Guide.md) |
| **C03** | **RNN & LSTM** | 시퀀스와 시간 순서 파악 | 앞 글자 보고 다음 글자 맞히기 | [상세 분석](./Chapters/C03_RNN_LSTM_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T03_RNN_LSTM_Troubleshooting_Guide.md) |
| **C04** | **Autoencoder** | 데이터 효율적 압축 | 책 한 권을 한 문장으로 요약하기 | [상세 분석](./Chapters/C04_Autoencoder_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T04_Autoencoder_Troubleshooting_Guide.md) |

---

## 📂 [Part 2] 비전 전문가 및 효율화 (CV Expert & Efficiency)
실무 시각 지능 시스템의 핵심 모델들입니다.

| 번호 | 모델 (Model) | 핵심 키워드 | 왕왕초보를 위한 비유 | 상세 링크 | 트러블 슈팅 |
|:---:|:---|:---|:---|:---:|:---:|
| **C05** | **ResNet & DenseNet** | 깊이 극복, 지름길 연결 | 산 오를 때 중간에 밧줄 타기 | [상세 분석](./Chapters/C05_ResNet_Dense_Dive.md) | [보러가기](./Troubleshooting_Guides/T05_ResNet_DenseNet_Troubleshooting_Guide.md) |
| **C06** | **YOLO (v1~v11)** ⭐ | 실시간 객체 탐지 표준 | 쓱 보고 "저기 범인!" 외치기 | [상세 분석](./Chapters/C06_YOLO_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T06_YOLO_Troubleshooting_Guide.md) |
| **C07** | **U-Net** | 정밀 픽셀 분할 | 그림의 경계선 완벽히 따기 | [상세 분석](./Chapters/C07_Unet_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T07_Unet_Troubleshooting_Guide.md) |
| **C08** | **EfficientNet/MobileNet** | 최고 효율 및 경량화 | 가볍고 빠른 '가성비' 스포츠카 | [상세 분석](./Chapters/C08_EfficientNet_MobileNet_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T08_EfficientNet_MobileNet_Troubleshooting_Guide.md) |

---

## 📂 [Part 3] 차세대 지능 및 생성형 (Next-Gen & Generative)
생성형 AI와 융합 지능을 다루는 모델들입니다.

| 번호 | 모델 (Model) | 핵심 키워드 | 왕왕초보를 위한 비유 | 상세 링크 | 트러블 슈팅 |
|:---:|:---|:---|:---|:---:|:---:|
| **C09** | **Transformer & BERT** ⭐ | 어텐션 혁명, 언어 이해 | 문장에서 가장 중요한 단어만 보기 | [상세 분석](./Chapters/C09_Transformer_BERT_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T09_Transformer_Troubleshooting_Guide.md) |
| **C10** | **GPT Family & LLM** ⭐ | 거대 언어 모델의 힘 | 모든 지식을 가진 천재 박사님 | [상세 분석](./Chapters/C10_GPT_Family_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T10_GPT_LLM_Troubleshooting_Guide.md) |
| **C11** | **GAN (Generative)** | 대립 학습 기반 생성 | 위조지폐범과 경찰의 숨막히는 대결 | [상세 분석](./Chapters/C11_GAN_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T11_GAN_Troubleshooting_Guide.md) |
| **C12** | **Diffusion Models** ⭐ | 최신 생성 AI의 주역 | 안개 속에서 형체 찾아내기 | [상세 분석](./Chapters/C12_Diffusion_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T12_Diffusion_Troubleshooting_Guide.md) |
| **C13** | **GNN (Graph Neural)** | 관계형 데이터 분석 | 내 친구들 보고 "나"를 파악하기 | [상세 분석](./Chapters/C13_GNN_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T13_GNN_Troubleshooting_Guide.md) |
| **C14** | **Reinforcement Learning** | 보상 기반 학습 | 게임하면서 점수 올리는 법 배우기 | [상세 분석](./Chapters/C14_Deep_Reinforcement_Learning_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T14_RL_Troubleshooting_Guide.md) |
| **C15** | **CLIP & Multi-modal** ⭐ | 시각과 언어의 결합 | 사진 보여주면 "사과"라고 말하기 | [상세 분석](./Chapters/C15_Multimodal_CLIP_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T15_Multimodal_CLIP_Troubleshooting_Guide.md) |
| **C16** | **PINN (Physics Informed)** | 물리 법칙과 신경망의 결합 | 과학 법칙을 아는 똑똑한 통계학자 | [상세 분석](./Chapters/C16_PINN_Deep_Dive.md) | [보러가기](./Troubleshooting_Guides/T16_PINN_Troubleshooting_Guide.md) |

---

## 🔗 전처리 백과사전 연계 (Pre-Treat Integration)

각 모델은 **[전처리 백과사전(Pre-Treat)](../01_Data_Preprocessing/00_ENCYCLOPEDIA_HOME.md)**의 실무 기술을 필수적으로 활용합니다.

- **Part 1 기초**: 데이터 정규화, PCA, SMOTE 처리 등
- **Part 2 비전**: 이미지 증강(Augmentation), DICOM 의료 처리, 특수 도메인 스케일링
- **Part 3 최신**: 토크나이징(Tokenizer), 임베딩 매핑, 시계열 성분 분해

---

## 🛠️ 프레임워크 및 백본 활용 가이드 (Practical Guides)

신경망 구조를 아는 것만큼 중요한 것은 **"어떤 도구로 어떻게 활용하느냐"**입니다. 실무 역량을 높여주는 핵심 가이드를 확인하세요.

| 가이드 | 핵심 내용 | 상세 링크 |
|:---|:---|:---:|
| **H01. Framework Comparison** | PyTorch vs TensorFlow(Tensor)의 문법 및 철학 비교 | [보러가기](./Guides/H01_Framework_Comparison_Guide.md) |
| **H02. Backbone Model Loading** | Torchvision, TIMM, HuggingFace 등 백본 활용법 | [보러가기](./Guides/H02_Backbone_Model_Loading_Guide.md) |
| **H03. Practical Recommendation** | 상황별 프레임워크 및 백본 모델 추천 | [보러가기](./Guides/H03_Practical_Recommendation_Guide.md) |
| **H04. ONNX Interoperability** | 모델 배포 및 프레임워크 간 호환성 표준 | [보러가기](./Guides/H04_ONNX_Interoperability_Guide.md) |

---

## 🧠 필수 공통 부품 (Core Engine)
모델들의 껍데기는 달라도 엔진은 같습니다. 이 부품들을 먼저 공부하세요!
👉 **[C00. Deep Learning Core Engines](./Chapters/C00_Core_Fundamental_Blocks.md)**
- **AttentionMechanism**: 모델이 똑똑해진 진짜 이유
- **Transformer Block**: 현대 AI의 표준 정석
- **Skip Connection**: 깊어져도 튼튼한 신경망의 비결
- **Normalization**: 안정적인 학습의 일등 공신
