# CS10 Part 3. Anomaly Training: 정상 속의 비정상을 찾아서

> **"반도체 공정은 너무나 정밀하여, '결함'의 형태를 미리 다 알 수 없습니다. 그래서 AI는 '정상의 아름다움'을 학습하고, 거기서 1나노미터라도 벗어나는 것을 잡아냅니다."**

반도체 웨이퍼 검사에는 결함 샘플이 부족한 경우가 많으므로, 정상 이미지만으로 학습하는 **Anomaly Detection (이상 탐지)** 기술이 필수입니다. 특히 **PatchCore**와 같은 임베딩 기반 모델이 실무에서 극강의 성능을 보여줍니다.

---

## 1. PatchCore를 이용한 고해상도 이상 탐지

정상 이미지의 국소적인 특징(Patch)들을 메모리 뱅크에 저장하고, 새로운 이미지가 들어왔을 때 이와 가장 거리가 먼 부분을 결함으로 판단합니다.

```python
# [Pseudocode leveraging Anomalib]
from anomalib.models import Patchcore
from anomalib.data import TaskType

def train_wafer_anomaly():
    # 1. 모델 정의 (ResNet 등을 백본으로 사용)
    model = Patchcore(
        backbone="resnet18",
        layers=["layer2", "layer3"],
        num_neighbors=9
    )
    
    # 2. 정상 웨이퍼 이미지만으로 학습 (Unsupervised)
    # model.fit(train_dataloader)
    
    return model

def get_anomaly_heatmap(model, image):
    """
    결함이 의심되는 위치를 히트맵으로 시각화
    """
    # result = model.predict(image)
    # heatmap = result.anomaly_map
    pass
```

---

## 2. 결함 스코어링 및 임계치 설정

단순히 결함을 찾는 것을 넘어, 이 결함이 실제 수율에 영향을 줄 정도의 'Critical Defect'인지 점수화합니다.

```python
def calculate_defect_severity(anomaly_map, threshold=0.8):
    """
    anomaly_map: 픽셀별 이상 수치 (0~1)
    """
    # 1. 임계치 이상의 결함 픽셀 추출
    defect_mask = anomaly_map > threshold
    
    # 2. 결함의 크기(Size)와 강도(Intensity) 결합
    base_score = np.mean(anomaly_map[defect_mask])
    pixel_count = np.sum(defect_mask)
    
    severity_score = base_score * np.log1p(pixel_count)
    return severity_score
```

---

## 🛠️ 실무 팁: "공정 변화에 대응하는 AI"

- **Reference-based Comparison**: 반도체 회로는 반복적입니다. 현재 검사 구역을 바로 옆 동네(Neighbor Die) 혹은 표준 설계도(GDS)와 직접 1:1로 비교(Subtract)하여 차이점을 찾아내는 **Golden Template** 기법과 AI를 결합하면 오경보율을 획기적으로 낮출 수 있습니다.
- **Model Drift Monitoring**: 공정 장비의 노후화나 약품 교체로 인해 정상 이미지의 톤이 미세하게 변할 수 있습니다. 이를 AI가 '결함'으로 오해하지 않도록, 주기적으로 **대표 정상 데이터(Representative Normal)**를 업데이트해주는 운영 체계가 필요합니다.
- **Explainability (XAI)**: 결함이라고 판단한 이유를 히트맵으로 보여주는 것뿐만 아니라, 그 결함이 '스크래치'인지 '이물질'인지 **분류(Classification)**까지 연결해야 공정 엔지니어가 즉각 조치할 수 있습니다.

---
- **[다음 단계: Part 4. Inspection Speed & Latency](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Defect Detection Models](./Part_2_Model.md)**
