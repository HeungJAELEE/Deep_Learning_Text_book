# CS05 Part 2. Perception Arch: 입체적으로 세상을 보다

> **"카메라 사진(2D)만으로는 거리감을 완벽히 알 수 없습니다. AI는 이를 위에서 내려다보는 시점(Bird's Eye View, BEV)으로 재해석하여 3D 좌표를 찾아냅니다."**

자율주행 인지 모델은 단순히 "이미지의 어디에 차가 있다"를 넘어, "나로부터 몇 미터 떨어져 있는가"를 알아야 합니다. 이를 위해 **BEV 기반 탐지**와 **차선 분할(Segmentation)** 모델이 주로 사용됩니다.

---

## 1. Bird's Eye View (BEV) 탐지 구조

이미지의 투영된 시점(Perspective View)을 하늘에서 보는 시점(BEV)으로 변환하여 객체의 3D 박스를 예측합니다.

```python
import torch.nn as nn

class BEVPerceptionModel(nn.Module):
    def __init__(self, backbone="resnet50"):
        super(BEVPerceptionModel, self).__init__()
        # 1. 시각 특징 추출 (Image Backbone)
        self.backbone = nn.Sequential(*list(models.resnet50(pretrained=True).children())[:-2])
        
        # 2. View Transformer: 2D 특징 -> 3D(BEV) 공간으로 변환
        self.view_transformer = nn.Conv2d(2048, 256, kernel_size=1)
        
        # 3. 3D Detection Head: BEV 평면 위에서 차량 및 장애물 탐지
        self.det_head = nn.Sequential(
            nn.Conv2d(256, 128, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.Conv2d(128, 6, kernel_size=1) # [x, y, w, h, sin(rot), cos(rot)]
        )

    def forward(self, x):
        features = self.backbone(x)
        bev_feat = self.view_transformer(features)
        return self.det_head(bev_feat)
```

---

## 2. Lane & Semantic Segmentation (차선 및 도로 분할)

주행 가능한 영역(Drivable Area)과 차선을 픽셀 단위로 구분합니다.

```python
from ultralytics import YOLO

def train_lane_seg_model():
    """
    YOLOv8-seg 또는 v11-seg를 이용한 실시간 차선 분할 학습
    """
    model = YOLO('yolov8n-seg.pt') # 경량 모델
    # 도로 상황에 특화된 데이터셋으로 학습 진행
    # model.train(data='lane_dataset.yaml', epochs=50)
    return model
```

---

## 🛠️ 실무 팁: "실시간성(Latency)과의 전쟁"

- **Quantization (양자화)**: 자율주행 차량의 임베디드 보드(NVIDIA Orin 등)에서 모델을 돌리려면 FP32 정밀도를 **INT8**로 낮추는 양자화 작업이 필수입니다. 이를 통해 정확도를 1~2% 희생하는 대신 속도를 3~4배 높일 수 있습니다.
- **Backbone Selection**: 무거운 Transformer 계열보다는 **RegNet**이나 **ShuffleNet** 같이 모바일/임베디드에 최적화된 Backbone을 먼저 고려하세요. 인지는 무엇보다 '빠른 판단'이 생명입니다.

---
- **[다음 단계: Part 3. Real-time Optimization & Augmentation](./Part_3_Train.md)**
- **[이전 단계: Part 1. Sensory Preprocessing](./Part_1_Data.md)**
