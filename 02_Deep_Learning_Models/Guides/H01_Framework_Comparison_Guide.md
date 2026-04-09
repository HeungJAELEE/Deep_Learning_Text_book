# H01. PyTorch vs TensorFlow (Tensor) 핵심 비교 가이드

딥러닝을 배울 때 가장 먼저 마주하는 벽은 "어떤 프레임워크를 써야 하는가?"와 "문법이 왜 이렇게 다른가?"입니다. 이 가이드는 PyTorch와 TensorFlow(Keras)의 핵심 차이점을 실무 관점에서 비교합니다.

---

## 1. 텐서(Tensor)의 성질과 선언

두 프레임워크 모두 '텐서'라는 다차원 배열을 기본 단위로 쓰지만, 세부 속성이 조금 다릅니다.

| 항목 | PyTorch | TensorFlow / Keras |
|:---:|:---|:---|
| **기본 타입** | `torch.Tensor` | `tf.Tensor` |
| **선언 방식** | `torch.tensor([1, 2, 3])` | `tf.constant([1, 2, 3])` |
| **장치 지정** | `tensor.to('cuda')` (명시적) | 자동 할당 (또는 `with tf.device`) |
| **속성 확인** | `t.shape`, `t.dtype`, `t.device` | `t.shape`, `t.dtype`, `t.device` |
| **넘파이 변환** | `t.numpy()` | `t.numpy()` |

---

## 2. 그래프와 실행 방식 (The Logic)

모델이 수학적으로 어떻게 계산되는지에 대한 철학 차이입니다.

### PyTorch: Dynamic Graph (Define-by-Run)
- **철학**: 코드가 실행되는 순간에 그래프가 생성됩니다. 일반적인 파이썬 코드처럼 한 줄씩 실행하고 디버깅하기 매우 쉽습니다.
- **장점**: 분기문(`if`, `while`)에 따라 모델 구조를 자유롭게 바꿀 수 있어 연구용으로 압도적입니다.

### TensorFlow: Static/Eager Graph (Define-and-Run)
- **철학**: 이전에는 그래프를 먼저 그리고 나중에 쓰레기(Data)를 부어넣는 방식(Static)이었으나, 현재는 PyTorch처럼 즉시 실행(Eager)을 기본으로 합니다.
- **장점**: 완성된 그래프를 한 번에 최적화하여 스마트폰이나 웹 브라우저 등 상용 환경에 배포하기 매우 유리합니다.

---

## 3. 모델 정의 스타일 비교

### PyTorch (객체 지향 스타일)
```python
import torch.nn as nn

class MyModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(10, 1)
        
    def forward(self, x):
        return self.fc(x)
```

### TensorFlow/Keras (함수형 & 시퀀셜 스타일)
```python
import tensorflow as tf

# Sequential (매우 간단할 때)
model = tf.keras.Sequential([
    tf.keras.layers.Dense(1, input_shape=(10,))
])

# Functional API (복잡한 연결)
inputs = tf.keras.Input(shape=(10,))
outputs = tf.keras.layers.Dense(1)(inputs)
model = tf.keras.Model(inputs=inputs, outputs=outputs)
```

---

## 4. 데이터 파이프라인 (The Pipeline)

데이터를 불러와서 모델에 넣어주는 '컨베이어 벨트'입니다.

- **PyTorch (DataLoader)**: `Dataset` 클래스를 직접 상속받아 커스터마이징하는 것을 선호합니다. 파이썬 문법에 친숙한 사용자에게 매우 직관적입니다.
- **TensorFlow (tf.data)**: 고성능 파이프라인 구축에 특화되어 있습니다. `.map`, `.batch`, `.prefetch` 등을 체이닝하여 CPU/GPU 병렬 처리를 극대화합니다.

---

## 💡 실무자를 위한 한 줄 요약
> **"자유롭게 실험하고 코드를 뜯어보고 싶다면 PyTorch를, 완성된 모델을 서비스에 안정적으로 붙이고 싶다면 TensorFlow를 선택하세요."**

최근에는 두 프레임워크가 서로의 장점을 흡수하여 문법적으로 점점 비슷해지고 있으므로, 하나를 제대로 익히면 다른 하나로 넘어가는 것은 어렵지 않습니다.
