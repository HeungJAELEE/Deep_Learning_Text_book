# CS08 Part 3. Action Logic: 찰나의 위험을 읽다

> **"쓰러진 자세보다 '쓰러지는 과정'이 더 중요합니다. AI는 점들의 궤적을 보고 단순한 피로에 의한 휴식과 실제 추락 사고를 구분합니다."**

단순히 한 프레임의 자세만 보는 것이 아니라, 연속된 프레임(Time-series)을 분석하여 **'낙상(Fall)'**이나 **'위험 구역 침범'** 같은 행동을 인식해야 합니다.

---

## 1. 시계열 기반 낙상 감지 (Fall Detection)

작업자의 중심점(Center of Mass)이 급격하게 낮아지는 속도와 자세의 각도를 분석합니다.

```python
import numpy as np

def detect_fall(keypoints_history, fps=30):
    """
    keypoints_history: (N_frames, 17, 3) 최근 1초간의 자세 데이터
    """
    # 1. 머리와 발목 사이의 수직 거리 계산
    head_y = keypoints_history[:, 0, 1] # Nose Y
    ankle_y = (keypoints_history[:, 15, 1] + keypoints_history[:, 16, 1]) / 2 # Ankle Y avg
    
    height_diff = ankle_y - head_y
    
    # 2. 높이가 급격히 감소하는 속도 (Velocity)
    velocity = np.diff(head_y) * fps
    
    # 3. 임계치 판단: 갑자기 키가 줄어들고(쓰러짐) 바닥에 누운 상태
    if np.max(velocity) > 1.5 and np.mean(height_diff[-5:]) < 0.3:
        return True # 낙상 발생 의심
    return False
```

---

## 2. LSTM 기반 행동 분류 모델 (Action Classifier)

인체 좌표 벡터를 입력받아 현재의 행동(작업 중, 휴식 중, 위험 행동 등)을 분류합니다.

```python
import torch
import torch.nn as nn

class ActionClassifier(nn.Module):
    def __init__(self, input_dim=34, hidden_dim=64, num_classes=5):
        super(ActionClassifier, self).__init__()
        # 입력: 17개 관절의 (x, y) 좌표
        self.lstm = nn.LSTM(input_dim, hidden_dim, batch_first=True)
        self.fc = nn.Linear(hidden_dim, num_classes)

    def forward(self, x):
        # x shape: (Batch, Sequence_length, 34)
        _, (h_n, _) = self.lstm(x)
        out = self.fc(h_n[-1])
        return out
```

---

## 🛠️ 실무 팁: "가짜 위험(False Positive) 걸러내기"

- **Non-Standard Pose**: 바닥에 떨어진 볼트를 줍기 위해 숙이는 동작과 쓰러지는 동작은 수학적으로 비슷할 수 있습니다. 이를 구분하기 위해 **'주변 컨텍스트'**를 학습에 넣으세요. (예: 근처에 작업 중인 설비가 있는가?)
- **Frame Sampling**: 30fps 데이터를 모두 쓰면 연산량이 많습니다. 5~10프레임 간격으로 건너뛰며(Skip) 분석해도 행동의 패턴은 충분히 읽을 수 있습니다.
- **Background Masking**: 사람의 뼈대 데이터(Joints)만 추출하여 LSTM에 넣으면 배경 노이즈에 영향을 받지 않아 모델이 훨씬 가볍고 강건해집니다.

---
- **[다음 단계: Part 4. Safety Coverage & Alarm Accuracy](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Human Pose Estimation Models](./Part_2_Model.md)**
