# H02. 백본(Backbone) 모델 로딩 및 활용 가이드

현대 딥러닝에서 모델을 밑바닥부터 만드는 경우는 드뭅니다. 이미 거대한 데이터로 학습된 '백본(Backbone)'을 가져와 내 문제에 맞게 고쳐 쓰는 **전이학습(Transfer Learning)**이 표준입니다.

---

## 1. PyTorch 생태계의 백본 로딩

PyTorch는 강력한 커뮤니티 덕분에 가장 많은 최신 백본을 보유하고 있습니다.

### 1-1. Torchvision (공식 라이브러리)
가장 안정적이고 표준적인 모델(ResNet, VGG 등)을 제공합니다.
```python
import torchvision.models as models

# ResNet50 로드 (사전 학습된 가중치 포함)
model = models.resnet50(weights=models.ResNet50_Weights.IMAGENET1K_V1)
```

### 1-2. TIMM (PyTorch Image Models) ⭐⭐⭐
실무 비전 엔지니어들의 필수 라이브러리입니다. 최신 논문의 모델 대부분이 여기에 있습니다.
```python
import timm

# 사용 가능한 모델 리스트 확인
# print(timm.list_models(pretrained=True))

# 효율적인 ConvNeXt 모델 로드
model = timm.create_model('convnext_tiny', pretrained=True, num_classes=10)
```

### 1-3. HuggingFace Transformers (NLP & Vision)
BERT, GPT 및 최신 Vision Transformer(ViT)의 성지입니다.
```python
from transformers import AutoModel, AutoImageProcessor

# 특정 모델과 전처리기 세트로 로드
model = AutoModel.from_pretrained("google/vit-base-patch16-224")
```

---

## 2. TensorFlow / Keras 생태계의 백본 로딩

### 2-1. Keras Applications
Keras에 내장된 표준 모델들입니다. 설정이 매우 간편합니다.
```python
from tensorflow.keras.applications import ResNet50

# 상단 레이어(분류층)를 제외하고 로드
base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
```

### 2-2. TensorFlow Hub
구글이 제공하는 다양한 사전 학습 모델 저장소입니다.
```python
import tensorflow_hub as hub

model = tf.keras.Sequential([
    hub.KerasLayer("https://tfhub.dev/google/imagenet/mobilenet_v2_100_224/feature_vector/4",
                   trainable=False),
    tf.keras.layers.Dense(10, activation='softmax')
])
```

---

## 3. 테스크별 추천 백본 한눈에 보기

실무에서 어떤 모델을 써야 할지 고민될 때 참고할 수 있는 가이드라인입니다.

| 테스크 | 추천 백본 (Best Practice) | 규모 | 관련 딥다이브 |
|:---|:---|:---:|:---:|
| **이미지 분류** | ResNet50, EfficientNet-B0, ConvNeXt | 중/소 | [C02](../Chapters/C02_CNN_Deep_Dive.md), [C05](../Chapters/C05_ResNet_Deep_Dive.md) |
| **객체 탐지** | CSPDarknet (YOLO용), Swin-Transformer | 중/대 | [C06](../Chapters/C06_YOLO_Deep_Dive.md), [C08](../Chapters/C08_Object_Detection_RCNN_Deep_Dive.md) |
| **의료/세분화** | VGG16, ResNet (U-Net Encoder) | 소 | [C07](../Chapters/C07_Segmentation_UNet_Deep_Dive.md) |
| **언어/멀티모달** | BERT, RoBERTa, ViT-L/14 | 대 | [C09](../Chapters/C09_Transformer_BERT_Deep_Dive.md), [C15](../Chapters/C15_Multimodal_CLIP_Deep_Dive.md) |

---

## 4. 실무 핵심 기법: Freezing & Head 교체

백본을 가져온 뒤에는 내 데이터셋의 클래스 수에 맞게 모델을 수정해야 합니다.

### 기법 A: 가중치 고정 (Freezing)
백본의 지식은 유지하고, 내가 새로 만든 층만 학습시킵니다.
- **PyTorch**: `for param in model.parameters(): param.requires_grad = False`
- **TensorFlow**: `base_model.trainable = False`

### 기법 B: 분류층(Head) 교체
입력 데이터의 특징을 추출하는 '몸통(Backbone)'은 그대로 두고, 결과를 내는 '머리(Head)'만 바꿉니다.
- **PyTorch (예시)**: `model.fc = nn.Linear(in_features, num_classes)`
- **TensorFlow (예시)**: `outputs = GlobalAveragePooling2D()(base_model.output)` 이후 `Dense` 층 추가.

---

## 💡 "백본이 왜 중요한가요?"
백본은 수백만 장의 이미지를 보고 '선, 면, 형태'를 구분하는 법을 이미 알고 있는 베테랑입니다. 우리는 이 베테랑에게 '우리 공장의 불량품 특징'만 살짝 가르치면 되기 때문에, 적은 데이터로도 훨씬 높은 성능을 낼 수 있습니다.

---

## 5. 모델별 딥다이브 연계 (Reverse Links)
상세한 아키텍처 원리가 궁금하다면 아래 챕터들을 참고하세요:
- **[C02. CNN Deep Dive](../Chapters/C02_CNN_Deep_Dive.md)**: 기본 합성곱의 원리
- **[C05. ResNet Deep Dive](../Chapters/C05_ResNet_Deep_Dive.md)**: 표준 백본 ResNet의 혁신
- **[C09. Transformer/BERT](../Chapters/C09_Transformer_BERT_Deep_Dive.md)**: NLP 백본의 표준
- **[C15. Multimodal CLIP](../Chapters/C15_Multimodal_CLIP_Deep_Dive.md)**: 시각-언어 통합 백본
