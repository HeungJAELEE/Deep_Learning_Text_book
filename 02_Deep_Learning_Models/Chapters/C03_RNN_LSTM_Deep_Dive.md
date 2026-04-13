# C03. RNN & LSTM Deep Dive: 시간에 따른 흐름을 기억하는 신경망

순환 신경망(RNN)과 LSTM은 데이터의 순서와 시간의 흐름(Sequence)을 기억하여 다음에 올 데이터를 예측하는 데 특화된 모델입니다. 언어, 주가, 음성 등 선후 관계가 중요한 데이터를 처리하는 인공지능의 '기억 장치' 역할을 합니다.

---

## 1. 개요 및 역사 (Overview & History)

인공지능이 "과거를 기억하게 하려는" 노력은 80년대부터 시작되었습니다.

- **1982년: 홉필드 네트워크(Hopfield Network)**: 정보를 저장하고 복구할 수 있는 최초의 연상 기억 모델이 등장했습니다.
- **1980년대 후반: RNN의 대중화**: 오차 역전파가 RNN에도 적용되며 시퀀스 데이터 학습이 가능해졌습니다.
- **1997년: LSTM(Long Short-Term Memory)의 발명**: 세프 호흐라이터(Sepp Hochreiter)와 위르겐 슈미트후버(Jürgen Schmidhuber)가 기존 RNN의 치명적 결함인 '장기 의존성 문제(기억이 금방 사라지는 현상)'를 해결하기 위해 '게이트 시스템'을 도입한 LSTM을 발표했습니다.
- **2014년: GRU의 등장**: 조경현 교수가 LSTM의 복잡한 구조를 간소화하면서도 유사한 성능을 내는 GRU를 제안했습니다.

---

## 2. 내부 구조 (Internal Architecture)

RNN의 가장 큰 특징은 출력된 신호가 다시 자기 자신에게 입력되는 '순환 루프'입니다. 특히 LSTM은 '기억 관리'를 위한 정교한 게이트 시스템을 갖추고 있습니다.

| 구조 요소 | 역할 | 상세 설명 |
|:---|:---|:---|
| **Hidden State (상태)** | **단기 기억** | 현재 시점($t$)까지 들어온 정보를 요약하여 다음 시점으로 전달. |
| **Forget Gate (LSTM)** | **삭제** | 수천 시점 전의 불필요해진 정보를 골라내어 기억에서 지움. |
| **Input Gate (LSTM)** | **기록** | 현재 새로 들어온 정보 중 중요한 내용을 장기 기억에 추가. |
| **Cell State (LSTM)** | **장기 기억** | 정보를 멀리까지 유지하기 위해 컨베이어 벨트처럼 흐르는 핵심 통로. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

RNN과 LSTM은 자연어 처리(NLP)와 시계열 분석의 황금기를 이끌었습니다.

- **Seq2Seq (2014)**: 구글이 발표한 모델로, 고정된 크기의 벡터에 전체 문장을 압축(Encoder)한 뒤 다른 언어로 번역(Decoder)하는 현대 번역 시스템의 기틀을 마련했습니다.
- **Bi-LSTM**: 문장을 앞에서 뒤로뿐만 아니라, 뒤에서 앞으로도 읽어 문맥을 더 풍부하게 이해하게 한 모델입니다.
- **Attention (2014)**: LSTM의 병목 현상을 해결하기 위해 등장했으며, 이후 트랜스포머(Transformer) 혁명의 씨앗이 되었습니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1.  **시퀀스 입력**: 문장("I love you")이나 센서 데이터가 시간 순서대로 들어옵니다.
2.  **순환 연산**: 첫 지점의 데이터를 처리한 결과(Hidden State)를 다음 지점의 데이터와 함께 처리합니다.
3.  **기억의 갱신 (LSTM)**: 
    - 이전까지의 정보 중 무엇을 버릴지 결정합니다(Forget).
    - 새 정보 중 무엇을 기억할지 결정합니다(Input).
