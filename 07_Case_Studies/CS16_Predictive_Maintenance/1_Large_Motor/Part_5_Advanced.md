# Case 1.1 Part 5. 현장 배포: 엣지 AI와 실시간 모니터링

> **"서버실의 모델이 현장의 모터 옆으로 내려왔을 때, 비로소 예지보전은 완성됩니다."**

진동 데이터는 용량이 크기 때문에 모든 raw 데이터를 클라우드로 전송하는 것은 비효율적입니다. 실시간 판정을 위해 현장 센서 노드(Edge)에서 직접 AI가 구동되어야 합니다.

---

## 1. 모델 최적화와 양자화 (Quantization)
대형 서버용 모델을 라즈베리 파이나 Jetson Nano 같은 임베디드 장비에서 돌리기 위해 모델의 크기를 줄이고 연산 속도를 높이는 과정이 필요합니다.

```python
import tensorflow as tf

# SavedModel을 TFLite로 변환 (8-bit Quantization)
converter = tf.lite.TFLiteConverter.from_saved_model('my_model')
converter.optimizations = [tf.lite.Optimize.DEFAULT]
tflite_model = converter.convert()

with open('model_quantized.tflite', 'wb') as f:
    f.write(tflite_model)
```

## 2. 엣지 가속 (TensorRT)
NVIDIA Jetson 환경에서는 **TensorRT**를 사용하여 FP16/INT8 연산 가속을 통해 모델 지연 시간(Latency)을 10ms 이하로 단축할 수 있습니다.

## 3. 현장 대시보드 연동
AI의 판단 결과를 공장 관제실의 SCADA/HMI와 연동하여 작업자가 즉시 인지할 수 있도록 합니다.

---

## 🛠️ 실무 팁: "공장의 현실에 대응하기"
- **Internet Outage**: 공장은 네트워크 단절이 빈번합니다. Edge에서 독립적으로 판정하고, 통신 복구 시 로그를 동기화하는 **Store-and-Forward** 구조를 설계하세요.
- **Sensor Calibration**: 시간이 흐름에 따라 센서 부착이 느슨해지면 진동 값이 변합니다. 물리적인 센서 점검 알람(Loose-fitting Detection)도 AI 로직에 포함하는 것이 좋습니다.
- **On-device FFT**: Python 보다는 C++ 환경에서 진동 처리를 최적화하여 CPU 부하를 20% 이하로 유지해야 설비 오동작을 막을 수 있습니다.

---
- **[이전 단계: Part 4. 모델 평가](./Part_3_Train.md)**
- **[CS16 메인으로 이동](../README.md)**
