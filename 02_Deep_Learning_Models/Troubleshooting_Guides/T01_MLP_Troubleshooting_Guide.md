# T01. MLP 트러블 슈팅 가이드 (MLP Troubleshooting Guide)

> [!NOTE]
> MLP(Multi-Layer Perceptron)는 모든 딥러닝의 기본입니다. 하지만 층이 깊어질수록 **'기울기 소실'**이 발생하고, 파라미터 설정을 잘못하면 아예 학습이 시작되지 않기도 합니다.

---

## 🔍 Step 1. 파라미터 핀포인트 사전

`nn.Linear(in_features, out_features, bias=True)`

| 파라미터 | 상세 역할 | 실전 팁 |
|:---:|:---|:---|
| **in_features** | 입력받는 특징(Column)의 개수 | 데이터셋의 컬럼 수와 정확히 일치해야 합니다. (첫 레이어 한정) |
| **out_features** | 출력하려는 뉴런의 개수 | 모델의 '표현력'을 결정합니다. 보통 512, 1024 등 2의 거듭제곱을 선호합니다. |
| **bias** | 편향(Offset) 사용 여부 | 기본값은 `True`입니다. BatchNorm을 쓸 때는 `False`로 두기도 합니다. |

---

## 2. 핵심 로직 이해 (Internal Logic)

- **Linear Map ($y = wx + b$)**: 입력 신호를 가중치와 곱하고 편향을 더해 선형 변환합니다.
- **Activation Function**: `ReLU` 등을 사용하여 비선형성을 부여, 복잡한 데이터 패턴을 학습합니다.
- **Multi-layering**: 층을 위로 쌓으면서 더 고차원적인 특징(Feature)을 계층적으로 이해합니다.

---

## 📏 Step 2. 입력 데이터 및 차원 에러 해결

### 1. "Flattening"의 누락
- **현상**: `RuntimeError: size mismatch, m1: [Batch x 28 x 28], m2: [784 x 10]`
- **원인**: 2차원 이미지 데이터($28 \times 28$)를 1차원 MLP 입력($784$)으로 펴주지 않았을 때 발생합니다.
- **해결**: 레이어 진입 전 `x = x.view(x.size(0), -1)` 또는 `nn.Flatten()`을 추가하세요.

### 2. 마지막 출력층의 활성화 함수 실수
- **현상**: 이진 분류인데 출력이 음수가 나오거나, 다중 분류인데 합이 1이 아님.
- **원인**: 마지막 층에 부적절한 활성화 함수를 썼거나, 손실 함수와 중복 적용됨.
- **해결**:
    - **이진 분류**: `nn.Sigmoid()` 사용 + `BCELoss`
    - **다중 분류**: 활성화 함수 없음 + `CrossEntropyLoss` (파이토치는 이 안에 Softmax가 숨어 있습니다!)

---

## 📉 Step 3. 학습 정체 및 수렴 문제

### 1. 기울기 소실 (Vanishing Gradient)
- **증상**: 층이 깊어질수록 앞쪽 레이어 가중치가 전혀 안 변하고 Loss가 매우 천천히 줄어듦.
- **원인**: `Sigmoid`나 `Tanh`를 너무 많이 써서 미분값이 0에 수렴함.
- **해결**: 은닉층에서는 무조건 **`nn.ReLU()`** 또는 `nn.GELU()`를 사용하세요.

### 2. 나쁜 초기화 (Bad Initialization)
- **증상**: 학습 시작 시 Loss가 너무 크거나, 처음부터 `NaN`이 발생함.
- **해결**: 가중치 초기화 함수를 명시적으로 적용하세요.
    - `nn.init.xavier_normal_(layer.weight)` (Sigmoid/Tanh용)
    - `nn.init.kaiming_normal_(layer.weight)` (ReLU용 - 강력 권장)

---

## 💻 Step 4. 실전 최적화 트러블

### 1. 배정규화(BatchNorm)의 누락
- **증상**: 데이터 분포가 조금만 바뀌어도 모델이 요동침.
- **해결**: `Linear` ➜ **`BatchNorm1d`** ➜ `ReLU` 순서로 배치하세요. 학습이 훨씬 안정되고 빨라집니다.

---

## 📌 모델별 필수 전처리 마스터 (Pre-processing Essentials)

MLP는 모든 특징(Column)을 동등하게 입력으로 받으므로, 컬럼 간의 '수치 스케일'을 맞추는 것이 절대적으로 중요합니다.

### 🍱 자료 자료형별 처리 방식
| 데이터 유형 | 핵심 전처리 (Preprocessing) | 주요 포인트 |
|:---:|:---|:---|
| **수치형 (Continuous)** | **Standardization / MinMax** | 모든 컬럼의 범위를 일시화(0~1 또는 평균0, 분산1)하십시오. 그렇지 않으면 단위가 큰 컬럼이 학습을 독점합니다. |
| **범주형 (Categorical)** | **One-Hot Encoding** | 범주형 데이터를 단순 숫자로 바꾸지 말고(Label Encoding), 각 항목을 별도의 컬럼으로 펼치십시오. |
| **이미지 데이터** | **Flattening** | 이미지를 MLP에 넣을 때는 $H \times W$ 크기를 1차원 벡터로 '일렬로 펴서' 넣어야 합니다. |

### 🔗 관련 전처리 라이브러리 (Pre-Treat Links)
1.  **데이터 스케일링**: MLP 학습 안정성의 90%를 결정하는 필수 기술입니다.
    - 👉 **가이드**: [01_03. 데이터 스케일링 및 가공 기법](../../01_Data_Preprocessing/01_03_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%8A%A4%EC%BC%80%EC%9D%BC%EB%A7%81_%EB%B0%8F_%EA%B0%80%EA%B3%B5_%EA%B8%B0%EB%B2%95.md)
2.  **결측치 및 이상치 처리**: MLP는 이상치에 매우 민감하므로 사전 정제가 필수입니다.
    - 👉 **가이드**: [01_04. 결측치 및 이상치 탐지/처리](../../01_Data_Preprocessing/01_04_%EA%B2%B0%EC%B8%A1%EC%B9%98_%EB%B0%8F_%EC%9D%B4%EC%83%81%EC%B9%98_%ED%83%90%EC%A7%80_%EB%B0%8F_%EC%B2%98%EB%A6%AC.md)
3.  **데이터 임포트 기초**: 대량의 정형 데이터를 읽어 모델에 공급하는 기초 지식입니다.
    - 👉 **가이드**: [01_01. 기본적인 데이터 임포트](../../01_Data_Preprocessing/01_01_%EA%B8%B0%EB%B3%B8%EC%A0%81%EC%9D%B8_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%9E%84%ED%8F%AC%ED%8A%B8.md)

---

## ✅ Step 5. 실전 디버깅 체크리스트

1. [ ] 입력층의 `in_features`가 데이터 컬럼 수와 맞는가?
2. [ ] 마지막 출력층 뉴런 수가 분류 클래스 수와 일치하는가?
3. [ ] ReLU를 은닉층에 사용했는가? (Sigmoid는 지양)
4. [ ] `CrossEntropyLoss` 사용 시 마지막에 Softmax를 중복해서 걸지 않았는가?
5. [ ] **`Batch Normalization`**을 추가하여 학습 속도를 높였는가?

---
- **[이전 장으로: MLP 개념 학습 (C01)](../Chapters/C01_MNIST_MLP_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
