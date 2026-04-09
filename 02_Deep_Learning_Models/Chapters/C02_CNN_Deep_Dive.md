# C02. CNN (Convolutional Neural Network) Deep Dive: 이미지의 공간 정보를 포착하는 핵심 기술

합성곱 신경망(CNN)은 데이터의 공간적 구조를 보존하며 특징을 추출하는 모델입니다. 인간의 시각 시스템이 사물을 인식하는 방식(부분적 특징 → 전체 형상)을 모방하여, 비전 분야에서 압도적인 성능을 발휘합니다.

---

## 1. 개요 및 역사 (Overview & History)

CNN은 단순한 알고리즘을 넘어, 생물학적 원리와 수학적 기법이 결합된 결과물입니다.

- **1960년대: 생물학적 영감**: 휴블(Hubel)과 위젤(Wiesel)이 고양이의 시각 피질 실험을 통해 특정 방향의 선에만 반응하는 '단순 세포'와 '복잡 세포'의 존재를 발견했습니다.
- **1980년: 네오코그니트론(Neocognitron)**: 후쿠시마 구니히코가 시각 피질 구조를 모방하여 최초의 CNN 아키텍처인 네오코그니트론을 제안했습니다.
- **1998년: LeNet-5**: 얀 르쿤(Yann LeCun)이 우체국의 수표 필기체 인식을 위해 현대적인 CNN 구조(Conv-Pool-FC)를 정립했습니다.
- **2012년: AlexNet과 딥러닝 붐**: ImageNet 대회에서 AlexNet이 압도적인 성능으로 우승하며, GPU를 활용한 현대적 딥러닝 시대가 개진되었습니다.

---

## 2. 내부 구조 (Internal Architecture)

CNN은 이미지의 픽셀 간 상관관계를 학습하기 위해 특수한 레이어들을 사용합니다.

| 레이어 유형 | 동작 원리 | 상세 설명 |
|:---|:---|:---|
| **Convolution (합성곱)** | **필터 연산** | 가로/세로 특징을 잡는 '돋보기(Kernel)'가 이미지를 훑으며 특징 맵(Feature Map) 생성. |
| **Padding (패딩)** | **테두리 확장** | 필터 연산 시 외곽 정보 소실을 막기 위해 0으로 테두리를 두름 (Zero-padding). |
| **Pooling (풀링)** | **정보 요약** | 일정 영역에서 최댓값(Max)을 뽑아 데이터 크기를 줄이고 변동성에 강한 모델 생성. |
| **Flatten & FC** | **최종 의사결정** | 추출된 특징들을 한 줄로 세워 마지막 분류(Softmax) 수행. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

CNN은 성능을 높이기 위해 끊임없이 진화해 온 가장 성숙한 모델 군입니다.

- **VGGNet (2014)**: $3 \times 3$ 작은 필터를 깊게 쌓는 것만으로도 성능이 비약적으로 향상됨을 증명했습니다.
- **GoogLeNet/Inception (2014)**: 다양한 크기의 필터를 병렬로 사용하여 연산 효율성을 극대화했습니다.
- **ResNet (2015)**: **Skip Connection**을 도입하여 152층 이상의 깊은 네트워크 학습을 가능케 한 혁신적 모델입니다. (→ C05에서 상세 분석)

---

## 4. 동작 절차 (Step-by-Step Procedure)

1.  **입력**: $224 \times 224$ 크기의 RGB 3채널 이미지가 들어옵니다.
2.  **초기 특징 추출 (Low-level)**: 얇은 필터들이 선, 점, 색상 경계 등 아주 단순한 정보를 먼저 찾습니다.
3.  **깊은 특징 형성 (High-level)**: 층이 깊어질수록 눈, 코, 바퀴 등의 복잡한 형태 정보를 종합합니다.
4.  **전역 특성 요약**: 마지막 풀링 계층에서 사진 전체의 분위기를 요약한 벡터를 만듭니다.
5.  **결과 출력**: "이 사진은 95% 확률로 결함 상태입니다"와 같은 최종 분류를 수행합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1.  **이미지 리사이징 및 규격화**: 모델이 고정된 크기만 처리할 수 있으므로 리사이징이 필수입니다.
    - 👉 **관련 가이드**: [02_02. 비전 데이터 전처리](../../01_Data_Preprocessing/02_02_%EB%B9%84%EC%A0%84_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC.md)
2.  **데이터 입출력 최적화**: GPU 학습 효율을 위해 DataLoader 설정을 최적화해야 합니다.
3.  **트러블 슈팅 가이드**: 구현 시 발생하는 차원 에러 및 학습 정체 해결법.
    - 👉 **관련 가이드**: [T02. CNN 트러블 슈팅 가이드](../Troubleshooting_Guides/T02_CNN_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 백본 추천

실전 비전 프로젝트에서는 CNN을 직접 설계하기보다 성능이 검증된 **백본(Backbone)**을 불러와 사용합니다.

- **추천 백본**:
    - **입문/안정**: **ResNet-50** (가장 안정적인 수렴 성능)
    - **고효율/모바일**: **EfficientNet-B0** (적은 파라미터로 높은 성능)
    - **최신/최강**: **ConvNeXt** (최신 CNN 기법의 집대성)
- **가이드 연결**:
    - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)** (Torchvision 활용)
    - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**
- **배포 및 최적화**:
    - 👉 **[H04. ONNX Interoperability Guide](../Guides/H04_ONNX_Interoperability_Guide.md)** (성능 가속 및 타 프레임워크 이식)

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 부품 결함 검출**: 카메라로 찍은 부품 사진에서 미세한 스크래치나 균열을 실시간으로 분류합니다.
- **[Case 2] 의료 영상 진단**: X-ray나 MRI 사진을 보고 질환 여부를 판독 보조합니다.
- **[Input/Output 형태]**:
    - **In**: `[Batch, 3, 224, 224]` (이미지 텐서)
    - **Out**: `[Normal, Defect]` (이진 분류 결과)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)
```python
# CNN 표준 구조 (PyTorch)
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        # 3채널 입력 -> 16필터 특징 추출
        self.conv1 = nn.Conv2d(3, 16, kernel_size=3, padding=1)
        # 2배 정보 압축
        self.pool = nn.MaxPool2d(2, 2)
        # 최종 분류기
        self.fc = nn.Linear(16 * 112 * 112, 10) 

    def forward(self, x):
        x = self.pool(torch.relu(self.conv1(x)))
        x = x.view(x.size(0), -1) # Flatten
        x = self.fc(x)
        return x
```

### 🎨 알고리즘 흐름도 (Flowchart)
```mermaid
graph TD
    Img[RGB Image] --> Conv[Conv Layers: 특징 추출]
    Conv --> Pool[Pooling: 요약 및 중복 제거]
    Pool --> GAP[Global Avg Pool]
    GAP --> Classifier[FC Layer / Softmax]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]
"사진 속에서 '고양이 귀의 뾰족함'이나 '자동차 바퀴의 둥금' 같은 특정 모양만 찾아내는 **수천 개의 돋보기(Filter)**를 들고 사진 구석구석을 수사하는 **디지털 명탐정**과 같습니다."

---
- **[다음 장으로: RNN/LSTM (C03)](C03_RNN_LSTM_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
