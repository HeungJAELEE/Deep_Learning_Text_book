# T05. ResNet/DenseNet 트러블 슈팅 가이드 (ResNet/DenseNet Troubleshooting Guide)

> [!NOTE]
> 50층, 100층 이상의 깊은 모델을 가능하게 한 핵심은 **'지름길(Skip Connection)'**입니다. 하지만 이 지름길에서 차원이 어긋나거나, 불필요하게 복잡한 연산이 걸리면 모델 성능이 오히려 떨어집니다.

---

## 🔍 Step 1. 파라미터 핀포인트 사전

### 1. Residual Block (ResNet)
| 파라미터 | 상세 역할 | 실전 팁 |
|:---:|:---|:---|
| **stride=2** | 이미지 크기를 절반으로 줄임 | 다운샘플링 시 핵심입니다. 이때 '지름길'의 차원도 같이 줄여야 합니다. |
| **expansion** | Bottleneck 구조에서 채널 확장 비율 | ResNet-50 이상에서는 출력 채널을 입력의 4배로 늘려 성능을 극복합니다. |

### 2. Dense Block (DenseNet)
| 파라미터 | 상세 역할 | 실전 팁 |
|:---:|:---|:---|
| **Growth Rate ($k$)** | 각 레이어에서 새로 생성할 채널 수 | DenseNet의 핵심입니다. 보통 12, 32 같이 작은 값을 써서 채널 폭주를 막습니다. |
| **Compression** | Transition Layer에서 채널을 줄이는 비율 | 모델이 너무 뚱뚱해지지 않게 0.5 정도로 설정하여 가라앉힙니다. |

---

## 2. 핵심 로직 이해 (Internal Logic)

- **Residual Connection (Skip)**: 레이어의 입력을 출력에 직접 더해 '기울기 소실' 문제를 해결하고 아주 깊은 망 학습을 가능케 합니다.
- **Feature Reuse (DenseNet)**: 모든 이전 레이어의 특징 맵을 이후 레이어의 입력으로 연결(Concatenation)하여 정보 흐름을 극대화합니다.
- **Global Average Pooling**: 마지막 특징 맵들의 평균값만 사용하여 파라미터 수를 획기적으로 줄이고 과적합을 방지합니다.

---

## 📏 Step 2. 지름길(Skip Connection) 차원 에러

### 1. "Identity mapping mismatch"
- **현상**: `RuntimeError: The size of tensor a (64) must match the size of tensor b (128)`
- **원인**: $Input + F(x)$ 연산을 하려는데, 지름길(Input)과 컨볼루션 결과($F(x)$)의 채널 수가 다를 때 발생합니다.
- **해결**: 
    - 채널이 다를 경우 지름길 쪽에도 **$1 \times 1$ Convolution**을 달아서 채널 수를 맞춰주세요 (Projection Shortcut).
    - 스트라이드가 2라면 지름길 쪽도 스트라이드 2를 줘서 가로세로 크기를 맞춰야 합니다.

### 2. DenseNet 채널 폭주 (Memory Issue)
- **원인**: 앞쪽 레이어의 결과를 뒤쪽에서 계속 쌓기(Concat) 때문에 채널 수가 기하급수적으로 늘어남.
- **해결**: `Transition Layer`에서 $1 \times 1$ Conv와 Pooling을 적절히 섞어 채널 수를 주기적으로 청소(압축)해 주세요.

---

## 📉 Step 3. 학습 및 수렴 문제

### 1. Degradation Problem (성능 저하)
- **증상**: 층을 더 쌓았는데 오히려 얕은 모델보다 Train Loss가 높음.
- **원인**: 지름길이 없으면 정보 전달이 안 됨.
- **해결**: Skip Connection이 정확하게 합산(`+`)되고 있는지, 활성화 함수 이전에 합쳐지고 있는지 확인하세요.

### 2. "Vanishing Batchnorm Statistics"
- **현상**: 배치 사이즈가 너무 작으면(`batch=2` 등) 성능이 급락함.
- **해결**: ResNet처럼 깊은 모델은 BatchNorm 의존도가 높습니다. 최소 16 이상의 배치를 확보하거나, 불가능하면 **GroupNorm**으로 교체하세요.

---

## 💻 Step 4. 실전 최적화 트러블

### 1. Global Average Pooling (GAP)의 활용
- **문제**: 마지막에 `Flatten`을 쓰면 파라미터가 너무 많아져 메모리가 터짐.
- **해결**: 마지막 가로세로를 $1 \times 1$로 평균 내버리는 **GAP**를 사용하세요. 가중치 수는 줄이면서 성능은 유지됩니다.

---

## 📌 모델별 필수 전처리 마스터 (Pre-processing Essentials)

깊은 모델일수록 입력 데이터의 '표준'을 지키는 것이 중요합니다. 특히 전이 학습(Transfer Learning) 시 사전 학습된 통계값을 따라야 합니다.

### 🍱 자료 자료형별 처리 방식
| 데이터 유형 | 핵심 전처리 (Preprocessing) | 주요 포인트 |
|:---:|:---|:---|
| **사전 학습용 이미지** | **ImageNet Normalization** | Mean=[0.485, 0.456, 0.406], Std=[0.229, 0.224, 0.225] 값을 사용하여 정규화하십시오. |
| **다양한 크기 이미지** | **Resizing & CenterCrop** | 모델이 요구하는 고정 크기(예: 224x224)로 맞추되, 이미지의 비율이 깨지지 않게 크롭(Crop)하십시오. |
| **대규모 데이터셋** | **Efficient Loading** | 모델이 깊어 연산이 많으므로, GPU가 놀지 않도록 `num_workers`와 `pin_memory` 옵션을 최적화하십시오. |

### 🔗 관련 전처리 라이브러리 (Pre-Treat Links)
1.  **비전 데이터 전처리**: 실무에서 가장 많이 쓰이는 ResNet 계열을 위한 표준 전처리입니다.
    - 👉 **가이드**: [02_02. 비전 데이터 전처리](../../01_Data_Preprocessing/02_02_%EB%B9%84%EC%A0%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC.md)
2.  **데이터 저장 및 압축**: 딥 모델 학습을 위한 고속 입출력 기술입니다.
    - 👉 **가이드**: [01_05. 데이터 저장 및 압축](../../01_Data_Preprocessing/01_05_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%80%EC%9E%A5_%EB%B0%8F_%EC%95%91%EC%B6%95.md)
3.  **성능 평가 기초**: 깊은 망의 분류 성능을 정확히 측정하는 지표들입니다.
    - 👉 **가이드**: [02_01. 시각 인식 성능 평가](../../01_Data_Preprocessing/02_01_%EC%8B%9C%EA%B0%81_%EC%9D%B8%EC%8B%9D_%EC%84%B1%EA%B0%84_%ED%8F%89%EA%B0%80.md)

---

## ✅ Step 5. 실전 디버깅 체크리스트

1. [ ] ResNet 지름길(Shortcut)에서 $1 \times 1$ Conv 처리가 누락되지 않았는가?
2. [ ] 다운샘플링 시 지름길의 스트라이드가 레이어와 일치하는가?
3. [ ] DenseNet의 `Growth Rate`가 너무 커서 메모리를 점유하지 않는가?
4. [ ] 모델 깊이에 맞는 `expansion` 비율을 적용했는가?
5. [ ] **Skip Connection** 합산 시 `inplace=True`인 ReLU를 주의했는가? (합산 전 값이 변하면 안 됨)

---
- **[이전 장으로: ResNet/DenseNet 개념 학습 (C05)](../Chapters/C05_ResNet_DenseNet_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
