# C01. MLP (Multi-Layer Perceptron) Deep Dive: 인공 신경망의 시조이자 기초

MLP는 인간의 뇌 신경세포를 모방한 인공 신경망의 가장 기본 형태입니다. '비트'가 컴퓨터의 기본이듯, MLP는 모든 딥러닝 모델의 기본 연산 단위인 '퍼셉트론'을 층층이 쌓아 복잡한 문제를 해결합니다.

---

## 1. 개요 및 역사 (Overview & History)

인공지능의 황금기와 암흑기를 모두 겪으며 발전해 온 MLP의 역사는 곧 딥러닝의 역사입니다.

- **1958년: 퍼셉트론(Perceptron)의 탄생**: 로젠블라트가 단층 신경망을 제안하며 최초의 학습 가능한 AI 모델이 등장했습니다.
- **1969년: 첫 번째 AI 암흑기**: XOR 문제(단순한 비선형 문제)를 해결할 수 없다는 수학적 증명으로 인해 연구가 10년 넘게 중단되었습니다.
- **1986년: 오차 역전파(Backpropagation)의 재발견**: 제프리 힌튼 등이 다층 신경망 학습 방법을 제시하며 암흑기를 끝내고 현대 딥러닝의 초석을 닦았습니다.
- **1998년: MNIST의 정복**: 얀 르쿤이 필기체 인식에 MLP와 CNN을 적용하며 실무적 가치를 증명했습니다.

---

## 2. 내부 구조 (Internal Architecture)

MLP는 입력층, 은닉층, 출력층이 '모두 연결된(Fully Connected)' 구조입니다.

| 레이어 유형 | 공식 및 동작 | 역할 |
|:---|:---|:---|
| **입력층 (Input)** | $X = [x_1, x_2, \dots, x_{784}]$ | $28 \times 28$ 이미지를 한 줄로 펼친 784개의 특징 수신. |
| **선형 레이어 (Linear)** | $Z = W \cdot X + b$ | 가중치($W$)와 편향($b$)을 곱하고 더해 데이터의 선형 결합 형성. |
| **활성화 (ReLU)** | $A = \max(0, Z)$ | 비선형성을 추가하여 모델이 복잡한 패턴(숫자의 곡선 등)을 배우게 함. |
| **출력층 (Output)** | $Y = \text{Softmax}(Z_{last})$ | 최종 10개 노드에서 각 숫자가 정답일 확률을 $0 \sim 1$로 출력. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

현대 딥러닝에서 MLP는 독립된 모델보다는 다른 복잡한 아키텍처의 **'최종 판단부(Head)'**로 사용됩니다.

- **LeNet-5 (1998)**: CNN의 시조이지만, 특징 추출 후 최종 분류는 3단의 MLP(Dense Layer)가 담당합니다.
- **WNN (Wide & Deep Learning)**: 선형 구조(Wide)와 심층 MLP(Deep)를 결합하여 추천 시스템의 핵심 모델이 되었습니다.
- **Linear Probing**: 최신 거대 언어 모델(LLM)이나 비전 모델이 학습이 잘 되었는지 평가할 때, 마지막에 간단한 MLP를 붙여 성능을 측정하는 표준 방식으로 쓰입니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1. **데이터 입력 및 직렬화**: 2D 이미지를 1D 벡터로 변환합니다.
2. **순전파 (Forward)**:
    - 784개 신호가 첫 번째 은닉층 가중치와 곱해져 새로운 특징으로 압축됩니다.
    - ReLU를 통해 의미 있는 신호만 거릅니다.
3. **오차 계산 (Loss)**: 실제 정답과 내 예측의 차이를 **Cross-Entropy**로 측정합니다.
4. **역전파 (Backprop)**: 오차를 뒤로 전달하며 각 가중치($W$)가 오차에 얼마나 기여했는지(미분) 계산합니다.
5. **가중치 업데이트**: Optimizer(Adam, SGD 등)를 사용하여 정답에 가까워지도록 가중치를 수정합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

MLP는 입력 데이터의 스케일에 매우 민감합니다.

1. **데이터 정규화 (Min-Max)**: $0 \sim 255$인 픽셀 값을 $0 \sim 1$로 변환해야 경사 하강법이 안정됩니다.
    - 👉 **관련 가이드**: [V7_02. 정형 데이터 고도화 스케일링](../../01_Data_Preprocessing/V7_02_%EC%A0%95%ED%98%95_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EA%B3%A0%EB%8F%84%ED%99%94_%EC%8A%A4%EC%BC%80%EC%9D%BC%EB%A7%81.md)
2. **형태 변환 (Flatten)**: 2D 구조를 1D로 바꾸는 텐서 연산이 필요합니다.
    - 👉 **관련 가이드**: [01_07. Tensor변환 및 데이터로드 최적화](../../01_Data_Preprocessing/06_Engineering_MLOps/01_07_Tensor%EB%B3%80%ED%99%98_%EB%B0%8F_%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A1%9C%EB%93%9C_%EC%B5%9C%EC%A0%81%ED%99%94.md)
3. **트러블 슈팅 가이드**: MLP 차원 불일치 및 기울기 소실 해결법.
    - 👉 **관련 가이드**: [T01. MLP 트러블 슈팅 가이드](../Troubleshooting_Guides/T01_MLP_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 프레임워크 가이드

MLP는 기초적인 모델이지만, PyTorch와 TensorFlow에서의 구현 디테일은 차이가 있습니다.

- **프레임워크 선택**: 연구용 직관적 코드가 필요하면 PyTorch를, 안정적인 배포가 필요하면 TensorFlow(Keras)를 추천합니다.
  - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **백본과의 연계**: 현대 딥러닝에서 MLP는 거대 모델(Backbone)의 마지막 분류층(Head)으로 쓰입니다.
  - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 고객 이탈 예측**: 고객의 이용 시간, 결제 금액 등의 수치 데이터를 입력받아 '이탈/유지'를 이진 분류합니다.
- **[Case 2] 제조 공정 수율 예측**: 센서 수치(온도, 압력 등)를 입력해 최종 완제품의 양품 여부를 판단합니다.
- **[Input/Output 형태]**:
  - **In**: `[나이, 가입기간, 평균결제액]`
  - **Out**: `0.85` (확률값 0~1)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)

```python
# MLP 기초 구조 (PyTorch)
class SimpleMLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(784, 128) # 입력 784 -> 은닉 128
        self.fc2 = nn.Linear(128, 10)  # 은닉 128 -> 출력 10 (0~9)

    def forward(self, x):
        x = x.view(-1, 784)            # Flatten
        x = torch.relu(self.fc1(x))    # ReLU 활성화
        x = self.fc2(x)                # 최종 출력
        return x
```

### 🎨 알고리즘 흐름도 (Flowchart)

```mermaid
graph TD
    In[28x28 Image] --> Flat[Flatten: 784 Vector]
    Flat --> W1[W1*X + b1]
    W1 --> R1[ReLU]
    R1 --> W2[W2*A1 + b2]
    W2 --> Soft[Softmax]
    Soft --> Out[Prob: 0~9]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]

"784개의 작은 점들이 각자 '나는 이 숫자인 것 같아요!'라고 외칠 때, 그들의 목소리를 가중치($W$)로 조율하여 가장 큰 소리를 내는 숫자를 정답으로 고르는 **다수결 투표 시스템**과 같습니다."

---

- **[다음 장으로: CNN (C02)](C02_CNN_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
