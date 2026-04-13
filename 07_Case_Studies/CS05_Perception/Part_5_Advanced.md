# CS05 Part 5. Advanced Perception: 지능을 넘어 통찰로

> **"하나의 센서가 틀릴 수 있다는 것을 인정할 때 비로소 진정한 자율주행이 시작됩니다. 레이더와 카메라의 의견을 조율하여 최종 결론을 내립니다."**

인지의 고도화 단계에서는 센서 데이터의 상호 보완(Sensor Fusion)과 현재를 넘어 미래의 궤적을 예측하는 기술이 핵심입니다.

---

## 1. 전방 감지 센서 융합 (Late Fusion)

카메라가 찾은 박스와 레이더가 찾은 물체를 거리와 속도 기준으로 매칭합니다.

```python
def late_fusion(camera_boxes, radar_objects):
    """
    camera_boxes: [[x1, y1, x2, y2], ...]
    radar_objects: [{'distance': d, 'velocity': v}, ...]
    """
    fused_results = []
    for c_box in camera_boxes:
        # 카메라 박스 중앙값과 가장 가까운 레이더 물체 매칭
        match = find_nearest_radar_match(c_box, radar_objects)
        
        if match:
            # 카메라의 위치 정보 + 레이더의 정확한 거리/속도 정보 병합
            fused_results.append({
                'box': c_box,
                'dist': match['distance'],
                'vel': match['velocity']
            })
    return fused_results
```

---

## 2. 주행 경로 및 궤적 예측 (Trajectoty Prediction)

내 차 앞의 차가 앞으로 3초 동안 어디로 움직일지 예측하여 사고를 예방합니다.

```python
import torch

class PathPredNet(torch.nn.Module):
    def __init__(self):
        super(PathPredNet, self).__init__()
        # 과거 2초(20프레임)의 궤적을 입력받아 미래 3초(30프레임)을 예측
        self.lstm = torch.nn.LSTM(input_size=2, hidden_size=64, num_layers=2)
        self.fc = torch.nn.Linear(64, 2) # [x, y] coordinates

    def forward(self, history):
        out, _ = self.lstm(history)
        prediction = self.fc(out[-1])
        return prediction
```

---

## 🛠️ 실무 트러블슈팅 팁: "비 내리는 밤, 카메라가 먹통이라면?"

1. **Degraded Mode**: 센서 오염이나 악천후로 카메라 인지 신뢰도가 급격히 낮아질 경우, 시스템은 **'레이더+정밀지도(HD Map)'** 위주로 주행하는 비상 모드로 전환(Fail-Safe)해야 합니다.
2. **Occupancy Grid Mapping**: 객체 하나하나를 찾는 데 실패하더라도, '저 공간은 차가 지나갈 수 없는 영역이다'라는 **점유 격자 지도**를 실시간으로 업데이트하면 안전 거리를 확보할 수 있습니다.
3. **Communication (V2X)**: 내 센서로 안 보이는 사각지대의 정보(예: 골목에서 튀어나오는 차)를 주변 인프라로부터 받아 인지 모델의 입력으로 넣는 연구가 활발합니다.

---
- **[다음 케이스: CS06. ADAS 신뢰성 설계](../CS06_Reliability/README.md)**
- **[이전 단계: Part 4. Safety Metrics](./Part_4_Eval.md)**
