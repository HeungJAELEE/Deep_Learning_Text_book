# CS09 Part 3. Anomaly Detection: 침묵 속의 비명 포착하기

> **"고장은 흔치 않습니다. 그래서 AI는 '정상이 무엇인지'를 완벽하게 배운 뒤, 거기서 조금이라도 벗어나는 모든 것을 의심해야 합니다."**

플랜트 데이터의 99.9%는 정상입니다. 따라서 고장을 맞히는 분류 모델보다는, 정상 데이터를 학습하고 그와 다른 패턴을 찾아내는 **비지도 학습(Unsupervised Learning)** 기반의 이상 탐지가 실무의 핵심입니다.

---

## 1. Autoencoder 기반의 재구축 오차(Reconstruction Error)

정상 데이터를 압축했다가 복원하는 과정을 학습하면, 고장 데이터가 들어왔을 때 제대로 복원하지 못해 오차가 크게 발생합니다.

```python
import torch.nn as nn

class AnomalyDetector(nn.Module):
    def __init__(self, input_dim):
        super(AnomalyDetector, self).__init__()
        # Encoder: 데이터를 핵심 특징으로 압축
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 8) # 잠재 공간(Latent Space)
        )
        # Decoder: 압축된 데이터를 다시 복원
        self.decoder = nn.Sequential(
            nn.Linear(8, 32),
            nn.ReLU(),
            nn.Linear(32, input_dim)
        )

    def forward(self, x):
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded

# 이상 점수(Anomaly Score) 계산: 원본과 복원값의 차이(MSE)
# score = torch.mean((original - decoded)**2)
```

---

## 2. Isolation Forest를 이용한 전통적 이상 탐지

딥러닝이 부담스러운 경우, 데이터를 무작위로 분할하여 고립(Isolation)되는 정도를 측정하는 머신러닝 방식을 사용합니다.

```python
from sklearn.ensemble import IsolationForest

def train_isolation_forest(data):
    # contamination: 전체 데이터 중 예상되는 이상치 비율 (예: 1%)
    model = IsolationForest(contamination=0.01, random_state=42)
    model.fit(data)
    
    # 예측결과: 1(정상), -1(이상)
    preds = model.predict(data)
    return model, preds
```

---

## 🛠️ 실무 팁: "임계치(Threshold)의 예술"

- **Dynamic Thresholding**: 공장은 가동 초기, 안정기, 정지기마다 데이터의 변동성이 다릅니다. 고정된 숫자로 이상을 판단하지 말고, 최근 1시간의 평균 대비 몇 % 튀었는지를 보는 **'동적 임계치'**를 적용하세요.
- **Multivariate Analysis**: 온도 센서 하나만 보면 정상 범위 내일지라도, '온도는 낮은데 압력이 비정상적으로 높다'는 식의 **센서 간 관계(Correlation)** 오류가 더 치명적일 때가 많습니다. 모델에 가능한 많은 센서를 동시에 집어넣어야 하는 이유입니다.
- **False Alarm Fatigue**: 이상 탐지 모델이 너무 예민하면 현장 요원들이 알람을 무시하게 됩니다. **'3회 이상 연속으로 이상 판정이 날 때만 알람'**을 울리는 확증 필터링이 반드시 필요합니다.

---
- **[다음 단계: Part 4. Maintenance ROI & Fault Metrics](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Forecasting Model](./Part_2_Model.md)**
