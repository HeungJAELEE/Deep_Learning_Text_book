# Case 1.5 Part 2. TCN 모델: 빠르고 강건한 관절 특징 추출

> **"로봇의 고속 동작 중 발생하는 미세한 이상을 포착하려면 LSTM보다 빠르고 넓은 수용 영역(Receptive Field)을 가진 모델이 필요합니다. TCN(Temporal Convolutional Network)이 그 해답입니다."**

TCN은 인과적 컨볼루션(Causal Convolution)을 사용하여 시계열 과거 정보를 효율적으로 학습하면서도 병렬 연산이 가능해 엣지 환경에서 매우 빠릅니다.

## 1. TCN (Temporal Convolutional Network) 아키텍처
다수의 팽창 컨볼루션(Dilated Convolution) 층을 쌓아 매우 긴 시퀀스의 의존성을 포착합니다.

```python
# 실제 구현 시에는 keras-tcn 라이브러리를 주로 활용합니다.
from tcn import TCN

def build_robot_tcn(window_size, feature_dim):
    """
    로봇 관절 이상 탐지를 위한 TCN 모델
    """
    model = tf.keras.Sequential([
        TCN(input_shape=(window_size, feature_dim),
            nb_filters=64, kernel_size=3,
            dilations=[1, 2, 4, 8, 16], # 수용 영역 확장
            return_sequences=False),
        layers.Dense(32, activation='relu'),
        layers.Dense(1, activation='sigmoid') # 이상 확률
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy')
    return model
```

---

# Case 1.5 Part 3. 학습과 기술의 융합: 대조 학습(Contrastive Learning)

로봇 현장에서는 '무거운 짐을 들었을 때(정상)'와 '감속기가 마모되었을 때(이상)'의 토크가 비슷하게 나타날 수 있습니다. 이를 명수화하기 위해 **대조 학습**을 사용합니다.

## 1. 대조 학습 (Contrastive Learning) 적용
- **목적**: 페이로드 변화로 인한 데이터 변동은 가깝게, 마모로 인한 데이터 변동은 멀게 잠재 공간(Latent Space)에 배치하도록 학습합니다.
- **Triplet Loss**: (기준 동작, 유사 동작, 이상 동작) 세 가지를 입력하여 기준-유사 거리는 좁히고 기준-이상 거리는 벌립니다.

---

## 🛠️ 실무 팁: "물리 정보의 결합"
- **State-aware Learning**: 로봇 관제 센서의 가속도와 속도 명령값(Command)을 모델의 입력으로 함께 주어야 합니다. 모델이 "지금은 빠른 속도로 가속 중이니 토크가 높은 것이 당연하다"라고 이해하게 만드는 것이 이상 탐지 오탐을 줄이는 핵심입니다.
- **Data Augmentation**: 로봇 궤적 데이터에 미세한 지터(Jitter)를 추가하거나 시간축을 미세하게 워핑(Warping)하여 제어 노이즈에 강건한 모델을 만드세요.

---
- **[다음 단계: Part 4. 동작 구간별 정밀 평가](./Part_4_Eval.md)**
- **[이전 단계: Part 1. 데이터 프로파일링](./Part_1_Data.md)**
