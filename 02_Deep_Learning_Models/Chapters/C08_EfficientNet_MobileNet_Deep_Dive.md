# C08. EfficientNet & MobileNet Deep Dive

> **트러블 슈팅 가이드**: [T08. 경량화 모델 트러블 슈팅 및 전처리](../Troubleshooting_Guides/T08_EfficientNet_MobileNet_Troubleshooting_Guide.md)
: 실무형 최고 효율 및 경량화

현대의 인공지능은 단순히 높은 정확도를 내는 것을 넘어, '얼마나 적은 자원으로 빨리 동작하는가'가 매우 중요합니다. MobileNet과 EfficientNet은 스마트폰부터 저사양 임베디드 기기까지 AI를 이식하기 위한 효율성의 정점을 보여주는 모델입니다.

---

## 1. 개요 및 역사 (Overview & History)

모델이 무거워지기만 하던 흐름 속에서 탄생한 '다이어트'형 모델들입니다.

- **2017년: MobileNet의 탄생**: 구글이 제안했습니다. 연산량을 획기적으로 줄인 'Depthwise Separable Convolution'을 도입하여 스마트폰에서 실시간 연산이 가능한 비전 모델 시대를 열었습니다.
- **2019년: EfficientNet의 혁명**: 구글 브레인의 Mingxing Tan 등이 제안했습니다. 깊이(Depth), 너비(Width), 해상도(Resolution)를 무작정 키우는 게 아니라, 최적의 비율로 효율적으로 키우는 '복합 스케일링(Compound Scaling)' 기법을 정립했습니다.

---

## 2. 내부 구조 (Internal Architecture)

효율성의 비밀은 연산 방식을 쪼개거나 비율을 계산하는 것에 있습니다.

| 모델 | 핵심 기술 | 상세 설명 |
|:---|:---|:---|
| **MobileNet** | **Depthwise Separable Conv** | 하나로 뭉쳐있던 연산을 '채널 방향'과 '공간 방향'으로 쪼개어 연산량을 약 8~9배 절감. |
| **EfficientNet** | **Compound Scaling** | 레이어를 깊게만 만드는 게 아니라 상하좌우 비율을 황금비율로 함께 키워 최고 성능 도출. |
| **Inverted Residual** | **Bottleneck 강화** | 작은 정보를 크게 부풀렸다가 다시 압축하는 방식을 통해 적은 파라미터로 깊은 정보 전달. |

---

## 3. 대표 모델 및 계보 (Famous Models & Lineage)

실무에서 '가성비'가 가장 좋은 모델들로 꼽힙니다.

- **MobileNet v1 ~ v3**: v2에서 Inverted Residual이, v3에서 자동 탐색(NAS)으로 찾은 최적의 구조가 적용되었습니다.
- **EfficientNet B0 ~ B7**: 기본형(B0)부터 초대형(B7)까지 있으며, B0만으로도 기존의 거대 모델인 ResNet-50의 성능을 뛰어넘는 경이로운 효율을 보여줍니다.
- **EfficientNetV2 (2021)**: 학습 속도까지 고려하여 더 빠르게 훈련할 수 있도록 개선되었습니다.

---

## 4. 동작 절차 (Step-by-Step Procedure)

1.  **입력**: 디바이스 환경에 맞는 크기의 이미지가 들어옵니다.
2.  **경량 특징 추출**: 쪼개진 연산(MobileNet)이나 정교한 비율(EfficientNet)을 통해 최소한의 연산으로 특징을 뽑습니다.
3.  **병목 구간 통과**: 핵심 정보만 남기고 불필요한 연산 낭비를 철저히 배제합니다.
4.  **결과 출력**: 매우 빠른 응답 속도로 분류 결과를 도출합니다.

---

## 🔗 필수 전처리 및 사전 연계 (Pre-Treat Links)

1.  **SHAP을 활용한 중요도 시각화**: 경량 모델이 어떤 피처를 보고 판단했는지 분석하여 모델을 더욱 다듬을 수 있습니다.
    - 👉 **관련 가이드**: [01_17. SHAP을 활용한 센서 중요도 시각화](../../01_Data_Preprocessing/01_17_SHAP%EC%9D%84_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B4%88%EA%B8%B0_%EC%8B%9C%EA%B0%81%ED%99%94.md)