4.  **최종 출력**: 시퀀스의 마지막 지점에서 예측 결과(다음 단어, 내일의 주가 등)를 도출합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1.  **시계열 피처 생성 및 Lag 데이터**: 과거의 수치를 현재의 입력으로 사용하는 윈도잉 작업이 중요합니다.
    - 👉 **관련 가이드**: [01_06. 시계열 피처 생성 및 Lag 데이터](../../01_Data_Preprocessing/01_06_%EC%8B%9C%EA%B3%84%EC%97%B4_%ED%94%BC%EC%B2%98_%EC%83%9D%EC%84%B1_%EB%B0%8F_Lag_%EB%8D%B0%EC%9D%B4%ED%84%B0.md)
2.  **고급 텍스트 전처리 (토크나이징)**: 텍스트를 인공지능이 이해할 수 있는 숫자 시퀀스로 변환해야 합니다.
    - 👉 **관련 가이드**: [02_01. 고급 텍스트 전처리 토크나이징](../../01_Data_Preprocessing/03_Natural_Language_Processing/02_01_%EA%B3%A0%EA%B8%89_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EC%A0%84%EC%B2%98%EB%A6%AC_%ED%86%A0%ED%81%AC%EB%82%98%EC%9D%B4%EC%A7%95.md)
3.  **트러블 슈팅 가이드**: 시계열 데이터의 차원 혼동 및 상태 초기화 오류 해결법.
    - 👉 **관련 가이드**: [T03. RNN/LSTM 트러블 슈팅 가이드](../Troubleshooting_Guides/T03_RNN_LSTM_Troubleshooting_Guide.md)

---

## 🛠️ 실무 구현 및 프레임워크 가이드

시퀀스 데이터 처리는 프레임워크별로 텐서의 차원 순서(Batch First 여부 등)가 달라 주의가 필요합니다.

- **프레임워크 비중**: 시계열 분석에서는 두 프레임워크 모두 강력하지만, NLP 백본(BERT 등) 활용은 PyTorch 생태계가 매우 강력합니다.
    - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **추천 백본 (NLP/Time-series)**:
    - **NLP**: **BERT / RoBERTa** (문맥 이해의 표준)
    - **시계열**: **LSTM / GRU** 원형을 쓰거나, 최근에는 **PatchTST** 등 트랜스포머 기반 백본 사용.
    - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)**

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 장비 고장 조기 예측**: 공장 센서 데이터를 실시간으로 읽어 "과거 패턴을 보니 5분 뒤에 고장이 날 것 같다"고 이상 징후를 감지합니다.
- **[Case 2] 재고 수요 예측**: 일일 판매량 데이터를 바탕으로 향후 1주일의 물류 수요를 예측하여 재고를 최적화합니다.
- **[Input/Output 형태]**:
    - **In**: `[Sequence_length, Features]` (과거 시퀀스 데이터)
    - **Out**: `[Future_value]` (미래 시점 예측값)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)
```python
# LSTM 활용 예시 (PyTorch)
class Timelstm(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(input_size=10, hidden_size=64, num_layers=2)
        self.fc = nn.Linear(64, 1)

    def forward(self, x):
        # x shape: (seq_len, batch, input_size)
        out, (hn, cn) = self.lstm(x)
        # 마지막 시점의 기억을 가져와 결과 출력
        result = self.fc(out[-1])
        return result
```

### 🎨 알고리즘 흐름도 (Flowchart)
```mermaid
graph LR
    X_t[현재 입력] --> LSTM((LSTM Cell))
    Prev_H[이전 은닉 상태] --> LSTM
    Prev_C[이전 셀 상태] --> LSTM
    LSTM --> Y_t[현재 출력]
    LSTM --> Next_H[다음 은닉 상태]
    LSTM --> Next_C[다음 셀 상태]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]
"앞 내용을 까먹지 않으려고 **중요한 내용은 수첩(Cell State)에 메모**하면서 두꺼운 소설책을 읽어 내려가는 **꼼꼼한 독자**와 같습니다."

---
- **[다음 장으로: Autoencoder (C04)](C04_Autoencoder_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
