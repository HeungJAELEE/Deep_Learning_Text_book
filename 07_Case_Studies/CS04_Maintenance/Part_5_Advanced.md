# CS04 Part 5. Edge Streaming & Hybrid Model: 실시간 예지 보전 시스템

> **"모델은 데이터의 강물(Stream) 위에서 실시간으로 설비의 맥박을 짚어야 합니다."**

이 파트에서는 현장 설비에서 쏟아지는 데이터를 멈추지 않고 처리하는 **Streaming 추론** 구조와, 딥러닝과 물리 시뮬레이션을 결합하는 **Digital Twin** 전략을 다룹니다.

---

## 1. 실시간 스트리밍 추론 (Sliding Window)

배치(Batch) 처리가 아닌, 데이터가 들어올 때마다 큐(Queue)에 쌓고 가장 최신 윈도우를 추론하는 로직입니다.

```python
from collections import deque

class StreamingPdM:
    def __init__(self, model, window_size=50):
        self.model = model
        self.window_size = window_size
        # 고정 크기 큐 (최신 데이터 자동 유지)
        self.buffer = deque(maxlen=window_size)

    def process_new_data(self, new_sample):
        # 1. 버퍼에 새 샘플 추가
        self.buffer.append(new_sample)
        
        # 2. 윈도우가 가득 찼다면 추론 수행
        if len(self.buffer) == self.window_size:
            input_tensor = torch.tensor([list(self.buffer)], dtype=torch.float32)
            with torch.no_grad():
                prediction = self.model(input_tensor)
            return prediction.item()
        
        return None

# pdm_service = StreamingPdM(lstm_model)
# for sample in sensor_stream: 
#     res = pdm_service.process_new_data(sample)
```

---

## 2. 디지털 트윈(Digital Twin) 동기화 전략

딥러닝 모델의 예측값과 실제 물리 모델(가상 설비)의 시뮬레이션 값을 비교하여 모델을 보정합니다.

```python
def digital_twin_sync(ai_prediction, physics_sim_prediction):
    """
    AI와 물리 모델의 하이브리드 결합 예시
    """
    # 물리 모델은 '이론적 한계'를 알고 있고, AI는 '현장의 노이즈'를 잘 압니다.
    # 두 값의 가중 평균(Weighted Average)을 통해 최종 보전 결정
    
    alpha = 0.3 # 물리 모델 신뢰도
    final_decision = (1 - alpha) * ai_prediction + alpha * physics_sim_prediction
    
    return final_decision
```

---

## 🛠️ 실무 트러블슈팅 팁: "서버가 중단되면 데이터는 어떻게 되나?"

1. **Local Edge Buffer**: 메인 서버나 네트워크 장애 시 데이터를 잃지 않도록 엣지 단말기(Raspberry Pi, Jetson Nano 등)에 최소 1시간 분량의 원천 데이터를 파일로 캐싱하는 기능을 반드시 넣으세요.
2. **Watchdog System**: AI 추론 서비스 프로세스가 죽었을 때 자동으로 다시 살려주는 `Watchdog` 혹은 `Systemd` 서비스를 구성하는 것은 모델 성능보다 더 생존에 필수적입니다.
3. **Data Throttling**: 데이터량이 너무 많아 네트워크 부하가 걸린다면, 변화가 적을 때는 전송 주기를 줄이고 이상 징후가 보일 때만 전송 주기를 높이는 가변 샘플링 전략을 쓰세요.

---

## 🌟 축하합니다!
설비의 미래를 예측하는 PdM AI의 모든 과정을 마쳤습니다. 이제 여러분의 손끝에서 멈추지 않는 공장이 실현될 수 있습니다.

---
- **[이전 단계: Part 4. RUL Evaluation & Uncertainty](./Part_4_Eval.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
