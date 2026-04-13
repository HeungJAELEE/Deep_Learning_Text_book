# Case 2.4 Part 1. 사출 데이터: Cavity 압력 파형 및 사이클 데이터

사출 공정 데이터는 용융된 플라스틱 부재(Resin)가 금형 내부로 주입되는 순간부터 냉각되어 배출될 때까지의 **압력 및 온도 변화**를 센서로 기록한 고해상도 시계열 데이터입니다.

## 1. 전처리: 사이클 동기화 (Cycle Alignment)
사출 공정은 매 사이클마다 아주 미세한 시간 차이가 발생합니다. 파형을 포인트 단위로 비교하기 위해서는 **DTW(Dynamic Time Warping)** 시스템이나 **주요 이벤트(예: 보압 시작 지점)**를 기준으로 시간축을 정렬하는 과정이 필수적입니다.

```python
import numpy as np
from fastdtw import fastdtw
from scipy.spatial.distance import euclidean

def align_injection_curves(curve_ref, curve_new):
    """
    DTW를 사용하여 새로운 사출 곡선을 기준(Reference) 곡선에 맞게 시간 정렬
    """
    distance, path = fastdtw(curve_ref, curve_new, dist=euclidean)
    aligned_new = [curve_new[p[1]] for p in path]
    return aligned_new
```

## 2. 피처 추출: VPM (Volumetric Pressure Monitor)
곡선의 전체 형태 외에도 공정의 핵심을 관통하는 물리적 피처들을 추출합니다.
- **VPM (압력 면적)**: 충전(Filling) 구간에서의 압력 적분값으로, 제품의 밀도와 직결됩니다.
- **Peak Pressure**: 최대 압력이 너무 높으면 플래시(Flash, 찌꺼기), 너무 낮으면 미충전(Short-shot)이 발생합니다.
- **Cooling Rate**: 온도가 떨어지는 기울기를 통해 금형 냉각 채널의 이상 유무를 판단합니다.

---

## 🛠️ 실무 팁: "공정 레시피와 데이터 정규화"
- **Condition Normalization**: 주입 속도나 가열 온도 레시피가 변경되면 압력 파형의 베이스라인이 완전히 바뀝니다. 이를 위해 **'레시피 값'**과의 차이(Residual)를 학습에 사용하거나, 레시피 데이터를 보조 입력(External Input)으로 넣는 구조가 권장됩니다.

---
- **[다음 단계: Part 2. 파형의 형태적 특징을 포착하는 딥러닝 모델링](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
