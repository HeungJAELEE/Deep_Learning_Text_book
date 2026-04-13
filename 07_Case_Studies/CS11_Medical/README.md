# CS11. 의료 영상(Medical): 생명을 살리는 픽셀

> **"의사의 눈을 보조하는 AI는 육안으로 판별하기 어려운 미세한 종양의 경계를 찾아냅니다. 픽셀 하나하나의 판독이 한 사람의 삶을 결정할 수 있습니다."**

본 패키지는 엑스레이(X-ray), CT, MRI 등 의료 영상 데이터를 활용한 **병변 탐지(Detection)** 및 **장기 분할(Segmentation)** 기술을 다룹니다. 의료 데이터 특유의 높은 정밀도 요구와 윤리적 고려 사항을 포함한 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

의료 영상 분석 및 DICOM 데이터 처리를 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 의료 영상 표준 데이터 형식(DICOM) 처리
pip install pydicom nibabel

# 2. 의료 영상 특화 딥러닝 프레임워크 (MONAI)
pip install monai

# 3. 영상 분할 및 모델링 (UNet, Swin UNETR)
pip install torch torchvision

# 4. 이미지 처리 및 가시화
pip install scikit-image itk opencv-python matplotlib
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Medical Imaging Formats (DICOM & NIfTI)](./Part_1_Data.md)**: 
   - 흑백 데이터의 깊이(Hounsfield Unit) 이해 및 3D 데이터 구조 분석.
2. **[Part 2. Segmentation Architectures (UNet to TransUNet)](./Part_2_Model.md)**: 
   - 의료 현장의 바이블인 UNet과 최신 Transformer 기반 분할 모델.
3. **[Part 3. Training with Limited Labels](./Part_3_Train.md)**: 
   - 레이블이 부족한 의료 환경을 위한 Semi-supervised 및 데이터 증강 기법.
4. **[Part 4. Clinical Accuracy & Dice Score](./Part_4_Eval.md)**: 
   - 겹침 정도를 측정하는 Dice Score와 임상적 신뢰도 평가 기준.
5. **[Part 5. AI in Clinical Workflow & Ethics](./Part_5_Advanced.md)**: 
   - PACS 시스템 연동과 AI 의료 기기 인증 및 윤리적 이슈.

---

## 🧪 Quick Test: DICOM Meta Exploration

의료 영상 파일(DICOM)에서 환자 정보와 촬영 장비의 메타데이터를 읽어오는 기초 코드입니다.

```python
import pydicom

def read_medical_meta(dicom_path):
    # DICOM 파일 로드
    ds = pydicom.dcmread(dicom_path)
    
    print(f"Modality: {ds.Modality}") # CT, MRI, DX 등
    print(f"Patient Name: {ds.PatientName}")
    print(f"Slice Thickness: {ds.SliceThickness} mm")
    
    # 이미지 데이터 (Pixel Array) 추출 및 정규화
    img = ds.pixel_array.astype(float)
    img = (img - np.min(img)) / (np.max(img) - np.min(img))
    return img
```

---

## 📚 References & Resources

- **U-Net**: "U-Net: Convolutional Networks for Biomedical Image Segmentation" (Ronneberger et al., 2015) - [arXiv:1505.04597](https://arxiv.org/abs/1505.04597)
- **MONAI Framework**: "MONAI: Medical Open Network for AI" - [monai.io](https://monai.io/)
- **Swin UNETR**: "Swin UNETR: Swin Transformers for Semantic Segmentation of Biomedical Images" (Hatamizadeh et al., 2022) - [arXiv:2201.01266](https://arxiv.org/abs/2201.01266)
- **Theory & Architecture**:
  - [C07: U-Net (의료 영상 분할의 표준)](../../02_Deep_Learning_Models/Chapters/C07_Unet_Deep_Dive.md)
  - [C09: Transformer (고해상도 컨텍스트 이해)](../../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)

---
- **[이전 단계: 의료 영상 직무 가이드](../../Job_guide/J11_Medical_Imaging.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