2.  **GPU 병목 탐지 및 최적화**: 효율적인 모델인 만큼, 데이터 로딩 속도가 모델 연산 속도를 못 따라가는 현상을 사전에 방지해야 합니다.
    - 👉 **관련 가이드**: [03_01. GPU 병목 탐지 및 DataLoader 최적화](../../01_Data_Preprocessing/06_Engineering_MLOps/03_01_GPU_%EB%B3%91%EB%AA%A9_%ED%83%90%EC%A7%80_%EB%B0%8F_DataLoader_%EC%B5%9C%EC%A0%81%ED%99%94.md)

---

## 🛠️ 실무 구현 및 백본 활용

EfficientNet과 MobileNet은 그 자체로 가장 강력한 **경량 백본(Lightweight Backbone)**입니다.

- **프레임워크 비중**: 모바일 배포(TFLite)가 목적이라면 TensorFlow가 강점이 있고, 최신 연구용(Swin, EfficientNetV2 등) 기법 활용은 PyTorch가 유리합니다.
    - 👉 **[H01. Framework Comparison Guide](../Guides/H01_Framework_Comparison_Guide.md)**
- **추천 활용**:
    - **모바일/임베디드**: **MobileNet-v3 Small**
    - **가성비 최고 백본**: **EfficientNet-B0**
    - 👉 **[H02. Backbone Model Loading Guide](../Guides/H02_Backbone_Model_Loading_Guide.md)** (timm 및 torchvision 활용)
    - 👉 **[H03. Practical Recommendation Guide](../Guides/H03_Practical_Recommendation_Guide.md)**
- **배포 및 최적화**:
    - 👉 **[H04. ONNX Interoperability Guide](../Guides/H04_ONNX_Interoperability_Guide.md)** (모바일/임베디드 추론 가속)

---

## 💼 실전 활용 시나리오 (Usage)

- **[Case 1] 모바일 앱 실시간 필터**: 스마트폰 카메라 앱에서 사람의 얼굴을 인식해 실시간으로 스티커나 필터를 입힐 때 MobileNet이 사용됩니다.
- **[Case 2] 엣지 컴퓨팅 기기 분석**: 클라우드 서버에 연결할 수 없는 오지나 소형 드론에서 실시간으로 사물을 탐지할 때 EfficientNet-B0와 같은 경량 모델이 필수적입니다.
- **[Input/Output 형태]**:
    - **In**: `[Batch, 3, 224, 224]` (이미지)
    - **Out**: `[Classes]` (빠른 분류 결과)

---

## 5. 의사 코드 및 흐름도 (Code & Flowchart)

### 💻 의사 코드 (Pseudo-code)
```python
# MobileNet의 핵심: Depthwise Separable Conv
class MobileBlock(nn.Module):
    def __init__(self, in_ch, out_ch):
        super().__init__()
        # 1. 픽셀별 연산 (Depthwise)
        self.dw = nn.Conv2d(in_ch, in_ch, 3, groups=in_ch)
        # 2. 채널별 연산 (Pointwise)
        self.pw = nn.Conv2d(in_ch, out_ch, 1)

    def forward(self, x):
        return self.pw(self.dw(x))
```

### 🎨 알고리즘 흐름도 (Flowchart)
```mermaid
graph TD
    In[RGB Image] --> DSConv[Depthwise Separable Conv]
    DSConv --> IR[Inverted Residual Block]
    IR --> Pool[Global Avg Pool]
    Pool --> Out[Fast Prediction]
```

---

---

### 🌱 [왕왕초보를 위한 30초 요약]
- **MobileNet**: "통째로 들어있는 두꺼운 백과사전을 **가장 많이 찾는 단어장**으로 콤팩트하게 만든 **포켓 가이드북**과 같습니다."
- **EfficientNet**: "운동을 무조건 많이 하는 게 아니라, **최적의 식단과 운동 비율**을 계산하여 가장 적은 시간으로 근육량을 최대화하는 **스마트한 다이어트 전문가**와 같습니다."

---
- **[다음 장으로: Transformer (C09)](C09_Transformer_BERT_Deep_Dive.md)**
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
