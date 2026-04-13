# Case 2.3 Part 1. CMP 데이터: Spindle 전류 및 마찰 계수 신호

CMP 공정 데이터는 연마 헤드를 회전시키는 **Spindle 모터의 부하(Current)**와 웨이퍼-패드 사이의 **마찰 성분**을 고속으로 샘플링한 시계열 데이터입니다. 서로 다른 박막(질화막 vs 산화막)을 지날 때 발생하는 저항의 차이를 포착하는 것이 입문의 핵심입니다.

## 1. 전처리: 신호 평활화 (Smoothing)
CMP 장비 센서에서 수집된 로우(Raw) 데이터는 연마 패드의 요철이나 슬러리(Slurry) 공급 불균일로 인해 노이즈가 심합니다. 변화점을 정확히 찾기 위해 **Savitzky-Golay 필터**나 **Moving Average**를 적용하여 신호를 정제합니다.

```python
import pandas as pd
from scipy.signal import savgol_filter

def smooth_cmp_signal(df, column='Spindle_Current', window=51, poly=3):
    """
    Savitzky-Golay 필터를 사용하여 신호의 트렌드를 유지하며 노이즈 제거
    """
    df['Smooth_Signal'] = savgol_filter(df[column], window, poly)
    return df
```

## 2. 피처 엔지니어링: 윈도우 통계량 (Windowed Statistics)
단순한 순시값보다는 특정 시간 창(Window) 내의 통계적 변화가 박막의 경계면을 찾는 데 더 유용합니다.
- **Moving Variance**: 층이 바뀔 때 마찰력이 변하며 진동이 발생하므로 분산이 급증합니다.
- **Peak-to-Peak Energy**: 신호의 진폭 변화를 임계값과 비교하여 EPD의 보조 지표로 활용합니다.

---

## 🛠️ 실무 팁: "물리적 노이즈와 데이터의 격리"
- **Pad Condition**: 패드가 마모될수록 마찰 신호의 베이스라인이 상승합니다. 이를 보정하기 위해 **패드 가동 횟수(Wafer Count)**를 스케일링 인자로 사용하세요.
- **Step Masking**: 연마가 시작되기 전 패드가 웨이퍼에 안착되는 초기 불안정 구간은 분석에서 제외(Masking)해야 합니다.

---
- **[다음 단계: Part 2. 변화점 탐지(CPD) 기술의 원리와 모델링](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
