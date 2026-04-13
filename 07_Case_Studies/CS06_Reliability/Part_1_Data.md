# CS06 Part 1. Data Robustness: 최악의 상황을 가정하다

> **"맑은 날의 데이터만으로는 AI의 안전을 보장할 수 없습니다. 렌즈에 진흙이 튀고, 안개가 짙게 낀 '타락한 데이터'에서도 AI는 침착해야 합니다."**

신뢰성 엔지니어링의 시작은 모델이 무너질 수 있는 다양한 환경적 변수를 데이터셋에 주입(Data Corruption)하는 것입니다.

---

## 1. 이미지 타락(Image Corruption) 시뮬레이션

센서 오염, 야간 노이즈, 악천후 등을 인위적으로 생성하여 벤치마크 데이터셋을 구축합니다.

```python
import numpy as np
from PIL import Image
from imagecorruptions import corrupt

def test_on_corruptions(image_path):
    """
    하나의 원본 이미지에 대해 15가지 이상의 오염(Corruption) 적용
    """
    img = np.array(Image.open(image_path))
    
    # 1. 안개(Fog) 효과 적용 (심각도 1~5)
    foggy_img = corrupt(img, corruption_name='fog', severity=3)
    
    # 2. 가우시안 노이즈(Sensor Noise)
    noisy_img = corrupt(img, corruption_name='gaussian_noise', severity=2)
    
    # 3. 모션 블러(Motion Blur): 고속 주행 시 흔들림
    blurred_img = corrupt(img, corruption_name='motion_blur', severity=1)
    
    return foggy_img, noisy_img, blurred_img
```

---

## 2. 드문 케이스(Edge Cases) 선별 전략

단순히 많은 데이터를 모으는 것이 아니라, 모델이 확신을 가지지 못하는 '어려운 샘플' 위주로 데이터를 수집하여 학습 효율을 높입니다.

```python
def filter_hard_samples(model, data_loader, threshold=0.5):
    """
    모델의 자신감 점수가 threshold 이하인 데이터만 추출 (Active Learning용)
    """
    hard_samples = []
    
    for images, labels in data_loader:
        outputs = model(images)
        confidences = torch.max(torch.softmax(outputs, dim=1), dim=1)[0]
        
        # 자신이 없는 샘플만 리스트업
        indices = (confidences < threshold).nonzero()
        for i in indices:
            hard_samples.append(images[i])
            
    return hard_samples
```

---

## 🛠️ 실무 팁: "고장이 나도 죽지 않는 법"

- **Sensor Degraded Simulation**: 카메라 한 대가 갑자기 검은색 화면이 되거나 노이즈가 가득 찰 때, 인지 모델이 어떤 반응을 보이는지 테스트해 보세요. **'입력값이 이상하면 0(Ignore)으로 처리'**하는 전처리 로직이 안전 설계의 기초입니다.
- **Environmental Diversity**: 한국의 도로뿐만 아니라 눈이 많이 오는 노르웨이, 모래바람이 부는 중동 등 다양한 환경 데이터를 합성(Synthetic Data)하여 '전역적인 강건성'을 테스트해야 합니다.

---
- **[다음 단계: Part 2. Uncertainty-aware Models](./Part_2_Model.md)**
- **[이전 단계: CS06 Index](./README.md)**
