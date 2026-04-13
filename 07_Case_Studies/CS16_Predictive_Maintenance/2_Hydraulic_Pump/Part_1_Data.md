# Case 1.2: 유압 펌프의 압력 파형 분석 및 캐비테이션 탐지
> **"보이지 않는 유체의 흐름 속에 숨겨진 고장의 주파수를 찾아냅니다."**

본 사례연구는 중장비 및 제조 설비의 동력원인 '유압 펌프' 내부에서 발생하는 캐비테이션(기포 발생) 및 실린더 비정상 마모를 탐지하는 과정을 다룹니다.

## 🎯 Mission
- **목표**: 펌프 소손으로 이어지는 캐비테이션 현상을 초기에 99% 확률로 탐지.
- **ROI**: 유압 시스템 전체 세척 비용(수천만 원) 및 펌프 교체 비용 절감.
- **기술 스택**: CNN (Computer Vision), Librosa (Spectrogram), Bayesian Optimization.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(Pressure): 파형을 이미지로 변환하기](./Part_1_Data.md)**
2. **[Part 2. 모델(CNN): 미세한 노이즈 패턴의 시각적 학습](./Part_2_Model.md)**
3. **[Part 3. 학습(Transfer): 도메인 적응형 전이 학습 전략](./Part_3_Train.md)**
4. **[Part 4. 평가(Explanability): 왜 결함으로 판정했는가? (Grad-CAM)](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Multi-Sensor): 유온 및 청정도 데이터 결합 전략](./Part_5_Advanced.md)**

---

# Case 1.2 Part 1. 압력 데이터: 파형에서 이미지로(Spectrogram)

유압 펌프의 고장은 특정 압력 구간의 '떨림(Ripple)'으로 나타납니다. 이를 시계열로만 보기보다는 2차원 스펙트로그램(주파수+시간)으로 변환하면 CNN 모델이 훨씬 더 잘 학습합니다.

## 1. Short-Time Fourier Transform (STFT)
시계열 데이터를 일정 구간씩 잘라 주파수 변화를 한 장의 이미지로 만듭니다.

```python
import librosa
import numpy as np

def pressure_to_spectrogram(data, sr=2000):
    """
    유압 압력 로우 데이터를 멜-스펙트로그램으로 변환
    """
    S = librosa.feature.melspectrogram(y=data, sr=sr, n_mels=128)
    S_dB = librosa.power_to_db(S, ref=np.max)
    return S_dB # (128, N) 형태의 2D 어레이
```

## 2. 노이즈 제거와 데이터 평탄화
펌프 작동 중 발생하는 주기적 진동 외의 정적인 노이즈를 제거하여 고장 징후를 부각시킵니다.

---

## 🛠️ 실무 팁: "유압 데이터의 특성"
- **Air Ingress**: 유입된 공기로 인한 불규칙한 압력 튐(Spike)은 학습 데이터에서 '이상'으로 확실히 라벨링되어야 합니다. 그렇지 않으면 모델이 이를 정상적인 작동 노이즈로 오해할 수 있습니다.
- **High Sensitivity**: 유압 데이터는 밸브 개폐 등에 따라 매우 민감하게 변합니다. 공정 주기를 파악할 수 있는 **PLC 시퀀스 데이터**와 동기화하여 특정 공정(예: 클램핑) 구간에서만 분석하는 것이 정확도를 높입니다.

---
- **[다음 단계: Part 2. CNN 기반 결함 분류 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
