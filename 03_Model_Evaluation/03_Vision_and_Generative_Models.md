# 🖼️ 시각 모델 및 이미지/비디오 생성 평가 (Vision & Generative Models)

> [!TIP]
> 생성형 AI 시대의 비전 평가는 픽셀 단위의 일치도보다는 생성된 이미지의 **'품질(Quality)'**과 **'다양성(Diversity)'**을 중점적으로 모델링합니다.

---

## 1. 전통적 품질 및 유사도 지표 (Intrusive)

정답 이미지(Ground Truth)가 있는 경우 픽셀 또는 통계적 차이를 측정합니다.

- **PSNR (Peak Signal-to-Noise Ratio)**: 
    - 최대 신호 대 잡음비. 주로 압축 손실 측정에 사용.
    - 값이 높을수록 원본과 픽셀값이 유사함 (단, 인간의 시각 인지와 비례하지 않음).
- **SSIM (Structural Similarity Index Measure)**:
    - 휘도, 대비, 구조 세 요소를 결합해 인간의 시각 시스템과 유사하게 차이를 측정.
- **LPIPS (Learned Perceptual Image Patch Similarity)**:
    - 딥러닝 네트워크의 특징 맵(Feature Map) 거리를 활용한 지표.
    - **인간의 지각적 유사도와 가장 유사한 지표**로 평가받음.

---

## 2. 생성 모델의 분포 평가 (Non-Intrusive)

정답 이미지 세트와 생성된 이미지 세트 전체의 통계적 거리를 측정합니다.

| 지표 (Metric) | 용도 (Usage) | 관련 표준 |
|:---:|:---|:---|
| **FID** | 이미지 품질 및 다양성 측정 (표준) | ISO/IEC 25059, NIST AI 100-1 |
| **IS** | GAN 성능(명확성/다양성) 평가 | ISO/IEC 24029 |
| **FVD** | 비디오 프레임 일관성 평가 | ISO/IEC 23001-11 |

---

## 3. 멀티모달 정렬 및 인터렉티브 평가 (Text-to-Image)

텍스트 프롬프트에 맞는 이미지가 생성되었는지 평가합니다.

- **CLIPScore**: 텍스트 임베딩과 이미지 임베딩 간의 코사인 유사도. 텍스트 지시 이행 능력 측정.
- **CLIP-IQA**: CLIP 아키텍처를 활용하여 No-Reference(정답 없음) 이미지 품질 평가.
- **DINO Score**: Self-supervised 학습 모델인 DINO를 활용해 이미지 간의 높은 수준의 의미적 유사도 측정.

---

## 🧩 심화 학습: 생성형 비전 모델 평가의 수학적 원리

### 1. FID (Fréchet Inception Distance)의 심층 구조
FID는 단순히 픽셀을 비교하는 것이 아니라, Inception-v3 네트워크가 추출한 **특징 벡터 분포($\mathcal{N}$)** 간의 거리를 측정합니다.

- **수학적 원리 (Formula)**:
  $$d^2((m_r, C_r), (m_g, C_g)) = \|m_r - m_g\|_2^2 + Tr(C_r + C_g - 2(C_r C_g)^{1/2})$$
  (여기서 $m$은 평균 벡터, $C$는 공분산 행렬을 의미함)

- **시각적 구조 (Feature Distribution)**:
```mermaid
graph LR
    A[Real Images] --> B(Inception v3)
    C[Gen Images] --> D(Inception v3)
    B --> E{Feature Space}
    D --> E
    E -- "Fréchet Distance" --> F[FID Score]
    style F fill:#f9f,stroke:#333,stroke-width:2px
```

> [!IMPORTANT]
> **실무 Insight**: FID는 특징 벡터가 **가우시안 분포(Gaussian Distribution)**를 따른다고 가정합니다. 따라서 실제 데이터가 복잡한 멀티모달 분포를 가질 경우 거리가 과대평가될 수 있으며, 표본 크기가 작을수록 점수가 불안정해지는 한계가 있습니다.

### 2. IS (Inception Score)와 다양성(Diversity)
IS는 생성된 이미지 $x$에 대해 예측된 클래스 $y$의 분포를 분석하여 선명도와 다양성을 동시에 평가합니다.

- **수학적 원리 (KL-Divergence)**:
  $$IS(G) = \exp(\mathbb{E}_{x \sim p_g} [KL(p(y|x) \| p(y))])$$
  - **Sharpness ($p(y|x)$)**: 특정 클래스로 확신이 있어야 함 (낮은 엔트로피).
  - **Diversity ($p(y)$)**: 전체 결과가 다양한 클래스에 골고루 퍼져야 함 (높은 엔트로피).

### 3. LPIPS: 인지적 유사도의 정점
PSNR/SSIM이 놓치는 '미세한 왜곡'을 잡기 위해 상위 레이어의 특징 맵 차이를 이용합니다.

- **Why 사용하나?**: 인간의 눈은 픽셀의 이동보다 **'질감(Texture)'**이나 **'구문(Context)'**의 변화에 더 민감합니다. LPIPS는 인간이 직접 매긴 유사도 점수와 가장 높은 상관관계를 보입니다.

---

## 🔍 비디오 생성 특화 검증 (Temporal Consistency)

비디오는 단일 프레임 품질뿐만 아니라 **'시간적 일관성'**이 중요합니다.
- **Warping Error**: 연속된 프레임 사이의 픽셀 흐름(Optical Flow) 차이를 측정하여 깜빡임(Flickering) 정도를 평가.
- **CLIP-Temporal**: 비디오 전체 시퀀스가 일관된 텍스트 의미를 유지하는지 확인.

---

## 🏗️ 실전 분석 벤치마크 (Practical Benchmark)

이미지 및 비디오 생성 모델은 분포의 유사성을 파악하는 것이 관건입니다.

| 지표 | SOTA | Good | Fail | 대응 가이드 | 관련 표준 |
|:---:|:---:|:---:|:---:|:---|:---|
| **FID** | $10 \downarrow$ | $10 \sim 30$ | $50 \uparrow$ | 데이터 다양성 보강 | ISO/IEC 25059 |
| **SSIM** | $0.95 \uparrow$ | $0.85 \sim 0.90$ | $0.7 \downarrow$ | 압축률/해상도 조정 | ISO/IEC 29170-2 |
| **LPIPS** | $0.1 \downarrow$ | $0.15 \sim 0.25$ | $0.4 \uparrow$ | 지각적 품질 향상 | ISO/IEC 25059 |
| **CLIPScore** | $0.35 \uparrow$ | $0.2 \sim 0.3$ | $0.15 \downarrow$ | 텍스트-이미지 정렬 | NIST AI 600-1 |

## 🛠️ 품질 저하 시 모델 개선 가이드 (Action Items)

| 문제 현상 | 원인 진단 | 개선 방향 (Solution) |
|:---:|:---|:---|
| **High FID** | 이미지 다양성 부족 | 데이터 증강($Augmentation$) 강화, 손실 함수에 $Diversity \, Penalty$ 추가 |
| **Low SSIM/PSNR** | 이미지 선명도 부족 | 고해상도 학습 데이터 확보, 초해상도($SR$) 기법 적용 |
| **High LPIPS** | 지각적 품질 저하 | **Perceptual Loss**(VGG-loss) 비중 확대, 최적화 모드 변경 |
| **Low CLIPScore** | 텍스트-이미지 불일치 | 텍스트 캡션 정교화, $Alignment$ 학습 데이터셋 추가 |

---
- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: 음향 및 음성 품질 평가](./04_Audio_and_Speech_Quality.md)**

---
*Reference: NotebookLM Source [27-51]*
