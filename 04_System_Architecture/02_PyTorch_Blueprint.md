# 🏛️ 파이토치 코드 청사진 (PyTorch Blueprint v3.0)

<p align="center">
  <img src="https://img.shields.io/badge/Architecture-Standard_Blueprint-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Design-Modular-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Scale-Production_Ready-orange?style=for-the-badge" />
</p>

> **"좋은 코드는 읽기 쉬운 코드이고, 위대한 코드는 고치기 쉬운 코드입니다."**
> 
> 딥러닝 프로젝트는 단순한 스크립트를 넘어, 기능별로 독립된 모듈들이 조화를 이루는 시스템 아키텍처를 지향해야 합니다. 본 청사진은 실무에서 가장 선호하는 **'선언과 실행의 분리'** 구조를 표준화합니다.

---

## 🏗️ 시스템 레이아웃 (The Modular Architecture)

대규모 프로젝트(예: [Intel Case Study](../05_Integrated_Projects/00_Project_Overview.md))에서는 하나의 파일에 모든 것을 넣지 않고 아래와 같이 책임을 나눕니다.

```mermaid
graph TD
    Main[<b>main.py</b><br/>Entry Point] --> Config[<b>config.py</b><br/>Global Settings]
    Main --> Data[<b>src/Datasets.py</b><br/>Data Loading]
    Main --> Arch[<b>src/Models.py</b><br/>Architecture]
    Main --> Engine[<b>src/Train.py</b><br/>Train & Eval Loop]
    
    style Main fill:#f9f,stroke:#333,stroke-width:2px,color:#000
    style Config fill:#eee,stroke:#333,stroke-width:1px,color:#333
    style Data fill:#bbf,stroke:#333,stroke-width:1px,color:#000
    style Arch fill:#bfb,stroke:#333,stroke-width:1px,color:#000
    style Engine fill:#fbb,stroke:#333,stroke-width:1px,color:#000
```

---

## 📂 4대 핵심 블록 (Core Components)

### 1. 전역 설정 및 라이브러리 (Foundations)
- **역할**: `torch`, `numpy` 등 필수 도구 로드 및 하이퍼파라미터 정의.
- **핵심**: 실험의 재현성(Reproducibility)을 위한 `seed` 고정.

### 2. 모델 아키텍처 클래스 (Blueprint)
- **역할**: `nn.Module`을 상속받아 신경망의 형상을 정의.
- **`__init__`**: 연산에 필요한 레이어(Layer)들을 부품으로 선언.
- **`forward`**: 데이터가 부품 사이를 흐르는 경로를 설계.

### 3. 데이터 파이프라인 (Supply Chain)
- **역할**: 원천 데이터를 PyTorch가 이해할 수 있는 텐서(Tensor)로 변환하고 묶음(Batch) 전달.
- **컴포넌트**: `Dataset`(변환 로직), `DataLoader`(멀티프로세싱 로딩).

### 4. 실행 엔진 (The Engine)
- **역할**: 모델을 학습시키거나 검증하는 반복문(Loop) 로직.
- **프로세스**: Zero Grad ➜ Forward ➜ Loss Calc ➜ Backward ➜ Optimizer Step.

---

## 🗺️ 기술 매핑 및 실무 대응 (Role Mapping)

| 실무 상황 | 어디를 고쳐야 하는가? | 핵심 키워드 |
|:---:|:---|:---|
| **정확도 향상** | **2. 모델 아키텍처** | `Layers`, `Attention`, `Backbone` |
| **학습 안정화** | **1. 설정 / 4. 엔진** | `Optimizer`, `LR Scheduler`, `Init` |
| **데이터 부족** | **3. 데이터 파이프라인** | `Augmentation`, `Synthetic Data` |
| **추론 속도(FPS)** | **2. 모델 / 배포** | `Pruning`, `Quantization`, `ONNX` |

---

## 🎨 시각적 워크플로우 (Visual Workflow)

```mermaid
sequenceDiagram
    participant D as DataPipeline
    participant M as Model(Blueprint)
    participant E as Engine(Trainer)
    
    rect rgb(240, 240, 240)
    Note over D, E: SETUP PHASE
    end
    D->>E: Loader 입고
    M->>E: 모델(GPU) 인스턴스화
    
    rect rgb(230, 250, 230)
    Note over D, E: LOOP PHASE
    end
    loop 각 배치(Batch)마다
        D->>M: Tensor 데이터 투입
        M->>E: 예측값(Logits) 반환
        E->>E: 오답 체크 (Loss)
        E->>M: 지능 업데이트 (Backprop)
    end
```

---

## 🚀 다음 단계 가이드
1.  **[실전 템플릿 복사하기](./03_Starter_Template.py)**: 위 구조가 녹아있는 황금 템플릿 코드를 확인하세요.
2.  **[트러블슈팅 가이드](./04_Troubleshooting.md)**: 설계가 꼬였을 때 해결하는 전문가의 노하우.

---
- **[이전으로 돌아가기](./00_A_to_Z_Pipeline.md)**
- **[메인 로드맵](../README.md)**
