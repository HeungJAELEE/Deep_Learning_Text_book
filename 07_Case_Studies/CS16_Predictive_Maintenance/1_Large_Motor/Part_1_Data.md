# Case 1.1 Part 1. 진동 데이터: 시간의 흔들림을 주파수로 번역하기

> **"진동 센서에서 쏟아지는 초당 수만 개의 로우(raw) 데이터는 그 자체로 의미를 갖기 힘듭니다. 핵심은 '특정 주파수' 대역의 에너지 변화를 포착하는 것입니다."**

진동 데이터는 가속도(Acceleration)나 속도(Velocity) 단위로 수집됩니다. 모터의 회전수(RPM)와 결합하여 고장 징후를 분석합니다.

---

## 1. 고속 푸리에 변환 (FFT) 및 스펙트로그램
진동 데이터는 시간 도메인에서 주파수 도메인으로 변환할 때 그 진가가 드러납니다. 베어링의 고유 결함 주파수를 찾아내기 위한 필수 과정입니다.

```python
import numpy as np
from scipy.fft import fft

def get_fft_features(signal, sampling_rate):
    """
    진동 신호에서 주파수 성분과 파워 스펙트럼 밀도 추출
    """
    n = len(signal)
    yf = fft(signal)
    xf = np.linspace(0.0, 1.0/(2.0/sampling_rate), n//2)
    
    # 파워 스펙트럼 (에너지)
    psd = 2.0/n * np.abs(yf[0:n//2])
    
    return xf, psd # 주파수축, 강도축
```

## 2. 슬라이딩 윈도우 기반 타일링
시계열 데이터의 '흐름'을 학습하기 위해 연속적인 시간 창(Time Window)으로 데이터를 쪼갭니다.

```python
def create_sequences(data, window_size=128):
    """
    (Samples, Features) -> (Batch, Window, Features) 형태로 변환
    """
    sequences = []
    for i in range(len(data) - window_size):
        sequences.append(data[i : i + window_size])
    return np.array(sequences)
```

## 🛠️ 실무 팁: "진동의 언어 이해하기"
- **Sampling Rate**: 모터의 최대 주파수 성분의 최소 2배 이상(나이퀴스트 이론)으로 수집해야 합니다. 통상 10kHz~50kHz가 사용됩니다.
- **Detrending**: 센서의 설치 기울기나 외부 요인으로 발생하는 'DC 편향'을 제거해야 FFT 결과가 깨끗하게 나옵니다.
- **RMS Value**: 복잡한 연산 전에 '전체 에너지'의 변화를 나타내는 RMS(Root Mean Square)를 먼저 모니터링하여 시스템의 급격한 이상을 빠르게 차단하세요.

---
- **[다음 단계: Part 2. LSTM-Autoencoder 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
