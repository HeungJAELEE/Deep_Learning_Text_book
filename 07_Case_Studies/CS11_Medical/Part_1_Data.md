# CS11 Part 1. Medical Format: 무채색 속의 깊이를 읽다

> **"의료 영상은 단순한 흑백 사진이 아닙니다. 색상(RGB) 대신 조직의 밀도(Density)와 입체적인 부피(3D Volume) 정보를 담고 있습니다."**

의료 현장에서 전산화 단층 촬영(CT)이나 자기 공명 영상(MRI) 데이터는 특수한 표준 형식을 따릅니다. 이를 위해 **DICOM**과 **NIfTI** 포맷을 다루는 법을 익혀야 합니다.

---

## 1. 하운스필드 단위 (Hounsfield Unit, HU)

CT 영상의 픽셀 값은 단순히 0~255가 아니라, 방사선 투과율에 따른 밀도를 나타내는 **HU** 단위를 사용합니다.

```python
import numpy as np

def apply_windowing(image, window_center, window_width):
    """
    특정 조직(예: 뼈, 폐, 연조직)을 잘 보기 위해 밝기 범위를 조정
    image: HU 단위의 원본 행렬
    """
    img_min = window_center - window_width // 2
    img_max = window_center + window_width // 2
    
    # 범위를 0~255로 맵핑
    windowed_image = np.clip(image, img_min, img_max)
    windowed_image = ((windowed_image - img_min) / (img_max - img_min) * 255.0).astype(np.uint8)
    
    return windowed_image

# 매뉴얼 윈도우 수치 예시
# Bone Window: center=400, width=1800
# Lung Window: center=-600, width=1500
```

---

## 2. 3D 데이터 구조 (Volumes & Slices)

NIfTI(.nii) 형식은 환자의 몸을 수백 장의 슬라이스로 자른 3D 덩어리 데이터를 담고 있습니다.

```python
import nibabel as nib

def read_nifti_data(nii_path):
    img = nib.load(nii_path)
    data = img.get_fdata() # (Width, Height, Depth)
    
    affine = img.affine # 영상의 공간적 위치 정보 (Matrix)
    print(f"Volume Shape: {data.shape}")
    print(f"Voxel Spacing: {img.header.get_zooms()}") # 실제 mm 단위 크기
    
    return data, affine
```

---

## 🛠️ 실무 팁: "의료 데이터의 특수성"

- **Spacing Resampling**: 촬영 장비나 환자마다 슬라이스 사이의 간격(mm)이 다를 수 있습니다. AI 모델이 입체적인 크기를 착각하지 않도록, 모든 데이터를 **'1x1x1 mm'**와 같은 동일한 간격으로 구격화(Resampling)하는 전처리가 필수입니다.
- **Data Privacy (De-identification)**: 환자의 이름, 생년월일 등 개인 식별 정보(PHI)는 DICOM 헤더에서 반드시 제거해야 합니다. 연구용 데이터셋 구축 시 가장 먼저 확인해야 할 법적 의무 사항입니다.
- **Multi-modal Fusion**: 동일한 환자의 CT(뼈 구조 위주)와 MRI(연조직 위주)를 겹쳐서(Registration) 분석하면 종양의 침범 범위를 훨씬 정확하게 알 수 있습니다.

---
- **[다음 단계: Part 2. Segmentation Architectures](./Part_2_Model.md)**
- **[이전 단계: CS11 Index](./README.md)**
