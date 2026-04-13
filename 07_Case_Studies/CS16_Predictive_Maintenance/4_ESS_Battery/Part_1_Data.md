# Case 1.4 Part 1. 배터리 데이터: 충방전 프로파일에서 피처 추출하기

> **"배터리 데이터는 전압(Voltage), 전류(Current), 온도(Temperature)의 연속적인 변화로 구성됩니다. 단순히 시간순으로 나열하는 것보다 '충방전 사이클' 단위로 데이터를 정렬하는 것이 중요합니다."**

배터리 수명 예측의 핵심은 물리적 노화 상태를 나타내는 지표(Feature)를 얼마나 정교하게 뽑아내느냐에 있습니다.

---

## 1. 사이클 추출 및 기본 피처 엔지니어링
충전 시작부터 방전 완료까지를 하나의 단위(Cycle)로 정의하고, 각 사이클의 통계적 특징을 뽑습니다.

```python
import pandas as pd
import numpy as np

def extract_cycle_summary(df_cycle):
    """
    한 사이클의 시계열 데이터에서 요약 피처 생성
    """
    summary = {
        'avg_v': df_cycle['voltage'].mean(),
        'max_temp': df_cycle['temp'].max(),
        'total_capacity': df_cycle['current'].sum() * (1/3600), # Ah 단위 용량
        'internal_res': (df_cycle['voltage'].iloc[0] - df_cycle['voltage'].iloc[-1]) / df_cycle['current'].max()
    }
    return summary
```

## 2. IC/DV 분석 (Incremental Capacity)
배터리 전압 변화($dV$)에 따른 용량 변화량($dQ$)을 계산하여 ($dQ/dV$) 곡선을 얻습니다. 이 곡선의 피크(Peak) 위치와 높이는 배터리 내부 전극의 상태를 직접적으로 반영하는 고해상도 정보입니다.

```python
def calculate_ic_curve(voltage, capacity):
    """
    전압-용량 데이터로부터 dQ/dV 곡선 산출
    """
    dq = np.gradient(capacity)
    dv = np.gradient(voltage)
    ic = dq / dv
    return ic
```

---

## 🛠️ 실무 팁: "배터리 도메인의 특성"
- **SOC Drift**: 배터리는 사용 직후 전압이 출렁이는 현상(Relaxation)이 있습니다. 정확한 SOH 측정을 위해 설비가 완전히 멈춘 뒤 일정 시간(예: 30분) 후의 **OCV(Open Circuit Voltage)** 데이터를 활용하여 모델의 편향을 보정하세요.
- **Environmental Impact**: 동일한 배터리라도 영하의 기온에서 충전할 때 노화가 급속도로 진행됩니다. 외부 기온 데이터를 반드시 시계열 모델의 외부 변수(Static Covariate)로 포함해야 합니다.

---
- **[다음 단계: Part 2. TFT 기반 시계열 고도화 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
