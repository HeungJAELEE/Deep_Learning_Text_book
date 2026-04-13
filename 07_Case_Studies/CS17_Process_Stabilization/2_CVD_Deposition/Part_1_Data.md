# Case 2.2: CVD 증착 코팅 두께 균일도 제어 (Soft-Sensing)
> **"보이지 않는 기체(Gas)의 흐름과 열의 분포를 데이터로 읽어, 가장 완벽한 박막을 입힙니다."**

본 사례연구는 화학 기상 증착(CVD) 공정 중 발생하는 가스 확산 불균형과 온도 편차를 AI 소프트 센서로 감지하여, 코팅 두께의 균일도(Uniformity)를 실시간으로 제어하는 기술을 다룹니다.

## 🎯 Mission
- **목표**: 박막 두께 편차(Uniformity) 1% 이내로 제어.
- **ROI**: 코팅 불량률 20% 감소 및 고가 가스 원부자재 사용 효율 최적화.
- **기술 스택**: Hybrid MLP (Physics-informed), Kalman Filter, Bayesian Regression.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(CVD): 가스 압력, 유량 및 히터 온도 프로파일링](./Part_1_Data.md)**
2. **[Part 2. 모델(Hybrid MLP): 물리 방정식과 딥러닝의 결합](./Part_2_Model.md)**
3. **[Part 3. 학습(Aging): 챔버 노후화 및 내부 오염도의 적응형 학습](./Part_3_Train.md)**
4. **[Part 4. 평가(Uniformity): 두께 산포 분석과 Cp/Cpk 지표](./Part_4_Eval.md)**
5. **[Part 5. 고도화(APC): 실시간 레시피 조정을 통한 자율 공정 제어](./Part_5_Advanced.md)**

---

# Case 2.2 Part 1. CVD 데이터: 가스 압력과 온도 시퀀스

CVD 공정 데이터는 챔버 내부에서 기체가 어떻게 반응하고 쌓이는지를 보여주는 '화학적 상호작용'의 기록입니다.

## 1. 전처리: 시계열 정규화 및 평탄화
CVD는 고진공 상태에서 진행되므로 센서 노이즈가 발생하기 쉽습니다. 가스 유량(Flow rate) 데이터의 미세한 맥동을 제거하기 위해 이동 평균(Moving Average)이나 Savitzky-Golay 필터를 적용합니다.

```python
from scipy.signal import savgol_filter

def smooth_cvd_signals(df, window_size=5):
    """
    CVD 센서 데이터의 고주파 노이즈 제거
    """
    smooth_df = df.copy()
    for col in ['Gas_Pressure', 'Heater_Temp_Center']:
        smooth_df[col] = savgol_filter(df[col], window_size, 3)
    return smooth_df
```

## 2. 피처 엔지니어링: 가스 주입 누적량(Total Flow)
단순 시점 데이터보다는 공정 진행 단계별로 주입된 **가스의 누적량**이 박막 두께와 더 높은 상관관계를 가집니다. 이를 적분 피처(Integral Features)로 변환합니다.

---

## 🛠️ 실무 팁: "물리적 인과관계의 이해"
- **Thermal Inertia**: 히터 파워를 올린다고 온도가 즉시 변하지 않습니다. 이 '열적 관성'으로 인한 시차(Time Delay)를 모델링하기 위해 지연 피처(Lagged Features)를 생성하세요.
- **Chamber Seasoning**: 챔버 벽면에 코팅이 쌓이는 '시즈닝' 상태에 따라 가스 흡착률이 달라집니다. **'이전 Batch 이후의 누적 공정 시간'**을 모델의 중요한 입력 변수로 활용하세요.

---
- **[다음 단계: Part 2. 물리 기반 Hybrid MLP 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
