# CS11 Part 2. Segmentation Model: 보이지 않는 경계를 그리다

> **"의료 영상 분석의 정석은 'UNet'입니다. 고해상도 정보와 추상화된 문맥 정보를 결합하여, 종양의 아슬아슬한 경계선을 찾아냅니다."**

병변(Lesion)이나 장기의 경계를 픽셀 단위로 구분하는 **Segmentation**은 의료 AI의 가장 중요한 기술입니다. 특히 최근에는 3D 데이터를 직접 처리하는 Transformer 기반 모델이 주목받고 있습니다.

---

## 1. UNet: 의료 영상의 표준 (Encoder-Decoder)

수축 경로(Contracting Path)에서 특징을 추출하고, 확장 경로(Expanding Path)에서 세부 픽셀 정보를 복원하며 **Skip Connection**을 통해 정밀한 위치 정보를 보존합니다.

```python
import torch.nn as nn

class UNet(nn.Module):
    def __init__(self, in_channels, out_channels):
        super(UNet, self).__init__()
        # 1. Down-sampling (Encoder)
        self.enc1 = self.conv_block(in_channels, 64)
        self.enc2 = self.conv_block(64, 128)
        self.pool = nn.MaxPool2d(2)
        
        # 2. Up-sampling (Decoder)
        self.up2 = nn.ConvTranspose2d(128, 64, 2, stride=2)
        self.dec2 = self.conv_block(128, 64) # Skip connection 결합
        
        self.final = nn.Conv2d(64, out_channels, 1)

    def conv_block(self, in_c, out_c):
        return nn.Sequential(
            nn.Conv2d(in_c, out_c, 3, padding=1),
            nn.ReLU(),
            nn.Conv2d(out_c, out_c, 3, padding=1),
            nn.ReLU()
        )

    def forward(self, x):
        e1 = self.enc1(x)
        e2 = self.enc2(self.pool(e1))
        
        d2 = self.up2(e2)
        d2 = torch.cat([d2, e1], dim=1) # Skip Connection 연결
        return self.final(self.dec2(d2))
```

---

## 2. Swin UNETR: 3D Transformer 기반 분할

최신 벤치마크에서 우수한 성적을 거두고 있는 **MONAI** 라이브러리의 Swin UNETR은 3D 부피 데이터를 직접 입력받아 분석합니다.

```python
from monai.networks.nets import SwinUNETR

def get_3d_segmentor(img_size=(96, 96, 96)):
    model = SwinUNETR(
        img_size=img_size,
        in_channels=1,
        out_channels=2, # 배경(0) vs 종양(1)
        feature_size=48
    )
    return model
```

---

## 🛠️ 실무 팁: "의사의 눈을 닮은 모델링"

- **Deep Supervison**: 모델의 중간 레이어에서도 정답(Label)과 수시로 비교하도록 하세요. 그래야 초기 학습 단계에서 정밀한 경계선 정보를 더 깊게 학습할 수 있습니다.
- **Isotropic vs Anisotropic**: 위아래 슬라이스 간격이 좌우 간격보다 훨씬 넓은 데이터(Anisotropic)를 다룰 때는 3D Conv 대신 2.5D(여러 장의 2D 슬라이스 결합) 방식을 쓰는 것이 성능이 더 좋을 수 있습니다.
- **Boundary Loss**: 종양의 전체 면적보다는 **경계선(Edge)** 부근에서의 오차를 줄이는 데 집중하는 손실 함수를 추가하면, 수술 계획 수립 시 훨씬 유용한 결과가 나옵니다.

---
- **[다음 단계: Part 3. Training with Limited Labels](./Part_3_Train.md)**
- **[이전 단계: Part 1. Medical Imaging Formats (DICOM & NIfTI)](./Part_1_Data.md)**
