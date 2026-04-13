# Case 1.4 Part 1. 품질 데이터: 고분자 분자량 분포(MWD) 벡터

고분자 공정의 핵심 품질 지표인 MWD(Molecular Weight Distribution)는 단일 숫자가 아닌, 분자량이 어떻게 분포되어 있는지를 나타내는 **곡선 데이터**입니다.

## 1. 입력 데이터: 공정 센서 정보 (Features)
중합 반응기(Reactor)에서 실시간으로 수집되는 센서 데이터들입니다.
- **Reactor Temperature**: 중합 속도에 결정적인 영향을 주는 온도.
- **Monomer Flow**: 원료 투입량.
- **Hydrogen Feed**: 고분자 사슬의 길이를 조절하는 수소 투입량.
- **Catalyst Activity**: 촉매의 활성도 및 투입량.

## 2. 출력 데이터: MWD 곡선의 벡터화 (Labels)
분석 장비(GPC)에서 측정된 곡선을 AI가 학습하기 좋은 형태로 변환합니다.
- **Binning**: 무한한 곡선을 일정한 간격의 256개 혹은 512개의 '칸(Bin)'으로 나눕니다.
- **Normalization**: 곡선 아래의 총 면적을 1로 정규화합니다. 이 경우 MWD 곡선은 해당 분자량을 가진 고분자가 존재할 확률을 나타내는 **PDF(Probability Density Function)** 형태가 됩니다.

```python
# MWD 곡선 데이터 예시
import numpy as np

# X축: 분자량의 로그값 (log M)
log_m = np.linspace(2, 7, 256)

# Y축: 농도 (Intensity), 실제 데이터를 히스토그램 형태로 정규화
mwd_distribution = np.exp(-(log_m - 4.5)**2 / 0.5) 
mwd_distribution /= mwd_distribution.sum() # 합계를 1로 정규화
```

## 3. 데이터 동기화의 어려움
- **Time Lag**: 실제 센서 데이터가 입력된 시점과 샘플 채취 후 분석 장비에서 결과가 나오는 시점 사이에는 수 시간의 시차가 존재합니다.
- **Alignment**: 공정의 지연 시간(Retention Time)을 고려하여 센서 데이터의 구간(Window)과 품질 결과값을 정확히 매칭하는 정렬 과정이 전처리의 80%를 차지합니다.

---

## 🛠️ 실무 팁: "Derivative Features"
- **Rate of Change**: 절대적인 온도값뿐만 아니라, 온도의 변화율이나 압력의 미세한 떨림(Fluctuation)을 특징(Feature)으로 추가해 보세요. 중합 반응이 안정적으로 일어나는지를 판단하는 데 아주 중요한 단서가 됩니다.

---
- **[다음 단계: Part 2. 곡선 패턴을 인식하는 1D-CNN 모델 설계](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
