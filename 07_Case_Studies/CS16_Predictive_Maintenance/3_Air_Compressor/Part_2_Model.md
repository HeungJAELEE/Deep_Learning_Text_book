# Case 1.3 Part 2. CRNN 모델: 소리의 시간과 공간을 동시에 학습하기

> **"소리는 이미지처럼 멈춰있지 않습니다. 주파수 패턴(CNN)과 흐름(RNN)을 동시에 이해해야 비로소 설비의 목소리를 들을 수 있습니다."**

음향 이상 탐지에는 Convolutional Recurrent Neural Network (CRNN)가 널리 사용됩니다. CNN으로 스펙트로그램의 텍스처를 읽고, RNN(GRU/LSTM)으로 소리의 지속성을 판단합니다.

## 1. CRNN 아키텍처
스펙트로그램 이미지의 특징을 추출한 뒤, 시간축 정보를 보존하여 시퀀스로 변환합니다.

```python
import tensorflow as tf
from tensorflow.keras import layers

def build_crnn(input_shape):
    """
    주파수 특징(CNN) + 시간 종속성(GRU) 결합 모델
    """
    inputs = layers.Input(shape=input_shape)
    
    # 2D CNN Block
    x = layers.Conv2D(32, (3, 3), activation='relu', padding='same')(inputs)
    x = layers.MaxPooling2D((2, 2))(x)
    x = layers.Conv2D(64, (3, 3), activation='relu', padding='same')(x)
    x = layers.MaxPooling2D((2, 2))(x)
    
    # Reshape for RNN (Time, Features)
    # n_mels와 시간축의 결과에 따라 적절히 변경
    x = layers.Reshape(target_shape=(x.shape[1], -1))(x) 
    
    # Recurrent Block
    x = layers.Bidirectional(layers.GRU(64, return_sequences=True))(x)
    x = layers.Bidirectional(layers.GRU(64))(x)
    
    outputs = layers.Dense(1, activation='sigmoid')(x) # Abnormal Probability
    
    model = tf.keras.Model(inputs, outputs)
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    return model
```

---

# Case 1.3 Part 3. 학습과 오디오 증강: 강건한 귀 만들기

공장 환경은 끊임없이 변화합니다. 특정 장소의 소리에 매몰되지 않도록 인위적으로 난해한 환경을 만들어 주어야 합니다.

## 1. 오디오 증강 전략 (Audio Augmentation)
- **Time Stretching**: 소리의 속도를 빠르게 혹은 느리게 변환.
- **Pitch Shifting**: 음의 높낮이를 조절하여 센서 특성 변화에 대응.
- **Background Mixing**: 실제 공장 소음을 배경에 섞음 (가장 중요).

```python
import librosa

def augment_audio(y, sr):
    """
    현장 노이즈를 반영한 데이터 증강
    """
    # 1. 속도 변환 (0.8x ~ 1.2x)
    y_fast = librosa.effects.time_stretch(y, rate=1.1)
    # 2. 피치 변환 (+- 2 steps)
    y_pitch = librosa.effects.pitch_shift(y, sr, n_steps=2)
    return y_fast, y_pitch
```

---

## 🛠️ 실무 팁: "노이즈의 역설"
- **Synthetic Noise**: 실제 현장 배경음이 없다면 `White Noise`나 `Pink Noise`를 섞는 것만으로도 모델의 일반화 성능이 크게 올라갑니다.
- **Normalization**: 오디오 데이터는 수집 기기(스마트폰 vs 산업용 마이크)에 따라 입력 레벨이 크게 다를 수 있습니다. 학습 전 반드시 **Peak Normalization**을 거쳐 크기 편차를 제거하세요.

---
- **[다음 단계: Part 4. 소리 이벤트 탐지 평가](./Part_4_Eval.md)**
- **[이전 단계: Part 1. 데이터 시계열 시각화](./Part_1_Data.md)**
