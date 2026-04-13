# Case 2.5 Part 1. 연주 데이터: 몰드 수위 및 격자형 온도 센서

연주 공정의 데이터는 몰드(Mold) 내부에서 응고되는 철강의 상태를 나타내는 **수위(Level)**와 **온도(Temperature)** 데이터가 핵심입니다. 특히 온도는 몰드 평면에 배치된 그리드 형태의 센서군으로부터 수집됩니다.

## 1. 다점 온도 센서 그리드 (Spatial Grid)
몰드 구리판 내부에는 수십 개의 열전대(Thermocouple)가 격자 구조로 매설되어 있습니다.
- **데이터 구조**: $[시간, 가로 위치, 세로 위치, 온도]$
- **전처리**: 결측 센서(Bad sensor)에 대한 보간(Interpolation) 처리가 필수적입니다. 주변 센서들의 값을 기반으로 공간적 가중치를 두어 보정합니다.

```python
import numpy as np
from scipy.interpolate import griddata

def interpolate_mold_temp(points, values, grid_x, grid_y):
    """
    격자형 센서 데이터 중 결측치를 공간 보간법으로 채움
    """
    return griddata(points, values, (grid_x, grid_y), method='cubic')
```

## 2. 몰드 수위 및 스토퍼 신호 (Level & Stopper)
용강 수위는 제품의 표면 품질과 직결되며, 이를 제어하기 위해 **스토퍼(Stopper)**의 위치 데이터와 동기화하여 분석합니다.
- **Stopper Position**: 수위 제어를 위해 노즐 개도를 조절하는 값.
- **Level Fluctuation**: 소용돌이나 편류에 의한 수위 흔들림 강도를 주파수 영역(FFT)에서 분석하여 공정 불안정성을 평가합니다.

---

## 🛠️ 실무 팁: "Heat Map Visualization"
- **2D Heat Map**: 1차원 시계열로만 보지 말고, 몰드 벽면의 온도 변화를 실시간 히트맵 영상으로 변환하여 관리하세요. 브레이크아웃(Breakout) 발생 시 온도가 고온에서 저온으로 전파되는 특유의 'V자 패턴'을 시각적으로 확인할 수 있어 AI 모델의 해석력을 높여줍니다.

---
- **[다음 단계: Part 2. 시공간 히트맵 동역학 모델링 (ConvLSTM)](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
