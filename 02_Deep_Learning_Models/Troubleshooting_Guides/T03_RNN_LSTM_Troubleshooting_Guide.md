# T03. RNN/LSTM 트러블 슈팅 가이드 (RNN Troubleshooting Guide)

> [!NOTE]
> 시계열(RNN/LSTM) 모델은 데이터의 **'순서'**와 **'상태(State)'**를 관리해야 하므로, 데이터의 차원이 하나 더 많습니다. "왜 차원 에러가 날까?"와 "왜 학습이 안 될까?"에 대한 답을 담았습니다.

---

## 🔍 Step 1. 파라미터 핀포인트 사전

`nn.LSTM(input_size, hidden_size, num_layers, batch_first=True, ...)`

| 파라미터 | 상세 역할 | 실전 팁 |
|:---:|:---|:---|
| **input_size** | 한 시점($t$)에 들어가는 특징(Feature) 수 | 단어 임베딩 차원이나 센서의 채널 수를 의미합니다. |
| **hidden_size** | 모델이 내부적으로 기억할 '기억 저장소' 크기 | 너무 작으면 정보를 잃고, 너무 크면 과적합이 발생합니다. (보통 64, 128, 256) |
| **num_layers** | LSTM을 몇 층으로 쌓을 것인가? | 2층 이상 쌓을 때 `dropout`을 설정하면 더 정교한 학습이 가능합니다. |
| **batch_first** | 데이터 차원 순서를 어떻게 할 것인가? | **반드시 `True`로 설정하세요.** (익숙한 `[Batch, Length, Dim]` 구조가 됩니다.) |
| **bidirectional** | 양뱡향성 (과거와 미래를 모두 볼지) | `True`로 주면 `hidden_size`가 실제로는 2배가 됨을 주의하세요! |

---

## 2. 핵심 로직 이해 (Internal Logic)

- **Hidden State ($h_t$)**: 이전 시점까지의 정보를 요약하여 현재 시점으로 전달하는 '메모리' 역할을 합니다.
- **Gate Mechanism (LSTM)**: 입력 게이트, 출력 게이트, 망각 게이트를 통해 어떤 정보를 버리고 남길지 스스로 결정합니다.
- **Temporal Dependency**: 데이터 간의 선후 관계(예: "나는" 다음에 "먹는다")를 파악하여 패턴을 학습합니다.

---

## 📏 Step 2. 차원(Shape) 및 상태(State) 에러

### 1. "3D 텐서"의 늪 (The 3D Tensor Problem)
- **현상**: `RuntimeError: Expected 3-dimensional input`
- **원인**: RNN은 `(배치, 시퀀스 길이, 특징수)`의 3차원 데이터를 원하는데, 2차원 데이터를 넣었을 때 발생합니다.
- **해결**: 데이터 로더에서 차원을 확인하고, 필요하다면 `x.unsqueeze(1)` 등으로 차원을 맞추세요.

### 2. hidden_state 초기화 실수
- **현상**: 에폭이 지날수록 학습 속도가 기하급수적으로 느려지거나 터짐.
- **원인**: 이전 배치의 `hidden_state`가 현재 배치까지 이어져 계산 그래프가 무한히 길어짐.
- **해결**: 루프 시작 시 `h_0`, `c_0`를 새로 선언하거나, 이전 상태의 연결을 끊는 `h.detach()`를 사용하세요.

---

## 📉 Step 3. 학습 정체 및 수렴 문제

### 1. 기울기 소실과 폭주 (Vanishing & Exploding Gradient)
- **증상**: Loss가 아예 안 줄어들거나, 갑자기 `NaN`(계산 불능)이 뜸.
- **원인**: 시퀀스가 너무 길어 곱셈 연산이 반복되면서 값이 사라지거나 무한대로 커짐.
- **해결**:
    - **Gradient Clipping**: `nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)`를 `optimizer.step()` 직전에 추가하세요. (강력 추천!)
    - **LSTM/GRU 사용**: 일반 RNN보다는 게이트(Gate) 구조가 있는 LSTM을 무조건 쓰세요.

