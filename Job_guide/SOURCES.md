# 📚 Deep Learning Case Studies: Master Sources & References

본 문서는 실무 딥러닝 케이스 스터디(CS01 ~ CS15) 제작에 참고된 핵심 논문, 공식 문서 및 기술적 근거를 정리한 마스터 리스트입니다.

---

## 🏭 Manufacturing & R&D (CS01-04)

### [CS01] R&D & Design
- **Generative Design**: *Adobe Firefly & Stable Diffusion Official Docs*
- **GANs**: "Generative Adversarial Nets" (Goodfellow et al., 2014) - [arXiv:1406.2661](https://arxiv.org/abs/1406.2661)

### [CS02-03] Production & Quality Control
- **Anomaly Detection (PatchCore)**: "Towards Total Recall in Industrial Anomaly Detection" (Roth et al., 2022) - [arXiv:2106.08265](https://arxiv.org/abs/2106.08265)
- **PatchCore Official Code**: [amazon-science/patchcore-inspection](https://github.com/amazon-science/patchcore-inspection)

### [CS04] Predictive Maintenance
- **RUL Prediction**: "Long Short-Term Memory" (Hochreiter & Schmidhuber, 1997)
- **NASA C-MAPSS Dataset Guide**: [NASA Prognostics Data Repository](https://www.nasa.gov/content/prognostics-data-repository)

---

## 🚗 Mobility & Smart Infrastructure (CS05-10)

### [CS05-06] Perception & ADAS
- **Mask R-CNN**: "Mask R-CNN" (He et al., 2017) - [arXiv:1703.06870](https://arxiv.org/abs/1703.06870)
- **DeepLabV3+**: "Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation" (Chen et al., 2018) - [arXiv:1802.02611](https://arxiv.org/abs/1802.02611)

### [CS07-09] Logistics & Energy
- **Route Optimization**: *Google OR-Tools Official Documentation* - [developers.google.com/optimization](https://developers.google.com/optimization)
- **Prophet**: "Forecasting at Scale" (Taylor & Letham, 2018) - [The American Statistician](https://peerj.com/preprints/3190/)

### [CS10] Semiconductor & Battery
- **Wait Time Analysis**: *Queueing Theory applied in Semiconductor Manufacturing*
- **Explainable AI (SHAP)**: "A Unified Approach to Interpreting Model Predictions" (Lundberg & Lee, 2017) - [arXiv:1705.07874](https://arxiv.org/abs/1705.07874)

---

## 🏥 Service, Finance & Media Deep Dive (CS11-15)

### [CS11] Medical AI
- **U-Net**: "U-Net: Convolutional Networks for Biomedical Image Segmentation" (Ronneberger et al., 2015) - [arXiv:1505.04597](https://arxiv.org/abs/1505.04597)
- **MONAI Framework**: [MONAI Documentation](https://monai.io/)

### [CS12] Finance & Security
- **TabNet**: "TabNet: Attentive Interpretable Tabular Learning" (Arik & Pfister, 2019) - [arXiv:1908.07442](https://arxiv.org/abs/1908.07442)
- **GraphSAGE**: "Inductive Representation Learning on Large Graphs" (Hamilton et al., 2017) - [arXiv:1706.02216](https://arxiv.org/abs/1706.02216)

### [CS13] Media Recommendation
- **DeepFM**: "DeepFM: A Factorization-Machine based Neural Network for CTR Prediction" (Guo et al., 2017) - [arXiv:1703.04247](https://arxiv.org/abs/1703.04247)
- **BERT4Rec**: "BERT4Rec: Sequential Recommendation with Bidirectional Encoder Representations from Transformer" (Sun et al., 2019) - [arXiv:1904.06690](https://arxiv.org/abs/1904.06690)
- **FAISS**: "The Faiss library" (Douze et al., 2024) - [IEEE Xplore](https://ieeexplore.ieee.org/document/10433292)

### [CS14] Retail & Inventory
- **Temporal Fusion Transformer**: "Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting" (Lim et al., 2019) - [arXiv:1912.09363](https://arxiv.org/abs/1912.09363)
- **OR-Tools (VRP)**: [Vehicle Routing Problem Guide](https://developers.google.com/optimization/routing/vrp)

### [CS15] Game & Ad Tech
- **DCN V2**: "DCN V2: Improved Deep & Cross Network and Practical Lessons" (Wang et al., 2020) - [arXiv:2008.13535](https://arxiv.org/abs/2008.13535)
- **PPO**: "Proximal Policy Optimization Algorithms" (Schulman et al., 2017) - [arXiv:1707.06347](https://arxiv.org/abs/1707.06347)
- **Stable-Baselines3**: [SB3 Documentation](https://stable-baselines3.readthedocs.io/)

---

## 🏭 Practical Industrial Solutions (CS16-20)

### [CS16] Predictive Maintenance (Vibration)
- **LSTM-Autoencoder**: "LSTM-based Encoder-Decoder for Multi-sensor Anomaly Detection" (Malhotra et al., 2016) - [arXiv:1607.00148](https://arxiv.org/abs/1607.00148)

### [CS17] Process Stabilization (APC)
- **Soft-Sensing & VM**: "Virtual Metrology for Semiconductor Manufacturing" (Khan et al., 2007) - [IEEE](https://ieeexplore.ieee.org/document/4220717)

### [CS18] Material Informatics (R&D)
- **GNode (GNoME)**: "Scaling deep learning for materials discovery" (Merchant et al., 2023) - [Nature](https://www.nature.com/articles/s41586-023-06735-9)
- **MatDeepLearn**: [Graph Neural Networks for Atoms](https://github.com/ulissisgrouput/matdeeplearn)

### [CS19] Production & Supply Chain
- **Yield Bottleneck**: *Constraint Programming & Network Flow Optimization*
- **TFT for Demand**: "Temporal Fusion Transformers for Interpretable Multi-horizon Time Series Forecasting" (Lim et al., 2021)

### [CS20] Industrial Vision (Welding & Surface)
- **U-Net++**: "U-Net++: A Nested U-Net Architecture for Medical Image Segmentation" (Zhou et al., 2018) - [arXiv:1807.10165](https://arxiv.org/abs/1807.10165)
- **Defect GAN**: "Defect-GAN: High-Fidelity Defect Synthesis for Automated Visual Inspection" (Zhang et al., 2021) - [arXiv:2103.14912](https://arxiv.org/abs/2103.14912)

---

## 🧩 Model Deep Dives (Theoretical Mapping)

현업 케이스 스터디의 기술적 이해를 돕기 위해, 각 도메인에서 주로 사용되는 모델의 상세 이론 및 아키텍처 분석 문서를 연결합니다. (`02_Deep_Learning_Models/Chapters` 참조)

| 도메인 클러스터 | 핵심 아키텍처 | 관련 딥다이브 챕터 (이론) |
|:--- |:--- |:--- |
| **Vision / Perception** | YOLO, CNN, ResNet | [C06: YOLO](../02_Deep_Learning_Models/Chapters/C06_YOLO_Deep_Dive.md), [C02: CNN](../02_Deep_Learning_Models/Chapters/C02_CNN_Deep_Dive.md), [C05: ResNet](../02_Deep_Learning_Models/Chapters/C05_ResNet_Dense_Dive.md) |
| **Prediction / PHM** | RNN, LSTM, PINN | [C03: RNN/LSTM](../02_Deep_Learning_Models/Chapters/C03_RNN_LSTM_Deep_Dive.md), [C16: PINN](../02_Deep_Learning_Models/Chapters/C16_PINN_Deep_Dive.md) |
| **Inspection / Quality** | Autoencoder, EfficientNet | [C04: Autoencoder](../02_Deep_Learning_Models/Chapters/C04_Autoencoder_Deep_Dive.md), [C08: EfficientNet](../02_Deep_Learning_Models/Chapters/C08_EfficientNet_MobileNet_Deep_Dive.md) |
| **Medical / Segmentation**| U-Net, Transformer | [C07: U-Net](../02_Deep_Learning_Models/Chapters/C07_Unet_Deep_Dive.md), [C09: Transformer](../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md) |
| **Service / NLP / GNN** | Transformer, BERT, GNN | [C09: Transformer/BERT](../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md), [C13: GNN](../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md) |
| **Gaming / Ad Tech** | RL (PPO, DQN) | [C14: Reinforcement Learning](../02_Deep_Learning_Models/Chapters/C14_Deep_Reinforcement_Learning_Deep_Dive.md) |

---
> [!NOTE]
> 위 출처들은 각 케이스 스터디의 방법론적 토대가 되는 자료들이며, 실제 구현 시에는 각 라이브러리의 최신 버전 문서를 함께 참조하는 것을 권장합니다.
