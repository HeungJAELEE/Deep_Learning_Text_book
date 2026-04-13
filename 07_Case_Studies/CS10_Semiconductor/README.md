# CS10. 반도체(Semiconductor): 나노 세계의 보초병

> **"머리카락 굵기의 수만 분의 일인 회로 위에서, AI는 보이지 않는 먼지와 결함을 찾아냅니다. 수율(Yield) 1%의 향상은 수조 원의 가치를 창출합니다."**

본 패키지는 반도체 제조 공정 중 핵심인 **결함 탐지(Vision Inspection)**와 웨이퍼 상태 분석을 위한 딥러닝 기술을 다룹니다. 초정밀 이미지 속에서 '미세한 차이'를 구분해내는 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

초정밀 이미지 분석 및 고해상도 결함 탐지를 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 최신 객체 탐지 및 분할 (YOLOv8, Segment Anything Model)
pip install ultralytics segment-anything

# 2. 이미지 증강 및 전처리 (초정밀 픽셀 대응)
pip install albumentations opencv-python

# 3. 비지도 학습 이상 탐지 (PaDiM, PatchCore 등)
pip install anomalib

# 4. 현미경 이미지(TIFF 등) 처리
pip install tifffile scikit-image
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Nano-scale Image Data](./Part_1_Data.md)**: 
   - SEM(전자 현미경) 이미지 특성 및 고해상도 타일링(Tiling) 처리.
2. **[Part 2. Defect Detection Models](./Part_2_Model.md)**: 
   - 미세 결함 탐지를 위한 YOLOv8 및 가려진 결함 복원 기술.
3. **[Part 3. Anomaly Detection for Wafer](./Part_3_Train.md)**: 
   - 정상 패턴에서 벗어난 결함을 찾는 PatchCore 모델 활용법.
4. **[Part 4. Inspection Speed & Latency](./Part_4_Eval.md)**: 
   - 초당 수백 장의 웨이퍼를 검사하기 위한 추론 엔진 최적화(TensorRT).
5. **[Part 5. Root Cause Analysis (RCA)](./Part_5_Advanced.md)**: 
   - 결함 이미지를 넘어 공정 파라미터와 결합한 '불량 원인 분석'.

---

## 🧪 Quick Test: Wafer Defect Visualization

웨이퍼 이미지의 밝기 차이를 이용해 결함 후보지를 붉은색으로 표시하는 기초 코드입니다.

```python
import cv2
import numpy as np

def simple_defect_scan(image_path):
    # 1. 그레이스케일 변환 및 정규화
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    # 2. 가우시안 블러로 미세 노이즈 제거
    blurred = cv2.GaussianBlur(img, (5, 5), 0)
    # 3. 적응형 임계치(Adaptive Thresholding)로 결함 강조
    thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                 cv2.THRESH_BINARY_INV, 11, 2)
    
    # 4. 결함 면적(Blob) 계산
    num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(thresh)
    print(f"Detected Candidate Defects: {num_labels - 1}")
    return thresh
```

---
- **[이전 단계: 반도체 공량 직무 가이드](../../Job_guide/J10_Semiconductor_Vision_Inspection.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**

---

## 📚 References & Resources

- **Anomaly Detection (PatchCore)**: "Towards Total Recall in Industrial Anomaly Detection" (Roth et al., 2022) - [arXiv:2106.08265](https://arxiv.org/abs/2106.08265)
- **Segment Anything Model (SAM)**: "Segment Anything" (Kirillov et al., 2023) - [arXiv:2304.02643](https://arxiv.org/abs/2304.02643)
- **PaDiM**: "PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization" (Defard et al., 2020) - [arXiv:2011.08785](https://arxiv.org/abs/2011.08785)
- **Theory & Architecture**:
  - [C02: CNN (초정밀 픽셀 분석)](../../02_Deep_Learning_Models/Chapters/C02_CNN_Deep_Dive.md)
  - [C04: Autoencoder (비지도 이상 패턴 탐지)](../../02_Deep_Learning_Models/Chapters/C04_Autoencoder_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
