# CS10 Part 1. Nano Data: 보이지 않는 결함을 찾아서

> **"반도체 이미지는 일반 사진과 결이 다릅니다. 수만 픽셀의 고해상도 이미지 속에서 불과 몇 픽셀짜리 점 하나를 '먼지'로 찾아내야 하는 극한의 숨은그림찾기입니다."**

반도체 검사 데이터는 주로 **SEM (Scanning Electron Microscope, 전자 현미경)**으로 촬영됩니다. 이는 일반 RGB 이미지가 아닌, 물질의 밀도와 높낮이를 나타내는 흑백(Grayscale) 이미지이며, 해상도가 매우 높습니다.

---

## 1. 고해상도 이미지 타일링 (Tiling)

수만 픽셀의 웨이퍼 전체 이미지를 한 번에 딥러닝 모델에 넣을 수는 없습니다. 이미지를 일정 크기(예: 512x512)로 쪼개어(Crop) 처리하되, 경계선에 걸린 결함을 놓치지 않기 위해 **Overlapping(중첩)** 기술을 사용합니다.

```python
def image_tiling(large_image, tile_size=512, overlap=64):
    """
    고해상도 웨이퍼 이미지를 중첩 타일로 분할
    """
    h, w = large_image.shape[:2]
    tiles = []
    stride = tile_size - overlap
    
    for y in range(0, h - tile_size + 1, stride):
        for x in range(0, w - tile_size + 1, stride):
            tile = large_image[y:y+tile_size, x:x+tile_size]
            tiles.append(tile)
            
    return tiles
```

---

## 2. 결함 데이터 증강 (Defect Augmentation)

반도체 결함 샘플은 매우 희귀합니다. 따라서 정상 이미지 위에 가상의 결함(Spot, Scratch)을 정밀하게 합성하여 학습 데이터를 늘리는 작업이 필수입니다.

```python
import albumentations as A

def semiconductor_aug():
    """
    반도체 이미지 특성에 맞는 증강 전략
    """
    return A.Compose([
        A.RandomRotate90(p=0.5), # 반도체 패턴은 90도 회전에도 일관됨
        A.HorizontalFlip(p=0.5),
        A.RandomBrightnessContrast(p=0.2), # 현미경 조도 변화 대응
        A.GaussNoise(var_limit=(10.0, 50.0), p=0.3), # 센서 노이즈 시뮬레이션
    ])
```

---

## 🛠️ 실무 팁: "나노 세계의 데이터 관리"

- **TIFF Handling**: 반도체 이미지는 무손실 압축 포맷인 `.tiff`를 주로 사용합니다. 8비트가 아닌 **16비트 정밀도**를 가진 경우도 많으므로, 일반적인 OpenCV `imread`보다는 `tifffile` 라이브러리를 사용해 데이터 손실 없이 읽어오는 것이 중요합니다.
- **Background Normalization**: 웨이퍼의 미세한 굴곡으로 인해 이미지의 밝기가 균일하지 않을 수 있습니다. **Flat-field Correction**을 통해 배경을 평평하게 고른 뒤 결함을 탐지해야 오검출을 줄일 수 있습니다.
- **Defect Class Imbalance**: 수천 장의 정상 이미지 사이에 단 한 장의 불량 이미지가 섞여 있습니다. 학습 시 **Weighted Loss**나 **Synthetic Minority Over-sampling (SMOTE)** 기법을 통해 불량 클래스에 더 큰 가중치를 두어야 합니다.

---
- **[다음 단계: Part 2. Defect Detection Models](./Part_2_Model.md)**
- **[이전 단계: CS10 Index](./README.md)**
