# Case 2.1: 식각 공정 플라즈마 가상 계측 (Virtual Metrology)
> **"보이지 않는 플라즈마의 파동을 데이터로 읽어, 나노 단위의 식각 깊이를 예측합니다."**

본 사례연구는 반도체 제조의 핵심인 식각(Etching) 공정에서 설비 센서 데이터를 활용하여 실제 계측 없이도 결과값을 실시간으로 예측하는 **가상 계측(Virtual Metrology)** 기술을 다룹니다.

## 🎯 Mission
- **목표**: 식각 두께(CD/Depth) 예측 오차 0.5nm 이하 달성.
- **ROI**: 계측 병목 해소로 리드타임 15% 단축 및 값비싼 물리 계측 장비 의존도 감소.
- **기술 스택**: Transformer (Encoder-only), Robust Scaler, 1D-CNN.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Sensor): 플라즈마 RF 파형과 센서 로그](./Part_1_Data.md)**
2. **[Part 2. 모델(Transformer): 다변량 시계열의 맥락 이해](./Part_2_Model.md)**
3. **[Part 3. 학습(Calibration): 설비 간 편차(Chamber mismatch) 보정](./Part_3_Train.md)**
4. **[Part 4. 평가(Metrology): 계측 데이터와의 상관관계 분석](./Part_4_Eval.md)**
5. **[Part 5. 고도화(FDC): 이상 탐지 및 분류 시스템(Fault Detection)](./Part_5_Advanced.md)**

---

# Case 2.1 Part 1. 식각 데이터: 플라즈마 RF 파형과 고주파 센서

식각 공정 데이터는 '플라즈마'라는 매우 불안정한 물리적 상태를 센서로 포착한 것입니다. 전압(Voltage), 전류(Current), 위상(Phase) 등이 초고속(0.1s~1ms)으로 로깅됩니다.

## 1. 전처리: 스테이지 분할 (Step Alignment)
식각 공정은 '가스 주입 -> 전원 인가 -> 식각 -> 배기'의 여러 단계로 이루어집니다. 가상 계측은 실제 식각이 일어나는 **'Main Etch'** 구간의 데이터만 추출하는 것이 핵심입니다.

```python
def align_etch_steps(df, threshold_power=100):
    """
    RF 전력이 인가된 'Main Etch' 구간만 슬라이싱
    """
    etch_mask = df['RF_Power'] > threshold_power
    df_etch = df[etch_mask].copy()
    return df_etch
```

## 2. 피처 엔지니어링: 고주파 성분 추출
RF 파형 데이터의 RMS(Root Mean Square) 뿐만 아니라, 하모닉(Harmonics) 성분이나 임피던스(Impedance) 변화율을 피처로 사용하면 플라즈마의 미세한 변화를 더 잘 포착할 수 있습니다.

---

## 🛠️ 실무 팁: "물리적 도메인의 결합"
- **Chamber Masking**: 동일한 장비라도 '챔버'마다 물리적 특성이 다릅니다. 챔버 ID를 임베딩(Embedding) 벡터로 모델에 입력하여 멀티-챔버 학습을 구현하세요.
- **Data Drift**: 식각 공정은 진행될수록 챔버 내부에 부산물(Polymer)이 쌓여 센서 값이 드리프트됩니다. 이를 보정하기 위해 **'설비 가동 시간(Time since maintenance)'**을 외부 피처(Covariate)로 반드시 포함해야 합니다.

---
- **[다음 단계: Part 2. Transformer 기반 시계열 예측 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
