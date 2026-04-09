# 🚀 Deep Learning Bible: From Data to System Architecture (v1.0)

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-red.svg)](https://pytorch.org/)
[![ONNX](https://img.shields.io/badge/ONNX-Standard-orange.svg)](https://onnx.ai/)
[![HuggingFace](https://img.shields.io/badge/%F0%9F%A4%97-HuggingFace-yellow.svg)](https://huggingface.co/)

> **"Theory is good, but Production is everything."**
> 
> 이 저장소는 단순한 코드 모음이 아닌, 데이터 전처리(Data Engineering)부터 최신 SOTA 모델 개발(Modeling), 엄격한 검증(Evaluation), 그리고 유지보수가 가능한 시스템 설계(Architecture)까지 아우르는 **딥러닝 실무 A-to-Z 백과사전**입니다.

---

## 🗺️ Repository Roadmap (프로젝트 로드맵)

```mermaid
graph TD
    A[01. Data Preprocessing] --> B[02. Deep Learning Models]
    B --> C[03. Model Evaluation]
    C --> D[04. System Architecture]
    D --> E[05. Integrated Projects]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C fill:#bfb,stroke:#333,stroke-width:2px
    style D fill:#fbb,stroke:#333,stroke-width:2px
    style E fill:#f96,stroke:#333,stroke-width:4px
```

---

## 📂 Directory Structures & Core Contents

### [01. Data Preprocessing (전처리)](./01_Data_Preprocessing/00_ENCYCLOPEDIA_HOME.md)
*실무 데이터 분석의 80%를 차지하는 데이터 정제 및 엔지니어링 전략.*
- **Techniques**: Scaling, Normalization, SMOTE, PCA, Augmentation.
- **Domain Specific**: DICOM(Medical), CCTV/Blackbox(Vision), Log Data.
- **Roadmap**: [Professional Data Engineering Roadmap](./01_Data_Preprocessing/00_SCENARIO_실무_데이터_분석_로드맵.md)

### [02. Deep Learning Models (모델링)](./02_Deep_Learning_Models/Deep_Learning_Models_Overview.md)
*현대 AI를 지탱하는 16가지 핵심 모델 아키텍처 Deep Dive.*
- **Vision**: CNN, ResNet, YOLO (v1~v11), U-Net, EfficientNet.
- **NLP/LLM**: Transformer, BERT, GPT-Family, CLIP.
- **Generative**: GAN, Diffusion Models.
- **Guides**: [ONNX Deployment](./02_Deep_Learning_Models/Guides/H04_ONNX_Interoperability_Guide.md), [Backbone Loading](./02_Deep_Learning_Models/Guides/H02_Backbone_Model_Loading_Guide.md).

### [03. Model Evaluation (평가)](./03_Model_Evaluation/00_Deep_Learning_Evaluation_Standard.md)
*정확도를 넘어 신뢰성을 검증하는 업계 표준 평가 프로세스.*
- **Metrics**: mAP, IoU, BLEU, ROUGE, FID, IS.
- **System**: Inference Speed(Latency/FPS), Resource Efficiency.
- **Standards**: [AI International Standards (v2.0)](./03_Model_Evaluation/07_AI_International_Standards_and_Regulations.md).

### [04. System Architecture (구조설계)](./04_System_Architecture/00_A_to_Z_Pipeline.md)
*코드의 가독성과 확장성을 보장하는 모듈러 시스템 설계 가이드.*
- **Design Patterns**: Modular Coding, Factory Pattern, Trainer Abstraction.
- **Blueprints**: [PyTorch Project Blueprint](./04_System_Architecture/02_PyTorch_Blueprint.md).
- **Case Studies**: [Production-level Defect Detection](./04_System_Architecture/Case_Study/01_INTEL_Project_Map.md).

### [05. Integrated Projects (실무 프로젝트)](./05_Integrated_Projects/)
*위 모든 기술이 집약된 실제 End-to-End 솔루션 예제.*
- **Intel AI Project**: 전처리부터 배포까지의 실제 비즈니스 유즈케이스.

---

## 🚀 How to use this Bible?

1.  **초보자 (Beginner)**: [04. Architecture/00_왕왕초보_가이드](./04_System_Architecture/00_👑_왕왕초보_가이드.md)부터 시작하세요.
2.  **중급자 (Developer)**: [02. Modeling/Overview](./02_Deep_Learning_Models/Deep_Learning_Models_Overview.md)에서 아키텍처를 하나씩 정복하세요.
3.  **전문가 (Expert)**: [03. Evaluation](./03_Model_Evaluation/06_Model_Acceptance_Inspection_Checksheet.md)과 [05. Projects](./05_Integrated_Projects/)에서 실무 인사이트를 얻으세요.

---

## 📄 License & Contact
- **Author**: Antigravity (Powered by Google DeepMind Team)
- **Status**: Stable Release (v1.0)
- **Contact**: User's Git Account

---
*Last Updated: 2026-04-09*
