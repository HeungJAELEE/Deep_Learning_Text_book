# T08. EfficientNet & MobileNet 트러블 슈팅 및 전처리 가이드

모바일 기기나 저전력 환경에서도 고성능을 내기 위해 설계된 '경량화' 모델들입니다. 모델마다 최적화된 입력 크기가 다르므로, 전처리의 정밀함이 전체 성능을 결정합니다.

---

## 🔍 Step 1. 파라미터 핀포인트 사전

| 파라미터 | 상세 역할 | 실전 팁 |
|:---:|:---|:---|
| **Depthwise Conv** | 채널별로 따로 필터를 적용 | 연산량을 획기적으로 줄여 모바일 기기에서도 실시간 추론이 가능하게 합니다. |
| **Separable Conv** | Depthwise 후 Pointwise(1x1) 수행 | 모델의 크기를 작게 유지하면서도 복잡한 특징을 배울 수 있게 합니다. |
| **Compound Scaling** | 깊이/너비/해상도를 동시 조절 | EfficientNet의 핵심으로, 한 가지만 키우는 것보다 세 요소를 균형 있게 키울 때 효율이 높습니다. |
| **Resolution (R)** | 모델별 권장 입력 이미지 크기 | B0(224), B1(240)... 등으로 버전마다 다르므로 반드시 확인 후 리사이즈해야 합니다. |

---

## 2. 핵심 로직 이해 (Internal Logic)

- **MobileNet**: **Depthwise Separable Convolution**을 사용하여 연산량을 일반 CNN의 1/9 정도로 줄였습니다.
- **EfficientNet**: **Compound Scaling** 기법을 사용하여 네트워크의 깊이(Depth), 너비(Width), 해상도(Resolution)를 균형 있게 키워 효율적인 성능을 냅니다.
- **Squeeze-and-Excitation (SE)**: 중요한 특징 채널에만 더 큰 가중치를 주는 '집중' 메커니즘이 포함되어 있습니다.

---

## 📐 Step 2. 주요 트러블 슈팅 (Troubleshooting)

### ❓ 현상 1: ResNet 등 무거운 모델보다 정확도가 유독 낮게 나옵니다
- **원인**: **입력 해상도(Resolution) 불일치**.
- **해결**:
    - EfficientNet은 B0부터 B7까지 각 모델별로 지정된 입력 크기(224, 240, 260... 600)가 정해져 있습니다. 이 공식을 어기고 일괄적으로 224로 맞추면 경량화 모델 고유의 필터 성능이 발휘되지 않습니다.

### ❓ 현상 2: 모델은 가벼운데 실제 추론 속도가 생각보다 느려요
- **원인**: **CPU/GPU 병목** 및 DataLoader 속도 지연.
- **해결**:
    - 연산 자체가 가볍기 때문에, 하드웨어가 데이터를 가져오는 속도가 오히려 모델 속도를 못 따라가는 경우가 많습니다. `DataLoader`의 `num_workers`와 `pin_memory` 옵션을 조정하십시오.

---

## 📌 모델별 필수 전처리 마스터 (Pre-processing Essentials)

경량화 모델은 자원을 아껴 쓰기 위해 매우 '까다로운' 입력 조건을 가집니다.

### 🍱 자료 자료형별 처리 방식
| 데이터 유형 | 핵심 전처리 (Preprocessing) | 주요 포인트 |
|:---:|:---|:---|
| **고정 해상도 이미지** | **Exact Crop & Resize** | 모델 버전에 맞는 정확한 픽셀 크기(B0: 224, B4: 380 등)를 맞추십시오. |
| **자원 제약 환경** | **Mixed Precision (FP16)** | 전처리 후 텐서를 16비트로 변환하여 메모리 사용량을 절반으로 줄이십시오. |
| **추론 최적환** | **ONNX / TensorRT 변환** | 훈련이 끝나면 전처리 로직까지 포함하여 실행 파일 형태로 컴파일하십시오. |

### 🔗 관련 전처리 라이브러리 (Pre-Treat Links)
1.  **데이터 로드 최적화**: 경량화 모델의 처리 속도를 뒷받침할 데이터 로딩 팁입니다.
    - 👉 **가이드**: [01_07. Tensor변환 및 데이터로드 최적화](../../01_Data_Preprocessing/01_07_Tensor%EB%B3%80%ED%99%98_%EB%B0%8F_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%B5%9C%EC%A0%81%ED%99%94.md)
2.  **경량화 및 가속화**: 훈련된 모델을 현장 기기에 배포할 때 필수적인 단계입니다.
    - 👉 **가이드**: [03_03. ONNX 및 TensorRT를 통한 가속화](../../01_Data_Preprocessing/03_03_ONNX_TensorRT%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B0%94%EB%A1%A0_%EA%B0%80%EC%86%8D%ED%99%94_%EB%B0%8F_%EC%96%91%EC%9E%90%ED%99%94.md)
3.  **메모리 최적화**: 훈련 과정에서 GPU 메모리를 아껴 더 큰 배치를 쓸 수 있게 해줍니다.
    - 👉 **가이드**: [03_02. Mixed Precision 학습 가속화](../../01_Data_Preprocessing/06_Engineering_MLOps/03_02_Mixed_Precision_%ED%95%99%EC%8A%B5_%EA%B0%80%EC%86%8D%ED%99%94_%EB%B0%8F_%EB%A9%94%EB%AA%A8%EB%A6%AC_%EC%A0%88%EC%95%BD.md)

---

## ✅ Step 5. 실전 디버깅 체크리스트

1. [ ] 사용 중인 모델 버전(B0~B7 등)에 맞는 **정확한 입력 해상도**를 설정했는가?
2. [ ] ImageNet 가중치 사용 시, **표준 정규화 값**(0.485, 0.456, 0.406)을 사용했는가?
3. [ ] 배포 환경(Mobile/Edge)에 맞춰 **TFLite/ONNX/TensorRT 변환**을 검토했는가?
4. [ ] 데이터 로딩 속도가 모델 연산 속도를 발목 잡지 않도록 **DataLoader를 최적화**했는가?
5. [ ] **Mixed Precision (FP16)**을 통해 메모리 효율과 학습 속도를 모두 잡았는가?

---

## 💡 전문가의 한 줄 팁
> "경량화 모델을 현업에 적용할 때는 ImageNet 가중치로 전이 학습(Transfer Learning)을 하는 것이 정석입니다. 이때, 전처리에 사용하는 `Mean`과 `Std` 값도 반드시 ImageNet의 표준값(0.485, 0.456, 0.406)을 사용하세요."

---
- **[이전 장으로: EfficientNet/MobileNet 개념 학습 (C08)](../Chapters/C08_EfficientNet_MobileNet_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
