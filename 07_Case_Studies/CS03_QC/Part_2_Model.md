# CS03 Part 2. Vision Architecture: 객체 탐지와 세그멘테이션

> **"불량의 위치를 검출하거나(Detection), 불량의 면적을 정밀하게 측정합니다(Segmentation)."**

품질 관리에서는 불량의 유무만큼이나 '어디에', '어느 정도 크기로' 불량이 발생했는지가 중요합니다. 이 파트에서는 현업에서 가장 선호하는 두 가지 비전 아키텍처를 다룹니다.

1. **YOLO (You Only Look Once)**: 실시간 스크래치, 이물 검출.
2. **U-Net**: 미세 균열이나 부식 부위의 면적 산출.

---

## 1. 실시간 불량 검출 (YOLOv8 Interface)

현장 라인 속도(Tact Time)를 맞추기 위해 가장 많이 사용되는 YOLO 아키텍처 활용법입니다.

```python
from ultralytics import YOLO

def initialize_yolo_for_qc(model_variant='yolov8n.pt'):
    """
    yolov8n (Nano) - 초고속 검사용
    yolov8m (Medium) - 정밀 검사용
    """
    model = YOLO(model_variant)
    
    # 1. 모델 설정 (커스텀 클래스: 정상을 제외한 불량 리스트)
    # 0: Scratch, 1: Dent, 2: Stain
    return model

# 추론 예시
# model = initialize_yolo_for_qc()
# results = model.predict(source='industrial_camera_feed', conf=0.25)
```

---

## 2. 미세 균열 세그멘테이션 (U-Net)

균열의 픽셀 단위 마스크를 추출하여 '길이'나 '넓이'를 정량화할 때 사용합니다.

```python
import torch
import torch.nn as nn

class UNet(nn.Module):
    def __init__(self, in_channels=3, out_channels=1):
        super(UNet, self).__init__()
        # 1. Encoder (입력 축소)
        self.enc1 = self.conv_block(in_channels, 64)
        self.enc2 = self.conv_block(64, 128)
        
        # 2. Decoder (입력 복원 - 정밀 마스크 생성)
        self.up2 = nn.ConvTranspose2d(128, 64, kernel_size=2, stride=2)
        self.dec2 = self.conv_block(128, 64) # Skip connection 포함
        
        self.final = nn.Conv2d(64, out_channels, kernel_size=1)

    def conv_block(self, in_ch, out_ch):
        return nn.Sequential(
            nn.Conv2d(in_ch, out_ch, kernel_size=3, padding=1),
            nn.BatchNorm2d(out_ch),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_ch, out_ch, kernel_size=3, padding=1),
            nn.BatchNorm2d(out_ch),
            nn.ReLU(inplace=True)
        )

    def forward(self, x):
        e1 = self.enc1(x)
        e2 = self.enc2(nn.MaxPool2d(2)(e1))
        
        d2 = self.up2(e2)
        d2 = torch.cat([d2, e1], dim=1) # Skip connection
        d2 = self.dec2(d2)
        
        return self.final(d2)

# unet_model = UNet()
# mask_pred = unet_model(torch.randn(1, 3, 256, 256))
```

---

## 🛠️ 실무 팁: 아키텍처 선택 기준

- **Speed First (Detection)**: 초당 30장 이상의 제품이 지나가는 컨베이어 벨트라면 YOLO 계열의 경량 모델을 선택하세요.
- **Precision First (Segmentation)**: 반도체 패턴 결함이나 바이오 세포 분석처럼 픽셀 수준의 정밀도가 생명이라면 Mask R-CNN이나 U-Net 기반 모델이 필수입니다.
- **Ensemble**: 현업에선 Detection으로 후보 영역(ROI)을 먼저 뽑고, 해당 영역만 Segmentation하는 **2-Stage 방식**을 주로 사용합니다.

---
- **[다음 단계: Part 3. Balancing & Loss Engineering](./Part_3_Train.md)**
- **[이전 단계: Part 1. Data Augmentation & Signal Processing](./Part_1_Data.md)**
