# Case 1.3 Part 1. 공정 데이터: 고비용 실험 데이터의 특징

촉매 반응 공정 데이터는 일반적인 빅데이터와 정반대의 특성을 가집니다. 데이터의 양은 매우 적지만(Small data), 각 데이터 포인트 하나하나가 막대한 비용과 시간을 들여 얻은 고가치 정보입니다.

## 1. 독립 변수 (Control Factors)
반응 수율에 영향을 주는 주요 공정 변수들을 정의합니다.
- **T (Temperature)**: 반응기 내부 온도 ($150^\circ C \sim 450^\circ C$).
- **P (Pressure)**: 반응기 압력 ($1 \sim 100 bar$).
- **Concentration**: 촉매의 활성 금속 함량 ($0.1wt\% \sim 5.0wt\%$).
- **GHSV (Gas Hourly Space Velocity)**: 반응 가스의 유속.

## 2. 종속 변수 (Target Outcomes)
- **Conversion ($CO_2$ 전환율)**: 투입된 이산화탄소가 얼마나 반응했는가.
- **Selectivity (선택도)**: 원하는 회수 물질(예: 메탄올)이 얼마나 생성되었는가.
- **Yield (수율)**: 전환율 $\times$ 선택도. 최종적인 최적화의 대상입니다.

## 3. 데이터의 제약 사항
- **Sparsity**: 실험 데이터가 도메인 전체 공간($T \times P \times C$)에 비해 매우 드문드문 존재합니다.
- **Noise**: 실험 장비의 미세한 오차, 외부 기온 변화 등으로 인해 동일 조건에서도 결과값이 다를 수 있는 '노이즈'가 존재합니다.

```python
# 실험 데이터셋 예시 (Pandas)
import pandas as pd

data = {
    'Temp': [200, 250, 300, 350],
    'Press': [10, 20, 10, 40],
    'Cat_Conc': [0.5, 1.0, 1.5, 2.0],
    'Yield': [12.4, 25.8, 22.1, 48.5]  # 최종 레이블
}
df = pd.DataFrame(data)
```

## 4. 정규화 (Normalization)
변수 간의 단위 차이가 크기 때문에(온도는 300, 압력은 10 등), 알고리즘이 특정 변수에 편중되지 않도록 모든 변수를 $0 \sim 1$ 사이로 스케일링하는 과정이 필수입니다.

---

## 🛠️ 실무 팁: "Design of Experiments (DoE)"
- **Latin Hypercube Sampling (LHS)**: 베이지안 최적화를 시작하기 전, 초기에 몇 번의 실험을 수행할 때는 단순 무작위 샘플링(Random Sampling)보다 LHS 기법을 사용하여 실험 공간 전체를 골고루 덮는 것이 모델의 초기 정확도를 높이는 비결입니다.

---
- **[다음 단계: Part 2. 공정 반응 곡선을 예측하는 가우스 과정(GP) 모델링](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
