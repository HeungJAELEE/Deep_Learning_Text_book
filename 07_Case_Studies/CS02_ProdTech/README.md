# CS02. 생산기술 및 수율 개선: 지능형 공정 구현 가이드

> **"측정하지 않고 예측하며(VM), 사람이 개입하기 전에 스스로 제어(APC)합니다."**

본 패키지는 생산기술 직무에서 가장 핵심적으로 다루는 세 가지 기술(Virtual Metrology, APC, Root Cause Analysis)에 대한 **실행 가능한 코드 수준**의 딥다이브를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

공정 데이터 분석 및 제어 로직 실행을 위해 다음 라이브러리 설치가 필요합니다.

```bash
# 1. 정형 데이터 처리 및 머신러닝
pip install pandas numpy scikit-learn

# 2. 고성능 앙상블 모델 (VM 및 RCA용)
pip install xgboost lightgbm catboost

# 3. 모델 해석 (Root Cause Analysis - SHAP)
pip install shap

# 4. 시계열 센서 처리 및 딥러닝
pip install torch torchvision torchaudio

# 5. 시각화
pip install matplotlib seaborn
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Sensor Data Engineering](./Part_1_Data.md)**: 
   - 설비 FDC 센서 데이터 정제 및 시계열 특징(Window Statistics) 추출.
2. **[Part_2. VM & Prediction Architecture](./Part_2_Model.md)**: 
   - 가상 계측을 위한 XGBoost 하이퍼파라미터 튜닝 및 실시간 추론 구조.
3. **[Part_3. APC & Control Logic](./Part_3_Train.md)**: 
   - 예측 기반 제어(Advanced Process Control)의 보정 알고리즘 구현.
4. **[Part_4. RCA & XAI Analysis](./Part_4_Eval.md)**: 
   - SHAP을 활용한 수율 하락 원인 인자(Root Cause) 랭킹 도출.
5. **[Part_5. System Integration](./Part_5_Advanced.md)**: 
   - 생산 현장 배포(Mishap detection) 및 데이터 드리프트 모니터링.

---

## 🧪 Quick Test: Dummy Data Generation

모든 예제 코드는 다음 함수를 기반으로 작동합니다.

```python
import pandas as pd
import numpy as np

def make_dummy_data(case_type="sensor"):
    if case_type == "sensor":
        # 1,000개의 웨이퍼/배터리 공정 데이터
        data = {
            'Temp_A': np.random.normal(200, 5, 1000),
            'Press_B': np.random.normal(50, 2, 1000),
            'Gas_Flow': np.random.normal(30, 1, 1000),
            'Process_Time': np.random.uniform(50, 60, 1000)
        }
        # 타겟: 가상 계측값 (예: 두께, 저항 등)
        target = 0.5 * data['Temp_A'] + 1.2 * data['Press_B'] + np.random.normal(0, 1, 1000)
        df = pd.DataFrame(data)
        return df, target
```

---
- **[이전 단계: 생산기술 직무 가이드](../../Job_guide/J02_Production_Technology.md)**
- [메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)

---

## 📚 References & Resources

- **Virtual Metrology (VM)**: "A Review of Virtual Metrology in Semiconductor Manufacturing" (Khan et al., 2007) - [IEEE Xplore](https://ieeexplore.ieee.org/document/4431872)
- **SHAP (XAI)**: "A Unified Approach to Interpreting Model Predictions" (Lundberg & Lee, 2017) - [arXiv:1705.07874](https://arxiv.org/abs/1705.07874)
- **Advanced Process Control (APC)**: *Overview of Model Predictive Control in Semiconductor Manufacturing*
- **Theory & Architecture**:
  - [C08: EfficientNet (비전 검사 최적화)](../../02_Deep_Learning_Models/Chapters/C08_EfficientNet_MobileNet_Deep_Dive.md)
  - [C04: Autoencoder (이상 탐지 및 차원 축소)](../../02_Deep_Learning_Models/Chapters/C04_Autoencoder_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
