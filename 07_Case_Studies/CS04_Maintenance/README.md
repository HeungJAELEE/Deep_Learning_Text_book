# CS04. 예지 보전(PdM): 멈추지 않는 설비를 위한 생존 분석

> **"소리만 듣고도 모터의 수명을 예측하며(RUL), 보이지 않는 열기로 누수를 잡아냅니다(Anomaly Detection)."**

본 패키지는 예지 보전 직무에서 가장 핵심적으로 다루는 세 가지 기술(잔수 수명 예측, 비지도 이상 탐지, 시계열 센서 퓨전)에 대한 **실행 가능한 코드 수준**의 딥다이브를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

시계열 및 열화상 기반 설비 진단을 위해 다음 라이브러리 설치가 필요합니다.

```bash
# 1. 시계열 데이터 처리 및 분석
pip install pandas numpy scipy statsmodels

# 2. 딥러닝 기반 시계열 예측 (LSTM, Transformer)
pip install torch torchvision torchaudio

# 3. 비지도 이상 탐지 (Autoencoder, GMM)
pip install scikit-learn pyod

# 4. 이미지(열화상) 전처리
pip install opencv-python pillow

# 5. 대시보드 및 시각화
pip install matplotlib seaborn plotly
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Sensor Denoising & Alignment](./Part_1_Data.md)**: 
   - 노이즈가 섞인 진동 데이터 필터링(Kalman/Moving Average) 및 멀티 센서 동기화.
2. **[Part_2. Architecture for PdM (LSTM & AE)](./Part_2_Model.md)**: 
   - 시계열 장기 의존성(LSTM) 모델 및 상시 감시용 오토인코더(Autoencoder) 설계.
3. **[Part_3. Maintenance Loss & Engine](./Part_3_Train.md)**: 
   - 수명 예측용 Log-Cosh Loss 및 정상 컨텍스트 기반 재구성 오차(Reconstruction Error) 학습.
4. **[Part_4. RUL Evaluation & Uncertainty](./Part_4_Eval.md)**: 
   - 예측 수명과 실제 수명의 오차(RMSE) 및 고장 시점의 불확실성 시각화.
5. **[Part_5. Edge Streaming & Hybrid Model](./Part_5_Advanced.md)**: 
   - 실시간 스트리밍 추론 구현 및 물리 모델 연동(Digital Twin) 전략.

---

## 🧪 Quick Test: Dummy Data Generation

모든 예제 코드는 다음 함수를 기반으로 작동합니다.

```python
import numpy as np
import pandas as pd
import torch

def make_dummy_data(case_type="time_series"):
    if case_type == "time_series":
        # 30일치 시간당 진동 센서 데이터 (T, Feature)
        time = np.arange(0, 720) # 24h * 30d
        base_signal = np.sin(time / 10) # 정상 사이클
        aging_trend = 0.005 * time # 시간이 갈수록 진폭 증가
        vibration = base_signal + aging_trend + np.random.normal(0, 0.1, 720)
        
        return pd.DataFrame({'vibration': vibration})
    
    elif case_type == "rul":
        # 고장 직전까지의 샘플 (Time-to-failure)
        x = torch.randn(1, 48, 4) # 48시간 데이터, 4개 센서
        y = torch.tensor([120.5]) # 남은 수명 120.5시간
        return x, y
```

---
- **[이전 단계: 설비 보전 직무 가이드](../../Job_guide/J04_Maintenance.md)**
- [메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)

---

## 📚 References & Resources

- **LSTM for Predictive Maintenance**: Based on "Long Short-Term Memory" (Hochreiter & Schmidhuber, 1997) and NASA's C-MAPSS dataset methodology.
- **RUL Prediction (Deep Learning)**: "Deep Learning for Remaining Useful Life Prediction" (Zheng et al., 2017)
- **Autoencoder for Anomaly Detection**: "Deep Learning for Anomaly Detection: A Survey" (Chalapathy et al., 2019) - [arXiv:1901.03407](https://arxiv.org/abs/1901.03407)
- **Theory & Architecture**:
  - [C03: RNN & LSTM (시계열 데이터 처리)](../../02_Deep_Learning_Models/Chapters/C03_RNN_LSTM_Deep_Dive.md)
  - [C16: PINN (물리 엔진 기반 예측)](../../02_Deep_Learning_Models/Chapters/C16_PINN_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
