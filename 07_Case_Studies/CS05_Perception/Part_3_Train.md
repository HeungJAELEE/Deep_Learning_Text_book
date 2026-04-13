# CS05 Part 3. Training & Real-time: 찰나의 판단력을 기르다

> **"주행 중 0.1초의 지연은 수 미터의 거리 오차로 이어집니다. 학습은 견고하게, 추론은 번개처럼 빠르게 만들어야 합니다."**

자율주행 인지 모델의 학습 포인트는 일반적인 이미지 분류와 다릅니다. 드문 상황(Edge Cases)에서도 작동해야 하며, 차량 내 제한된 컴퓨팅 자원에서 실시간으로 돌아가야 합니다.

---

## 1. 롱테일(Long-tail) 문제 해결을 위한 증강

사고 상황, 터널 진입 직후의 암순응, 낙하물 등 데이터셋에 적은 희귀 케이스를 인위적으로 보강합니다.

```python
import albumentations as A

def perception_train_augmentation():
    """
    주행 환경 특화 증강 기법
    """
    return A.Compose([
        # 1. 터널/야간 시뮬레이션: 갑작스런 명도 변화
        A.RandomBrightnessContrast(brightness_limit=(-0.4, 0.4), p=0.7),
        # 2. 센서 노이즈: 우천 시나 렌즈 오염 시뮬레이션
        A.GaussNoise(var_limit=(10.0, 50.0), p=0.3),
        # 3. 그림자 증강: 고가로나 가로수에 의한 패턴 노이즈
        A.RandomShadow(p=0.2)
    ])
```

---

## 2. TensorRT를 이용한 추론 가속화 (Optimization)

파이토치로 학습된 모델을 NVIDIA Orin 보드에서 최적 성능을 내도록 TensorRT로 변환합니다.

```python
# Pseudo-code for Exporting (실제 환경에서는 가동 중인 쉘에서 실행)
# model.export(format='engine', device=0, half=True) 

"""
1. FP16 (Half Precision): 메모리 사용량을 절반으로 줄이고 연산 속도 Up.
2. Layer Fusion: 여러 단계를 하나의 커널로 합쳐 연산 오버헤드 감소.
3. Calibration: INT8 변환 시 데이터 분포를 확인하여 정확도 손실 최소화.
"""
```

---

## 🛠️ 실무 팁: "학습 로그에서 놓치지 말아야 할 것"

- **Class Imbalance**: 도로 위에는 자동차가 보행자보다 훨씬 많습니다. `Focal Loss`를 사용하여 보행자나 자전거 같은 적은 클래스의 오답에 더 큰 벌점을 주어 학습 균형을 맞추세요.
- **Data Hard Mining**: 모델이 계속 틀리는 '어려운 샘플'(예: 밤중의 검은 차)을 별도로 모아 학습 루프에 더 자주 투입하는 **OHEM(Online Hard Example Mining)** 기법이 실무에서 매우 효과적입니다.

---
- **[다음 단계: Part 4. IoU & Distance Accuracy Metrics](./Part_4_Eval.md)**
- **[이전 단계: Part 2. Perception Arch](./Part_2_Model.md)**
