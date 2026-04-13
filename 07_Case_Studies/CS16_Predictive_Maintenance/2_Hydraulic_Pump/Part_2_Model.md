# Case 1.2 Part 2. CNN 모델: 소리의 패턴에서 결함을 찾아내다

> **"유압의 이상 진동은 사람이 들을 수 없지만, 스펙트로그램 이미지 속에는 선명한 자국(Signature)을 남깁니다. CNN은 이 자국을 찾아내는 최고의 사냥꾼입니다."**

## 1. 경량 CNN 아키텍처 (MobileNetV2 기반)
현장 배포를 위해 연산 효율이 높은 경량 모델을 베이스로 결함 분류기를 설계합니다.

```python
import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models

def build_pump_defect_model():
    """
    유압 펌프 결함 분류를 위한 전이 학습 모델
    """
    base_model = MobileNetV2(input_shape=(128, 128, 3), include_top=False, weights='imagenet')
    base_model.trainable = False # 가중치 고정
    
    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dense(64, activation='relu'),
        layers.Dropout(0.3),
        layers.Dense(3, activation='softmax') # [Normal, Cavitation, Internal Leak]
    ])
    
    model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
    return model
```

---

# Case 1.2 Part 3. 학습과 데이터 증강: 도메인의 한계를 넘어서

현장 데이터는 항상 부족합니다. 실험실(Test Bench) 데이터로 먼저 학습하고 현장 데이터에 맞게 미세 조정(Fine-tuning)하는 전략이 필수입니다.

## 1. 스펙트로그램 맞춤형 증강 (SpecAugment)
이미지 회전보다는 주파수/시간 축을 일부 가리는(Masking) 기법이 신호 데이터 학습에 효과적입니다.

```python
import tensorflow_addons as tfa

def spec_augment(image):
    """
    주파수 및 시간 마스킹을 통한 강건한 모델 학습
    """
    # 주파수 마스킹
    image = tfa.image.sparse_image_warp(image, ...) 
    # (실무에서는 주로 픽셀 값을 0으로 채우는 간단한 마스킹 사용)
    return image
```

---

## 🛠️ 실무 팁: "전이 학습의 성공 조건"
- **Image Conversion**: 압력 파형은 1채널 흑백이지만, 사전 학습된 모델(ImageNet 기반)은 3채널 RGB를 요구합니다. 이때 같은 값을 3채널에 복사하거나, 주파수 분해능을 채널별로 다르게 설정하여 입력하는 트릭이 유용합니다.
- **Class Balancing**: 캐비테이션 데이터는 정상 대비 1% 미만입니다. `class_weight` 파라미터를 사용하여 희귀 결함에 대해 10~50배의 가중치를 부여하세요.

---
- **[다음 단계: Part 4. 모델 해석력과 Grad-CAM](./Part_4_Eval.md)**
- **[이전 단계: Part 1. 데이터 시각화](./Part_1_Data.md)**
