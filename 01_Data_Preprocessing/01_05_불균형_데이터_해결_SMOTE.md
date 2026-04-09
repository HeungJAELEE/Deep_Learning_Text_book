# 01_05 불균형 데이터 해결: SMOTE 및 하이브리드 샘플링

### 🔴 [문제 상황: Problem]

현업에서 마주하는 '신용카드 사기 탐지'나 '의료 진단' 데이터는 정상 클래스가 95% 이상을 차지하는 **불균형 데이터(Imbalanced Data)**인 경우가 많습니다. 이 데이터를 그대로 학습시키면 모델은 모든 샘플을 단순히 다수 클래스(정상)로 예측하기만 해도 95%의 높은 정확도를 기록하게 됩니다. 이른바 **'정확도의 역설(Accuracy Paradox)'**에 빠져 정작 중요한 소수 클래스(사기/질병)를 전혀 탐지하지 못하는 치명적인 편향이 발생합니다.

### 🟢 [해결 코드: Solution Snippet]

`imblearn` 라이브러리의 `SMOTEENN`을 사용하여 소수 클래스를 증식(Oversampling)함과 동시에, 경계선의 노이즈를 제거(Undersampling)하는 하이브리드 전략을 적용합니다.

```python
# [Terminal 실행] 
# conda activate pytorch-env
# pip install imbalanced-learn scikit-learn torch

import torch
import numpy as np
from sklearn.model_selection import train_test_split
from imblearn.combine import SMOTEENN
from imblearn.over_sampling import SMOTE

# 1. 데이터 준비 (Input Shape: (10000, 50))
X_raw = np.random.rand(10000, 50)
y_raw = np.array([0]*9500 + [1]*500)

# 2. [필수] 데이터 분할 - 샘플링 전 수행하여 Data Leakage 방지
X_train, X_test, y_train, y_test = train_test_split(
    X_raw, y_raw, test_size=0.2, random_state=42, stratify=y_raw
)

# 3. SMOTEENN 하이브리드 샘플링 (Oversampling + Clean)
# sampling_strategy: 소수 클래스 비율 조정 (0.5 = 다수 클래스의 50%까지 증식)
smote_enn = SMOTEENN(
    smote=SMOTE(sampling_strategy=0.5, k_neighbors=5, random_state=42),
    random_state=42
)

# 4. Train 데이터에만 적용 (Test 데이터는 원본 분포 유지)
X_resampled, y_resampled = smote_enn.fit_resample(X_train, y_train)

# 5. PyTorch Tensor 변환 및 Shape 확인
X_tensor = torch.FloatTensor(X_resampled) # Output Shape: (Batch_Resampled, 50)
y_tensor = torch.LongTensor(y_resampled)  # Output Shape: (Batch_Resampled,)

print(f"Resampled X Shape: {X_tensor.shape}")
print(f"Resampled y Count: {np.bincount(y_resampled)}")
```

### 💡 [핵심 설명: How it works]

1.  **SMOTE (Oversampling)**: 소수 클래스 데이터들 사이의 가상 선분을 긋고, 그 선분 위의 임의의 지점에 새로운 데이터를 생성하여 클래스 간 균형을 맞춥니다.
2.  **ENN (Undersampling)**: 생성된 데이터 중 다수 클래스와 너무 가깝게 겹치거나 경계선을 흐리는 노이즈 데이터를 제거하여 모델의 **결정 경계(Decision Boundary)**를 명확하게 만듭니다.
3.  **Hybrid Benefit**: 단순 SMOTE보다 오버피팅 위험이 적고, 모델이 소수 클래스의 특징을 더 잘 학습할 수 있도록 돕습니다.

### 🚀 [실무 적용 팁: Pro Tip]

-   **Data Leakage 주의**: SMOTE는 반드시 `train_test_split` 이후 **훈련 세트(Train Set)에만 적용**해야 합니다. 테스트 세트까지 샘플링하면 평가 결과가 비정상적으로 높게 나오는 '환각 현상'이 발생합니다.
-   **CPU-GPU 병목 해결**: SMOTE는 K-NN 연산을 사용하므로 CPU 부하가 큽니다. 학습 시 매번 샘플링하면 GPU 유휴(Idleness)가 발생하므로, 대용량 데이터는 미리 샘플링하여 **NVMe SSD에 캐싱**해 두는 것이 성능상 유리합니다.
-   **Tuning**: `sampling_strategy`를 무조건 1.0(50:50)으로 맞추기보다, 0.3~0.5 정도로 설정하여 소수 클래스의 특성을 보존하면서 불균형만 완화하는 것이 실무적으로 더 안정적일 수 있습니다.

> ⭐ (+보강: NotebookLM)
