# 🔍 J03. 품질 관리(QC) 및 비전 검사 가이드

<p align="center">
  <img src="https://img.shields.io/badge/Job-QC_Engineer-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Tech-Detection_/_Segmentation-red?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Scale-Real--time_Inspection-gold?style=for-the-badge" />
</p>

> **"지치지 않는 눈으로 품질의 완벽함을 증명합니다."**
>
> 품질 관리 직무는 육안 검사의 한계를 극복하기 위해 컴퓨터 비전(Computer Vision) 기술을 도입합니다. 단순히 '불량'임을 판정하는 것을 넘어, 불량의 정확한 위치와 유형을 데이터화하여 상위 공정에 피드백함으로써 불량의 근원을 차단하는 **'Smart QC'**의 파수꾼 역할을 수행합니다.

---

## 1. 산업 배경 및 AI 전환의 필연성

고도화된 제조 현장에서 품질 검사는 더 이상 사람이 감당할 수 없는 영역에 도달했습니다.

- **검사 피로도**: 초당 수십 개씩 쏟아지는 제품을 사람이 8시간 동안 집중해서 검사하는 것은 불가능하며, 이는 필연적으로 미검출(Escape)로 이어짐.
- **정밀도의 한계**: 마이크로 및 나노 단위의 미세 균열이나 회로 단선은 육안으로 식별 불가.
- **객관성 부족**: 검사원마다 불량 판정 기준이 미세하게 달라 데이터의 일관성이 떨어짐.

AI 비전 검사는 **'전수 검사'**, **'일관된 기준'**, **'실시간 피드백'**을 통해 품질 관리의 패러다임을 바꿉니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)

| 구분 | 내용 | 관련 기술 |
|:---:|:---|:---|
| **역할** | 자동 결함 탐지 및 분류, 측정 정밀화 | Defect Detection, Segmentation |
| **모델** | 실시간성 및 픽셀 단위 정밀도 확보 | **YOLO 시리즈**, U-Net, Anomaly Detection |
| **DATA** | RGB/IR 이미지, X-ray, 가시광선 데이터 | Image Files (TIFF, BMP, JPG) |
| **출력** | 결함 위치(Box), 마스크(Mask), 양불 판정 | Bounding Box, Pixel Map, Logic |

---

## 3. AI 도입 로드맵 (AI Roadmap)

