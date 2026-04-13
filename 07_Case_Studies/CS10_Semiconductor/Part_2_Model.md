# CS10 Part 2. Inspection Model: 현미경보다 정밀한 눈

> **"수천 장의 정상 패턴 속에 숨은 단 하나의 미세 스크래치를 찾기 위해, AI는 픽셀 하나하나의 의미를 분해(Segmentation)합니다."**

반도체 검사 모델은 결함의 위치를 찾는 **Object Detection(객체 탐지)**과 결함의 형태까지 정밀하게 따내는 **Instance Segmentation(개체 분할)** 기법을 병행하여 사용합니다.

---

## 1. YOLOv8을 이용한 미세 결함 탐지 (Object Detection)

실시간 검사 장비에 탑재하기 위해 속도와 정확도의 밸런스가 좋은 YOLO 아키텍처를 주로 사용합니다.

```python
from ultralytics import YOLO

def train_semiconductor_yolo():
    # 1. 반도체 전용 결함 탐지 모델 정의
    model = YOLO('yolov8x.pt') # 대형 모델로 정밀도 확보
    
    # 2. 전용 데이터셋으로 전이 학습
    # data.yaml에는 Scratch, Spot, Bridge 등 반도체 결함 클래스 정의
    model.train(data='wafer_defect.yaml', epochs=100, imgsz=640)
    
    return model

def detect_defects(model, image):
    results = model.predict(image, conf=0.25) # 낮은 Threshold로 미세 결함 포착
    return results
```

---

## 2. 결함 영역 분할 (Instance Segmentation)

단순히 상자(Box)로 찾는 것보다 결함의 구체적인 면적을 계산하기 위해 픽셀 단위로 마스킹합니다.

```python
def segment_defects(image):
    """
    Segment Anything Model(SAM)이나 전용 Mask R-CNN 활용
    결함의 '면적'과 '길이'를 정밀하게 추출
    """
    # [Pseudocode]
    # mask = model.segment(image)
    # defect_area = np.sum(mask == 1)
    pass
```

---

## 🛠️ 실무 팁: "작은 물체(Small Object) 탐지의 한계 극복"

- **Feature Pyramid Network (FPN)**: 반도체 결함은 이미지 크기 대비 극도로 작습니다. 모델이 고차원 정보와 저차원(고해상도) 정보를 함께 사용하도록 FPN이 잘 설계된 아키텍처를 선택하세요.
- **Attention on Pattern**: 반도체 회로(Pattern)는 주기적이고 반복적입니다. 이 반복되는 패턴과 다른 '이질적인 점'에 모델이 집중하도록 **Self-Attention** 레이어를 추가하면 정확도가 비약적으로 향상됩니다.
- **Ensemble of Detectors**: 하나의 모델만 믿지 말고, 서로 다른 백본(ResNet, EfficientNet)을 가진 모델 2~3개를 앙상블하면 0.1%의 미검지율(Miss Rate)을 줄일 수 있습니다. 수율이 생명인 반도체 생산라인에서는 이 0.1%가 수천억 원의 가치가 있습니다.

---
- **[다음 단계: Part 3. Anomaly Detection for Wafer](./Part_3_Train.md)**
- **[이전 단계: Part 1. Nano-scale Image Data](./Part_1_Data.md)**
