# T07. U-Net (Segmentation) 트러블 슈팅 및 전처리 가이드

U-Net은 이미지의 모든 픽셀을 분류(Semantic Segmentation)하는 모델입니다. 대칭 구조와 건너뛰기 연결(Skip Connection)이 특징이며, 의료 영상이나 배경 제거(누끼 따기)에 널리 쓰입니다.

---

## 🔍 Step 1. 파라미터 핀포인트 사전

| 파라미터 | 상세 역할 | 실전 팁 |
|:---:|:---|:---|
| **Skip Connection** | Encoder 특징을 Decoder로 직접 전달 | 픽셀 단위의 정밀한 위치 정보를 복원하는 핵심 요소입니다. |
| **Bilinear Up-sampling** | 이미지 크기를 키우는 보간법 | Transposed Conv의 바둑판 현상을 줄이고 싶을 때 대안으로 사용합니다. |
| **Dice Coefficient** | Segmentation용 평가 지표/손실 함수 | 클래스 불균형(배경은 넓고 사물은 좁을 때)에 강력한 성능을 보입니다. |
| **Bottleneck** | 모델의 가장 깊고 좁은 부분 | 이미지의 가장 고차원적인 문맥(Context) 정보가 응축되는 곳입니다. |

---

## 2. 핵심 로직 이해 (Internal Logic)

- **Encoder (Contracting Path)**: 이미지의 전체적인 문맥(Context)을 파악하며 크기를 줄여나갑니다.
- **Decoder (Expanding Path)**: 줄어든 정보를 다시 키우며 정확한 위치(Localization) 정보를 복원합니다.
- **Skip Connection**: 축소 단계에서 잃어버린 미세한 경계선 정보를 복원 단계에 직접 전달하여 해상도를 높입니다.

---

## 📐 Step 2. 주요 트러블 슈팅 (Troubleshooting)

### ❓ 현상 1: 결과물에 바둑판 모양의 노이즈가 생겨요
- **원인**: **Checkerboard Artifact**. 복원(Up-convolution) 과정에서 픽셀들이 겹치며 발생하는 고유의 문제입니다.
- **해결**:
    - `ConvTranspose2d` 대신 `Resize` + `Conv2d` (Bilinear Interpolation) 조합을 사용하십시오.

### ❓ 현상 2: 훈련 데이터에서는 잘 되는데 경계선이 뭉개집니다
- **원인**: **데이터 증강 시 이미지와 마스크의 불일치**.
- **해결**:
    - 원본 이미지와 정답지(Mask)에 **동일한 난수(Seed)**를 적용하여 회전, 반전이 '함께' 일어나도록 구현했는지 반드시 확인하십시오.

---

## 📌 모델별 필수 전처리 마스터 (Pre-processing Essentials)

U-Net은 픽셀 단위의 정밀도가 생명이므로, 정답지와의 '동기화'가 전처리의 핵심입니다.

### 🍱 자료 자료형별 처리 방식
| 데이터 유형 | 핵심 전처리 (Preprocessing) | 주요 포인트 |
|:---:|:---|:---|
| **의료 영상 (DICOM)** | **HU Scaling & Clipping** | 뼈는 밝게, 장기는 어둡게 만드는 HU 값을 -1000~400 사이로 잘라내어 정규화하십시오. |
| **정답지 (Mask)** | **Binary/One-hot Encoding** | 배경은 0, 사물은 1인 '지도' 형태로 만드십시오. 정답지에는 절대 필터나 부드럽게(Smoothing) 처리를 하지 마십시오. |
| **고해상도 이미지** | **Patching / Sliding Window** | 이미지가 너무 크면 메모리가 부족하므로, 바둑판처럼 잘라서(Patch) 학습시키고 나중에 합치십시오. |

### 🔗 관련 전처리 라이브러리 (Pre-Treat Links)
1.  **의료 영상 특화 처리**: DICOM 파일의 물리적 값을 AI학습용 수치로 변환합니다.
    - 👉 **가이드**: [V2_01. DICOM 전처리 및 HU 스케일링](../../01_Data_Preprocessing/04_Medical_Bio/V2_01_DICOM_%EC%A0%84%EC%B2%98%EB%A6%AC_%EB%B0%8F_HU_%EC%8A%A4%EC%BC%80%EC%9D%BC%EB%A7%81.md)
2.  **영상 정합 및 보간**: 서로 다른 각도의 영상을 겹치거나 비어있는 픽셀을 채웁니다.
    - 👉 **가이드**: [V2_02. 의료 영상 레지스트레이션 및 보간](../../01_Data_Preprocessing/V2_02_%EC%9D%98%EB%A3%8C_%EC%98%81%EC%83%81_%EB%A0%88%EC%A7%80%EC%8A%A4%ED%84%B0%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EB%B3%B4%EA%B0%84.md)
3.  **데이터 품질 및 마스킹**: 개인정보 보호를 위해 의료 데이터를 비식별화하는 법을 익히십시오.
    - 👉 **가이드**: [V2_05. 의료 텍스트 및 영상 마스킹](../../01_Data_Preprocessing/04_Medical_Bio/V2_05_%EC%9D%98%EB%A3%8C_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EB%A7%88%EC%8A%A4%ED%82%B9.md)

---

## ✅ Step 5. 실전 디버깅 체크리스트

1. [ ] 이미지와 정답지(Mask)에 **동일한 데이터 증강(Seed 고정)**이 적용되었는가?
2. [ ] 정답지(Mask)가 0과 1 또는 One-hot으로 **정확히 라벨링** 되었는가? (보간에 의한 중간값 제거)
3. [ ] 의료 데이터의 경우, **HU(Hounsfield Unit) 스케일링**이 올바른 범위로 수행되었는가?
4. [ ] **Dice Loss** 등을 활용해 클래스 불균형 문제를 해결했는가?
5. [ ] **Skip Connection**을 통해 위치 정보가 손실 없이 전달되고 있는가?

---

## 💡 전문가의 한 줄 팁
> "U-Net 라벨링 데이터가 부족할 때는 탄성 변형(Elastic Deformation) 증강 기법을 써보세요. 장기가 숨을 쉬어 늘어나는 것과 같은 효과를 주어 소량의 마스크 데이터로도 높은 성능을 낼 수 있습니다."

---
- **[이전 장으로: U-Net 개념 학습 (C07)](../Chapters/C07_Unet_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
