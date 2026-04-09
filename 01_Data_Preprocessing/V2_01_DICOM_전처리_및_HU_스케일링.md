# V2_01. DICOM 표준 전처리 및 Hounsfield Unit 스케일링 (Medical Imaging)

의료 영상 파싱의 국제 표준인 **DICOM(Digital Imaging and Communications in Medicine)** 형식을 딥러닝 모델이 학습 가능한 형태로 변환하고, CT 영상의 물리적 수치인 **Hounsfield Unit(HU)**으로 정규화하는 과정을 다룹니다.

---

## 1. 전처리의 필요성
- **표준화**: 병원마다, 기기마다 다른 픽셀 값의 의미를 물리적인 'Radiodensity(방사선 밀도)'로 통일해야 합니다.
- **Windowing**: 인간의 눈으로는 인식 불가능한 넓은 범위(예: -1000 ~ 3000)를 특정 장기(폐, 간 등)에 맞춰 좁혀서(예: 0~255) 보여주어야 합니다.

## 2. 핵심 전처리 기법

### [가] Rescale Slope & Intercept 적용
DICOM 파일 내의 픽셀 값은 기기 원시 데이터이므로, 메타데이터에 포함된 Slope와 Intercept를 곱하고 더해 실제 HU 값으로 변환해야 합니다.
- $HU = PixelValue \times RescaleSlope + RescaleIntercept$

### [나] Window Setting (W/L)
- **Window Width (WW)**: 표시할 주파수 범위의 너비.
- **Window Level (WL)**: 표시할 범위의 중심점.
- **효과**: 뼈를 보고 싶으면 중심을 높게, 폐를 보고 싶으면 중심을 낮게 설정하여 특정 조직의 대조도를 극대화합니다.

## 3. 실무 구현 (PyDicom 활용)

```python
import pydicom
import numpy as np
import matplotlib.pyplot as plt

def load_dicom_to_hu(path):
    # [단계 1] DICOM 파일 로드
    dicom = pydicom.dcmread(path)
    image = dicom.pixel_array.astype(np.int16)
    
    # [단계 2] HU 변환 (Slope & Intercept 적용)
    # 이미지 밖의 영역을 -2000 등으로 처리하여 배경 노이즈 제거
    image[image == -2000] = 0 
    
    intercept = dicom.RescaleIntercept
    slope = dicom.RescaleSlope
    
    if slope != 1:
        image = slope * image.astype(np.float64)
        image = image.astype(np.int16)
        
    image += np.int16(intercept)
    return np.array(image, dtype=np.int16)

def apply_windowing(image, center, width):
    # [단계 3] Windowing 적용 (0~255 스케일링)
    img_min = center - width // 2
    img_max = center + width // 2
    windowed_img = np.clip(image, img_min, img_max)
    
    # 0 ~ 255 로 정규화
    windowed_img = ((windowed_img - img_min) / (img_max - img_min) * 255.0).astype(np.uint8)
    return windowed_img

# 실무 예시 (Lung Window: Center -600, Width 1500)
# dicom_image = load_dicom_to_hu('lung_ct.dcm')
# lung_img = apply_windowing(dicom_image, -600, 1500)

# plt.imshow(lung_img, cmap='gray')
# plt.show()
```

## 4. 실무 적용 시나리오
> [!IMPORTANT]
> **장기별 최적 Window 설정**  
> - **폐 (Lung)**: L: -600 / W: 1500 (공기가 많아 낮은 레벨)
> - **복부 (Abdomen)**: L: 40 / W: 350 (연부 조직 위주)
> - **뼈 (Bone)**: L: 400 / W: 1800 (밀도가 높아 높은 레벨)
> 딥러닝 모델에 입력할 때, 분석 대상 장기에 맞는 Windowing을 거친 채널과 원본 HU 데이터를 함께 입력하면 성능이 대폭 향상됩니다.

---
> [!TIP]
> **PII/PHI 제거 주의**  
> DICOM 파일 메타데이터에는 환자 이름, 생년월일이 평문으로 들어있습니다. [Chapter 28]에서 다룬 마스킹 기법을 적용하거나 `dataset.remove_private_tags()`를 통해 반드시 개인정보를 제거하고 학습 서버로 전송해야 합니다.