### 2. "미래 정보" 오염 (Leakage)
- **증상**: 학습 때는 성능이 100%인데 실전에서는 0%임.
- **원인**: 정답지(Label)를 만들 때 현재 시점 정보를 미래 시점 데이터에서 가져옴.
- **해결**: 시계열 윈도우(Window)를 구성할 때 $t+1$ 시점 데이터가 학습 데이터에 섞이지 않았는지 엄격히 검증하세요.

---

## 💻 Step 4. 실전 하드웨어 트러블

### "가변 길이 시퀀스" 처리 (Padding)
- **원인**: 배치 안에서 샘플마다 길이가 다르면 GPU 연산이 불가능함.
- **해결**: 
    - 가장 긴 샘플에 맞춰 짧은 샘플 뒤에 0을 채우세요 (**Padding**).
    - 효율적 연산을 위해 `pack_padded_sequence`를 사용하세요.

---

## 📌 모델별 필수 전처리 마스터 (Pre-processing Essentials)

시계열 데이터는 '시간의 흐름'과 '길이의 일정함'을 맞추는 것이 핵심입니다.

### 🍱 자료 자료형별 처리 방식
| 데이터 유형 | 핵심 전처리 (Preprocessing) | 주요 포인트 |
|:---:|:---|:---|
| **텍스트 데이터** | **Tokenizing / Padding** | 문장을 단어 단위로 쪼개고, 일정한 길이로 맞추기 위해 짧은 문장 뒤에 0을 채우십시오. |
| **시계열 (Stock/Sensor)** | **Windowing / Scaling** | 긴 데이터를 일정한 길이(Window)로 잘라 '묶음'으로 만들고, 수치 스케일을 통일하십시오. |
| **로그 데이터** | **Handling Time Gaps** | 데이터가 일정한 주기(예: 1초 간격)로 기록되지 않았다면 보간법(Interpolation)으로 결측치를 메우십시오. |

### 🔗 관련 전처리 라이브러리 (Pre-Treat Links)
1.  **시퀀스 데이터 관리**: 토크나이징과 패딩을 통해 RNN이 읽을 수 있는 형태로 만듭니다.
    - 👉 **가이드**: [01_02. 시퀀스 데이터 및 패딩](../../01_Data_Preprocessing/01_02_%EC%8B%9C%ED%80%80%EC%8A%A4_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EB%B0%8F_%ED%8C%A8%EB%94%A9.md)
2.  **시계열 특징 추출**: 단순 수치를 넘어 이동 평균, 차분 등 시계열 특화 변수를 생성합니다.
    - 👉 **가이드**: [01_10. 시계열 데이터 특징 추출](../../01_Data_Preprocessing/01_10_%EC%8B%9C%EA%B2%84%EC%97%B4_%EB%8D%B0%EC%9D%B4%ED%84%B0_%ED%8A%B9%EC%A7%95_%EC%B6%94%EC%B6%9C.md)
3.  **텍스트 벡터화 기초**: 자연어를 숫자로 바꾸어 모델에 입력하는 시작점입니다.
    - 👉 **가이드**: [01_24. 텍스트 데이터 벡터화 기초](../../01_Data_Preprocessing/01_24_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EB%B2%A1%ED%84%B0%ED%99%94_%EA%B8%B0%EC%B4%88.md)

---

## ✅ Step 5. 실전 디버깅 체크리스트

1. [ ] `batch_first=True` 옵션을 확인했는가?
2. [ ] 입력 차원이 `(Batch, Seq_Len, Input_Dim)` 형태인가?
3. [ ] LSTM의 출력 중 `Output`과 `Hidden_State` 중 무엇을 쓸지 결정했는가?
4. [ ] 하이퍼파라미터 `input_size`가 데이터의 실제 특징 수와 일치하는가?
5. [ ] **Gradient Clipping** 코드를 학습 루프에 넣었는가?

---
- **[이전 장으로: RNN/LSTM 개념 학습 (C03)](../Chapters/C03_RNN_LSTM_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
