# 🧠 Deep Learning Model Encyclopedia: 16 SOTA Architectures (v2.2)

<p align="center">
  <img src="https://img.shields.io/badge/Expert-Model_Deep_Dive-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Restored_&_Expanded-blue?style=for-the-badge" />
</p>

> **"구조를 아는 것은 지식이고, 구현하는 것은 기술이며, 최적화하는 것은 예술입니다."**
> 
> 이 문서는 딥러닝 전문가로서 갖추어야 할 **16가지 핵심 아키텍처**를 다룹니다. 특히 여러 모델이 공유하는 **[핵심 공통 기술(Engine)](./Chapters/C00_Core_Fundamental_Blocks.md)**을 먼저 이해하면 학습 효율이 2배로 높아집니다.

---

## 📂 [Part 1] 기초 및 공통 모델 (Foundational Pillars)
*신경망의 근간이 되는 모델들입니다.*

| 번호 | 모델 (Model) | 핵심 키워드 | 비유 | 상세 분석 | 트러블 슈팅 |
|:---:|:---|:---|:---|:---:|:---:|
| **C01** | **MLP (Perceptron)** | 신경망의 근간, 역전파 | 표 데이터 규칙 찾기 | [상세](./Chapters/C01_MNIST_MLP_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T01_MLP_Troubleshooting_Guide.md) |
| **C02** | **CNN (Convolutional)** | 공간 특징 추출 | 돋보기로 그림 훑기 | [상세](./Chapters/C02_CNN_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T02_CNN_Troubleshooting_Guide.md) |
| **C03** | **RNN & LSTM** | 시드 및 시간 순서 | 문맥 파악하기 | [상세](./Chapters/C03_RNN_LSTM_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T03_RNN_LSTM_Troubleshooting_Guide.md) |
| **C04** | **Autoencoder** | 효율적 압축 | 핵심 요약하기 | [상세](./Chapters/C04_Autoencoder_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T04_Autoencoder_Troubleshooting_Guide.md) |

---

## 📂 [Part 2] 비전 전문가 및 효율화 (CV Expert & Efficiency)
*실무 시각 지능 시스템의 핵심 모델들입니다.*

| 번호 | 모델 (Model) | 핵심 키워드 | 비유 | 상세 분석 | 트러블 슈팅 |
|:---:|:---|:---|:---|:---:|:---:|
| **C05** | **ResNet & DenseNet** | 깊이 극복, 지름길 | 산 오를 때 밧줄 타기 | [상세](./Chapters/C05_ResNet_Dense_Dive.md) | [가이드](./Troubleshooting_Guides/T05_ResNet_DenseNet_Troubleshooting_Guide.md) |
| **C06** | **YOLO (v1~v11)** ⭐ | 실시간 객체 탐지 | 쓱 보고 "저기 범인!" | [상세](./Chapters/C06_YOLO_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T06_YOLO_Troubleshooting_Guide.md) |
| **C07** | **U-Net** | 정밀 픽셀 분할 | 그림의 경계선 따기 | [상세](./Chapters/C07_Unet_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T07_Unet_Troubleshooting_Guide.md) |
| **C08** | **EfficientNet/MobileNet** | 최고 효율, 경량화 | 가성비 스포츠카 | [상세](./Chapters/C08_EfficientNet_MobileNet_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T08_EfficientNet_MobileNet_Troubleshooting_Guide.md) |

---

## 📂 [Part 3] 차세대 지능 및 생성형 (Next-Gen & Generative)
*생성형 AI와 융합 지능을 다루는 모델들입니다.*

| 번호 | 모델 (Model) | 핵심 키워드 | 비유 | 상세 분석 | 트러블 슈팅 |
|:---:|:---|:---|:---|:---:|:---:|
| **C09** | **Transformer & BERT** ⭐ | 어텐션 혁명, 언어 이해 | 중요한 단어만 보기 | [상세](./Chapters/C09_Transformer_BERT_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T09_Transformer_Troubleshooting_Guide.md) |
| **C10** | **GPT Family & LLM** ⭐ | 거대 언어 모델 | 모든 지식을 가진 박사 | [상세](./Chapters/C10_GPT_Family_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T10_GPT_LLM_Troubleshooting_Guide.md) |
| **C11** | **GAN (Generative)** | 대립 학습 생성 | 경찰과 도둑의 대결 | [상세](./Chapters/C11_GAN_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T11_GAN_Troubleshooting_Guide.md) |
| **C12** | **Diffusion Models** ⭐ | 최신 생성 AI의 주역 | 안개 속에서 형체 찾기 | [상세](./Chapters/C12_Diffusion_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T12_Diffusion_Troubleshooting_Guide.md) |
| **C13** | **GNN (Graph Neural)** | 관계형 데이터 분석 | 친구 보고 나를 알기 | [상세](./Chapters/C13_GNN_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T13_GNN_Troubleshooting_Guide.md) |
| **C14** | **Reinforcement Learning** | 보상 기반 학습 | 게임하며 점수 올리기 | [상세](./Chapters/C14_Deep_Reinforcement_Learning_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T14_RL_Troubleshooting_Guide.md) |
| **C15** | **CLIP & Multi-modal** ⭐ | 시각과 언어 결합 | 보고 "사과"라고 말하기 | [상세](./Chapters/C15_Multimodal_CLIP_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T15_Multimodal_CLIP_Troubleshooting_Guide.md) |
| **C16** | **PINN (Physics Informed)** | 물리 법칙과 신경망 | 법을 아는 통계학자 | [상세](./Chapters/C16_PINN_Deep_Dive.md) | [가이드](./Troubleshooting_Guides/T16_PINN_Troubleshooting_Guide.md) |

---

## 🛠️ 실무 도구 가이드 (Hands-on Guides)

| 가이드 | 핵심 내용 | 링크 |
|:---|:---|:---:|
| **H01. Frameworks** | PyTorch vs TensorFlow 철학 비교 | [보기](./Guides/H01_Framework_Comparison_Guide.md) |
| **H02. Backbones** | Timm, HuggingFace 백본 활용법 | [보기](./Guides/H02_Backbone_Model_Loading_Guide.md) |
| **H03. Recommendations** | 상황별 최적 모델 선정 가이드 | [보기](./Guides/H03_Practical_Recommendation_Guide.md) |
| **H04. ONNX Master** ⭐ | **배포 및 상호운용성 표준 가이드** | [보기](./Guides/H04_ONNX_Interoperability_Guide.md) |

---

## 🧠 핵심 엔진 (The Core Engine)
모델들의 껍데기는 달라도 엔진은 같습니다. 이 부품들을 마스터하면 모든 모델이 보입니다.
👉 **[C00. Deep Learning Core Engines](./Chapters/C00_Core_Fundamental_Blocks.md)**
- **AttentionMechanism**: 모델이 똑똑해진 진짜 비결
- **Transformer Block**: 현대 AI의 표준 정석 구조
- **Skip Connection**: 깊어져도 튼튼한 신경망의 핵심
- **Normalization Strategy**: 안정적인 학습의 일등 공신

---
- **[메인 로드맵으로 돌아가기](../README.md)**
