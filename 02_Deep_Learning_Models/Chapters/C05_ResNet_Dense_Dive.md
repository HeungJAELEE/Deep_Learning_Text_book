# C05. ResNet & DenseNet Deep Dive: 깊이의 한계를 넘는 혁신적 연결

전통적인 CNN은 층이 깊어질수록 학습이 오히려 안 되는 '기울기 소실(Vanishing Gradient)' 문제를 겪었습니다. ResNet과 DenseNet은 특수한 '연결 방식'을 통해 수백 층의 깊은 신경망을 가능케 한 현대 비전 모델의 표준입니다.

---

## 1. 개요 및 역사 (Overview & History)

깊은 모델이 항상 좋은 것은 아니라는 편견을 깨뜨린 두 모델입니다.

- **2015년: ResNet(Residual Network)의 혁명**: MS Research의 Kaiming He 등이 제안했습니다. 152층의 깊이로 ImageNet 대회에서 우승하며, 인간의 인지 능력을 뛰어넘는 오차율(3.57%)을 기록했습니다.
- **2017년: DenseNet(Densely Connected Network)**: 황가오(Gao Huang) 등이 제안했습니다. 모든 레이어를 서로 연결하여 파라미터 수를 줄이면서도 성능을 높이는 '피처 재사용(Feature Reuse)'의 극의를 보여주었습니다.

---

## 2. 내부 구조 (Internal Architecture)

두 모델의 핵심은 '지름길(Shortcut)'입니다.

| 모델 | 핵심 메커니즘 | 상세 설명 |
|:---|:---|:---|
| **ResNet** | **Skip Connection (지름길)** | 입력 $x$를 몇 층 건너뛰어 출력에 더해줌($x + F(x)$). "변화량(잔차)"만 학습하도록 유도. |
| **DenseNet** | **Dense Connection (밀집 연결)** | 모든 이전 레이어의 특징 맵을 현재 레이어의 입력으로 쌓음(Concatenate). 특징을 최대한 재사용. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

오늘날 대부분의 비전 모델은 이 두 모델의 유전자를 가지고 있습니다.

- **ResNet-18/50/101**: 레이어 수에 따른 표준 라인업으로, 현재까지도 전이 학습(Transfer Learning)의 가장 대중적인 백본입니다.
- **ResNeXt (2017)**: ResNet에 Inception의 병렬 연산 개념을 더해 더 강력한 성능을 냈습니다.
- **Dual Path Network (DPN)**: ResNet의 효율성과 DenseNet의 특징 추출 능력을 결합한 하이브리드 모델입니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1.  **입력**: 고해상도 이미지가 입력됩니다.
2.  **잔차 학습 (ResNet)**: 층을 지날 때마다 "이전 상태에서 무엇이 바뀌었는가?"에 집중하여 정보를 갱신합니다.
3.  **특징 누적 (DenseNet)**: 앞단에서 찾은 선, 면의 정보를 끝단까지 그대로 전달하여 정보 손실을 최소화합니다.
4.  **전역 요약**: 수많은 특징들 중 가장 중요한 것만 골라내어 최종 판단을 내립니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1.  **이미지 정규화 및 Z-Score**: 깊은 모델일수록 입력 값의 분포가 안정되어야 학습이 잘 됩니다.
    - 👉 **관련 가이드**: [01_24. 이미지 정규화 및 Z-Score](../../01_Data_Preprocessing/01_24_%EC%9D%B4%EB%AF%B8%EC%A7%80_%EC%A0%95%EA%B7%9C%ED%99%94_%EB%B0%8F_Z-Score.md)
2.  **데이터 입출력 최적화**: 레이어가 많아 학습 속도가 느려질 수 있으므로 DataLoader 최적화가 필수적입니다.
    - 👉 **관련 가이드**: [01_07. Tensor변환 및 데이터로드 최적화](../../01_Data_Preprocessing/01_07_Tensor%EB%B3%80%ED%99%98_%EB%B0%8F_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%B5%9C%EC%A0%81%ED%99%94.md)
3.  **트러블 슈팅 가이드**: 지름길(Skip Connection) 차원 오류 해결 및 학습 안정화.
    - 👉 **관련 가이드**: [T05. ResNet/DenseNet 트러블 슈팅 가이드](../Troubleshooting_Guides/T05_ResNet_DenseNet_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 백본 활용

ResNet은 오늘날 모든 비전 모델(YOLO, U-Net, CLIP 등)의 **표준 백본(Standard Backbone)**으로 사용됩니다.

- **실무 권장 사항**: ResNet을 직접 코딩하여 사용하기보다는, 거대 데이터로 사전 학습된 가중치를 불러와 사용하는 '전이 학습'이 기본입니다.
- **가이드 연결**:
    - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)** (timm 및 torchvision 활용법)
    - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**
- **프레임워크 비교**: 
    - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 얼굴 인식 시스템**: 수천 명의 얼굴을 구별해야 하는 고난도 작업에서 깊은 ResNet이 미세한 차이를 잡아냅니다.
- **[Case 2] 정밀 부품 판독**: 복잡한 회로 패턴 등 고차원 특징이 중요한 검사 장비의 백본으로 사용됩니다.
- **[Input/Output 형태]**:
    - **In**: `[224, 224, 3]` (이미지)
    - **Out**: `[Classes]` (수천 개의 클래스 중 하나)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)
```python
# ResNet의 핵심: Skip Connection
class ResidualBlock(nn.Module):
    def __init__(self, in_planes, planes):
        super().__init__()
        self.conv = nn.Sequential(
            nn.Conv2d(in_planes, planes, kernel_size=3, padding=1),
            nn.BatchNorm2d(planes), nn.ReLU(),
            nn.Conv2d(planes, planes, kernel_size=3, padding=1),
            nn.BatchNorm2d(planes)
        )

    def forward(self, x):
        # 출력 = (입력 x) + (레이어 연산 F(x))
        return torch.relu(x + self.conv(x))
```

### 🎨 알고리즘 흐름도 (Flowchart)
```mermaid
graph TD
    In[Input x] --> Conv[Weight Layer]
    Conv --> ReLU[ReLU]
    ReLU --> Conv2[Weight Layer]
    In -- Skip Connection --> Add[Addition: x + Fx]
    Conv2 --> Add
    Add --> Out[Output]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]
- **ResNet**: "공부가 너무 어려워지면 **정답지(입력)**를 옆에 두고 틀린 부분만 고쳐나가는 **오답 노트 학습법**과 같습니다."
- **DenseNet**: "앞에서 배운 내용을 잊지 않도록 **모든 교과서 내용을 한 권에 계속 누적**해서 읽는 **지독한 복습광**과 같습니다."

---
- **[다음 장으로: YOLO (C06)](C06_YOLO_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
