# Case 1.5 Part 1. 로봇 데이터: 관절 부하 프로파일링

> **"로봇은 매번 같은 동작을 반복하지만, 들고 있는 물건의 무게(Payload)나 설치 각도에 따라 전류 값이 달라집니다. '진짜 고장'을 찾으려면 동작 시퀀스별로 데이터를 정규화해야 합니다."**

로봇 데이터의 핵심은 '동작의 반복성'을 기준으로 변동(Variance)을 분석하는 것입니다.

---

## 1. 동작 기반 시퀀스 정렬 (Motion-based Alignment)
로봇의 프로그램 스텝(Step) 정보와 연동하여, 동일한 동작 구간의 전류 데이터를 추출합니다.

```python
import pandas as pd

def extract_motion_segments(joint_data, program_step):
    """
    로봇 프로그램 단계별로 관절 데이터 분할
    """
    segments = {}
    for step in program_step.unique():
        # 특정 동작(예: Pick, Place, Move) 구간만 슬라이싱
        segments[step] = joint_data[joint_data['step'] == step]
    return segments
```

## 2. Dynamic Time Warping (DTW) 특징 추출
로봇의 움직임은 속도 제어기(Controller)의 영향으로 미세하게 시간이 늘어나거나 줄어들 수 있습니다. Euclidean Distance보다는 **DTW**를 사용하여 표준 패턴과의 거리를 측정하는 것이 마모 측정에 훨씬 정확합니다.

```python
from fastdtw import fastdtw
from scipy.spatial.distance import euclidean

def calculate_dtw_distance(current_seq, reference_seq):
    """
    정상 동작 궤적과 현재 동작 궤적 사이의 DTW 거리 산출
    """
    distance, path = fastdtw(current_seq, reference_seq, dist=euclidean)
    return distance
```

---

## 🛠️ 실무 팁: "물리적 변수 통제"
- **Lubrication Cycle**: 로봇 그리스(Grease)를 새로 주입한 직후에는 일시적으로 마찰이 늘어날 수 있습니다. 모델 학습 시 **그리스 주입 이력**을 피처로 넣어 '가짜 이상'을 방제하세요.
- **Warm-up Effect**: 아침 첫 가동 시 관절 내부 오일의 점도가 높아 전류가 높게 튑니다. 최소 15분의 워밍업 가동 데이터를 충분히 확보하여 시간대별 바이어스(Bias)를 보정해야 합니다.

---
- **[다음 단계: Part 2. TCN 기반 고속 시계열 예측 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