```mermaid
graph TD
    A[자동 촬영 및 이미지 획득] --> B[이미지 전처리: 밝기/대비 보정]
    B --> C{비전 알고리즘 분기}
    C -- 일반 결함 --> D[Object Detection: YOLO]
    C -- 정밀 측정 --> E[Segmentation: U-Net]
    C -- 미학습 불량 --> F[Anomaly Detection: GAN/VAE]
    D --> G[양불 판정 및 분류]
    E --> G
    F --> G
    G --> H[불량 데이터 피드백 및 공정 개선]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: [전자] PCB 기판 미세 회로 결함 검사

* **배경**: 머리카락 1/10 굵기의 미세 회로에서 발생하는 단선과 쇼트를 AOI(Automated Optical Inspection) 장비가 다 잡지 못해 육안 검사가 병행됨.
- **AI 적용**: YOLO v11 기반의 실시간 객체 탐지 모델을 적용하여 미세 단선, 이물, 들뜸 등을 즉각 포착.
- **수치 결과**: 과검사율(Overkill) 70% 감소, 육안 검사 인력 80%를 공정 개선 업무로 전환.

### CASE 2: [배터리] 외관 찌그러짐(Dent) 및 긁힘(Scratch) 분류

* **배경**: 불량 유형에 따라 발생 공정이 다르나, 일반 검사기로는 단순 '불량'으로만 분류되어 원인 파악이 늦어짐.
- **AI 적용**: 인스턴스 세그먼테이션을 통해 결함의 형태(면적, 길이, 깊이감)를 정량화하고 불량 원인을 12개 카테고리로 자동 분류.
- **수치 결과**: 불량 유형 분류 정확도 98% 달성, 초기 공정 피드백 주축 마련.

### CASE 3: [의약/식품] 이물질 혼입 감지 (X-ray & Specular)

* **배경**: 투명한 용기 안의 미세한 유리 파편이나 금속 이물질은 일반 카메라로 식별이 어려움.
- **AI 적용**: X-ray 이미지 데이터를 학습한 딥러닝 모델을 통해 정형화되지 않은 이물질의 패턴을 감지.
- **수치 결과**: 미검출률(Escape) 0% 달성, 리콜 비용 위험군 제거.

### CASE 4: [데이터] Active Learning 기반 불량 라벨링 가속화

* **배경**: 비전 검사 도입 시 수만 장의 이미지에 직접 라벨링을 하는 데 막대한 시간 소요.
- **AI 적용**: 모델이 확신하지 못하는 데이터만 골라 엔지니어에게 확인받는 '액티브 러닝' 기법 도입.
- **수치 결과**: 라벨링 공수 90% 절감, 신규 불량 대응 속도 5배 향상.

---

## 5. 성과 검증 지표 (KPI & Metrics)

| KPI | 영문 명칭 | 정의 및 산식 | 목표치 |
|:---|:---|:---|:---:|
| **미검출률** | Escape Rate | (유출된 불량 / 실제 전체 불량) x 100 | **0% (직결)** |
| **과검사율** | Overkill Rate | (불량 판정된 정상 / 실제 전체 정상) x 100 | < 2% |
| **검출 정밀도** | mAP | 정밀도(Precision)와 재현율(Recall)의 평균 성능 | > 0.90 |
| **검사 속도** | Inspection FPS | 초당 처리 가능한 이미지 수 (라인 속도 연동) | > 30 FPS |

---

## 6. 면접 대비 Q&A

**Q1. 실제 현장에는 불량 데이터가 정상에 비해 압도적으로 적은데(Imbalance), 어떻게 학습합니까?**

- **Keywords**: Data Augmentation, Synthetic Data (GAN), Anomaly Detection.
- **Answer**: 컷아웃(Cut-out), 믹스업(Mix-up) 등 강력한 증강 기법을 사용합니다. 또한, 정상 데이터만 학습하여 다른 것을 찾아내는 **비지도 학습형 이상 탐지(Anomaly Detection)** 모델을 개발하여 학습 데이터 부족 문제를 우회합니다. 필요시 가상 환경(Unity 등)에서 합성 데이터(Synthetic Data)를 생성하여 학습에 활용합니다.

**Q2. 조명이나 카메라 각도 등 환경 변화로 모델 성능이 떨어질 때의 대처법은?**

- **Keywords**: Image Normalization, Contrast Enhancement, Robustness.
- **Answer**: 데이터 전처리 단계에서 히스토그램 평활화(Histogram Equalization)나 정규화(Normalization)를 통해 조명 편차를 제거합니다. 또한 학습 데이터에 다양한 조명 조건(Gaussian Blur, Brightness Shift)을 노이즈로 섞어 주어 환경 변화에 강인한(Robust) 모델을 구축합니다.

---

## 7. 추천 학습 경로 (Recommended Paths)

- **비전 모델 심화**: [C06. YOLO (You Only Look Once) 상세 분석](../02_Deep_Learning_Models/Chapters/C06_YOLO_Deep_Dive.md)
- **정밀 세그먼테이션**: [C07. U-Net 기반 의료 및 제조 이미지 분석](../02_Deep_Learning_Models/Chapters/C07_Unet_Deep_Dive.md)
- **데이터 증강 전략**: [01. 전처리 백과사전: 이미지 데이터 증강 기법](../../01_Data_Preprocessing/03_Image_Augmentation.md)

---

### 🌱 실무자 30초 요약
>
> 품질 비전의 끝은 **'Zero Escape'**와 **'Min Overkill'** 사이의 줄타기입니다. 어떤 모델을 쓰느냐보다, 현장에서 발생하는 불량의 물리적 특성(난반사, 미세 크랙 등)을 비전에 잘 담아낼 수 있도록 **조명(Lighting)과 렌즈(Lens)** 환경을 이해하는 능력이 함께 필요합니다.

---

- [💼 가이드 메인으로 돌아가기](../README.md)
- [🗺️ 산업별 AI 전지적 시점 (Mindmap)](../Industry_Map.md)
