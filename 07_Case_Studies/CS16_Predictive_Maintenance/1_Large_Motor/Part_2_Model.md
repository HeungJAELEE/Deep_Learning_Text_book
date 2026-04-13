# Case 1.1 Part 2. LSTM-Autoencoder: 정상의 패턴을 기억하다

> **"이상 탐지의 핵심은 '어떤 게 이상인가?'를 정의하는 것이 아니라, '정상은 무엇인가?'를 완벽히 학습하는 데 있습니다."**

모터의 진동은 정상 상태일 때 일정한 주파수 결을 유지합니다. LSTM-Autoencoder(LSTM-AE)는 이 '정상의 결'을 압축했다가 복원하는 과정을 학습합니다.

---

## 1. LSTM-Autoencoder 아키텍처
시계열 데이터의 장기 의존성을 포착하기 위해 LSTM 계층을 인코더와 디코더로 구성합니다.

```python
import tensorflow as tf
from tensorflow.keras.layers import LSTM, Dense, RepeatVector, TimeDistributed

def build_lstm_ae(window_size, feature_dim):
    """
    LSTM-Autoencoder 모델 구축
    """
    model = tf.keras.Sequential([
        # Encoder: 입력 데이터를 잠재 공간(Latent Space)으로 압축
        LSTM(64, activation='relu', input_shape=(window_size, feature_dim), return_sequences=False),
        
        # 잠재 벡터를 시퀀스 길이만큼 복제
        RepeatVector(window_size),
        
        # Decoder: 잠재 공간에서 원래 시퀀스로 복원
        LSTM(64, activation='relu', return_sequences=True),
        TimeDistributed(Dense(feature_dim))
    ])
    
    model.compile(optimizer='adam', loss='mse')
    return model
```

## 2. 복원 오차(Reconstruction Error) 기법
정상 데이터만 학습된 모델은 이상 징후가 포함된 데이터가 들어왔을 때 제대로 복원하지 못합니다. 이때 발생하는 '차이(오차)'가 이상 수치가 됩니다.

```python
# 예측값 획득
X_pred = model.predict(X_test)
# 오차 계산 (Mean Absolute Error)
mae_loss = np.mean(np.abs(X_pred - X_test), axis=1)
```

---

## 🛠️ 실무 팁: "모델 설계의 급소"
- **Latent Dimension**: 인코더의 출력 차원(잠재 공간)이 너무 크면 모델이 모든 데이터를 무의미하게 그대로 복제(Copy)해 버립니다. 압축률을 높여 핵심 특징만 배우게 하세요.
- **Activation Function**: 진동 데이터는 음수와 양수를 오가므로 `Relu` 보다는 기본 `tanh`를 쓰거나, 전처리된(Normalized) 데이터 범위를 확인하고 적용해야 합니다.
- **Data Scaling**: `MinMaxScaler`나 `StandardScaler`는 필수입니다. 특히 모터 기종마다 진동의 절대적인 진폭이 다르므로 모델 입력 전 반드시 정규화를 거쳐야 합니다.

---
- **[다음 단계: Part 3. 학습 및 임계치 설정](./Part_3_Train.md)**
- **[이전 단계: Part 1. 데이터 전처리](./Part_1_Data.md)**
