# CS02 Part 2. VM & Prediction Architecture: 가상 계측 엔진 설계

> **"측정 장비가 없어도 센서 데이터만으로 제품의 품질을 0.01초 만에 예측합니다."**

이 파트에서는 고성능 앙상블 모델인 **XGBoost**를 활용하여 공정 파라미터로부터 품질 값(예: 박막 두께, 저항치 등)을 예측하는 가상 계측(VM) 시스템을 구축합니다.

---

## 1. XGBoost 기반 Regressor 구현

산업 데이터 특유의 비선형성과 이상치에 강한 XGBoost를 사용합니다.

```python
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

def train_vm_model(X, y):
    """
    X: 전처리된 공정 특징량 [Batch, Features]
    y: 실제 계측값 (Target)
    """
    # 1. 데이터 분할
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 2. 모델 파라미터 설정 (산업용 스탠다드)
    model = xgb.XGBRegressor(
        n_estimators=500,
        learning_rate=0.05,
        max_depth=6,
        subsample=0.8,
        colsample_bytree=0.8,
        objective='reg:squarederror',
        n_jobs=-1
    )
    
    # 3. 모델 학습
    model.fit(
        X_train, y_train,
        eval_set=[(X_test, y_test)],
        early_stopping_rounds=50,
        verbose=False
    )
    
    return model

# dummy_X, dummy_y = make_dummy_data('sensor')
# vm_engine = train_vm_model(dummy_X, dummy_y)
```

---

## 2. Real-time Inference Wrapper

배포 시 고속 추론을 위한 래퍼(Wrapper) 구조입니다.

```python
class VMService:
    def __init__(self, model_path):
        self.model = xgb.Booster()
        self.model.load_model(model_path)
        
    def predict(self, feature_vector):
        """
        feature_vector: Part 1에서 추출한 통계 특징량
        """
        dmatrix = xgb.DMatrix([feature_vector])
        prediction = self.model.predict(dmatrix)
        return prediction[0]

# service = VMService("vm_model.json")
# res = service.predict(new_sensor_data)
```

---

## 🛠️ 실무 팁: 하이퍼파라미터의 의미

- **Early Stopping**: 오버피팅(과적합)을 막는 가장 강력한 도구입니다. 검증 데이터 성능이 더 이상 좋아지지 않으면 학습을 즉시 멈춰야 현장에서의 일반화 성능이 보장됩니다.
- **n_jobs=-1**: 수백 개의 모델이 동시에 돌아가는 현장 서버에서는 리소스 경합이 발생할 수 있으므로, 서버 환경에 맞춰 CPU 코어 수를 제한하거나 조절하세요.

---
- **[다음 단계: Part 3. APC & Control Logic](./Part_3_Train.md)**
- **[이전 단계: Part 1. Sensor Data Engineering](./Part_1_Data.md)**
