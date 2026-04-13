# CS09. 플랜트 운영(Plant): 공장의 미래를 예견하다

> **"수천 개의 센서 데이터가 하나의 '디지털 쌍둥이(Digital Twin)'로 모입니다. AI는 장비가 고장 나기 전, 스스로 이상 징후를 발견하고 경고합니다."**

본 패키지는 정유, 화학, 발전소 등 대규모 플랜트 설비의 효율을 극대화하기 위한 **예측 유지보수(Predictive Maintenance)**와 **디지털 트윈** 데이터 처리 기술을 다룹니다. 복잡한 시계열 데이터 속에서 통찰을 얻는 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

복잡한 센서 네트워크 데이터 분석 및 이상 탐지를 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 시계열 데이터 분석 및 전처리 (Pandas, Scipy)
pip install pandas scipy numpy

# 2. 딥러닝 기반 시계열 예측 (LSTM, GRU, Transformer)
pip install torch torchvision

# 3. 이상 탐지(Anomaly Detection) 모델 (PyOD)
pip install pyod

# 4. 산업 데이터 시각화
pip install plotly matplotlib seaborn
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Sensor Data Sync & Cleaning](./Part_1_Data.md)**: 
   - 온도, 압력, 유량 등 수천 개의 센서 데이터의 동기화 및 결측치 처리.
2. **[Part 2. Time-Series Forecasting Models](./Part_2_Model.md)**: 
   - LSTM 및 Transformer를 활용한 설비 부하 및 수명(RUL) 예측 모델링.
3. **[Part 3. Anomaly Detection Training](./Part_3_Train.md)**: 
   - 평상시 데이터를 학습하여 갑작스러운 고장 징후를 포착하는 비지도 학습(Unsupervised).
4. **[Part 4. Maintenance ROI & Fault Metrics](./Part_4_Eval.md)**: 
   - 조기 경보 정확도 및 고장 예방에 따른 비용 절감액(ROI) 산출.
5. **[Part 5. Digital Twin & Hybrid Modeling](./Part_5_Advanced.md)**: 
   - 물리 법칙(Physics)과 AI 데이터(Data-driven)를 결합한 하이브리드 모델링.

---

## 🧪 Quick Test: Simulated Sensor Stream

가상의 플랜트 센서 데이터(온도)를 생성하고 이동 평균(Moving Average)으로 흐름을 파악하는 기초 코드입니다.

```python
import numpy as np
import pandas as pd

def generate_sensor_stream(n_samples=1000):
    # 기본 온도 60도 + 노이즈 + 주기적 변동 시뮬레이션
    time = np.arange(n_samples)
    temp = 60 + np.random.normal(0, 0.5, n_samples) + 2 * np.sin(time / 50)
    
    # 가상의 고장 시점 주입 (점진적 온도 상승)
    temp[800:] += np.linspace(0, 10, 200)
    
    df = pd.DataFrame({'timestamp': time, 'temperature': temp})
    df['rolling_mean'] = df['temperature'].rolling(window=20).mean()
    return df
```

---
- **[이전 단계: 플랜트 운영 직무 가이드](../../Job_guide/J09_Plant_Operation_Digital_Twin.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**

---

## 📚 References & Resources

- **Digital Twin in Manufacturing**: "Digital Twin in Industry: State-of-the-Art" (Tao et al., 2018) - [IEEE Xplore](https://ieeexplore.ieee.org/document/8334460)
- **Time-Series Forecasting (Transformer)**: "Attention Is All You Need" (Vaswani et al., 2017) - [arXiv:1706.03762](https://arxiv.org/abs/1706.03762)
- **RUL Prediction (Deep Learning)**: "A Review of Deep Learning Methods for Remaining Useful Life Prediction" (Zhai et al., 2021)
- **Theory & Architecture**:
  - [C16: PINN (물리 엔진 기반 하이브리드 모델)](../../02_Deep_Learning_Models/Chapters/C16_PINN_Deep_Dive.md)
  - [C09: Transformer (시계열 변화 예측 전략)](../../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
