# 03_02 Mixed Precision 학습 가속화 및 메모리 절약

최신 딥러닝 모델, 특히 고해상도 이미지를 다루는 모델은 FP32(32비트)로 학습할 때 VRAM을 대량으로 소비하며 학습 속도가 제한됩니다. PyTorch의 **자동 혼합 정밀도(AMP, Automatic Mixed Precision)**를 사용하면 학습 정확도는 유지하면서 속도는 최대 2배, VRAM 사용량은 절반 가까이 줄일 수 있습니다.

### 🔴 [문제 상황: Problem]

- **VRAM 부족 (OOM)**: 고해상도 이미지(Intel 프로젝트 등) 학습 시 배치 사이즈를 4~8 이상으로 키우기 힘들거나 아예 학습이 불가능한 현상.
- **연산 오버헤드**: FP32 연산은 최신 GPU(Turing, Ampere 이후)의 핵심 가속 장치인 '텐서 코어(Tensor Cores)'를 100% 활용하지 못함.
- **수치 불안정성**: 학습 전체를 단순히 FP16(16비트)으로만 돌리면, 기울기(Gradient) 값이 너무 작아져 0으로 소실되는 '언더플로우(Underflow)'가 발생하고 학습이 NaN을 뱉으며 중단됨.

### 🟢 [해결 코드: Solution Snippet]

현재 프로젝트(`Train.py`)의 `train` 루프에 `torch.cuda.amp`를 적용하여 성능을 극대화합니다.

```python
# [개선 전] - Train.py:L122~138 (표준 FP32 루프)
# loss.backward() -> self.optimizer.step()

# [개선 후] - AMP(autocast + GradScaler) 적용
from torch.cuda.amp import autocast, GradScaler

# 1. 훈련 시작 전 스케일러 초기화
scaler = GradScaler()

for step, (images, masks, _) in enumerate(train_data_loader):
    images = torch.from_numpy(np.stack(images)).float().to(self.device)
    masks = torch.from_numpy(np.stack(masks)).long().to(self.device)
    
    self.optimizer.zero_grad()
    
    # 2. 순전파 시 자동 정밀도 혼합 (FP16/FP32 선정)
    with autocast():
        outputs = self.model(images)
        loss = self.criterion(outputs, masks)
    
    # 3. 손실 스케일링 후 역전파 (언더플로우 방지)
    scaler.scale(loss).backward()
    
    # 4. 스케일링 해제 후 가중치 업데이트
    scaler.step(self.optimizer)
    scaler.update()
```

### 💡 [핵심 설명: How it works]

- **autocast()**: 행렬 곱셈이나 컨볼루션 등 FP16으로 해도 안전한 연산은 자동으로 16비트로 수행하여 속도를 높이고, 정밀도가 중요한 연산(Softmax, BatchNorm)은 32비트를 유지합니다.
- **GradScaler**: FP16의 좁은 표현 공간 때문에 사라지는 아주 작은 기울기 값에 큰 값을 곱해(Scale) 보존합니다. 가중치를 업데이트하기 직전에 다시 원래 크기로 줄여서 정확한 학습 결과를 보장합니다.
- **Tensor Cores**: AMP를 적용해야만 최신 GPU의 수천 개 텐서 코어가 풀파워로 가동되어 연산 처리량(Throughput)이 폭발적으로 늘어납니다.

### 🚀 [실무 적용 팁: Pro Tip]

- **배치 사이즈 2배 권칙**: AMP를 적용하면 VRAM 여유가 생깁니다. 이때 **배치는 반드시 8의 배수(예: 16, 32, 64...)**로 설정하십시오. GPU의 하드웨어 스케줄러가 8단위 연산에 최적화되어 있어 더 높은 가속 효과를 얻을 수 있습니다.
- **bfloat16 (BF16) 활용**: Ampere 아키텍처(RTX 30, A100 이후) 이상을 사용한다면 `bfloat16` 사용을 고려하십시오. `autocast(dtype=torch.bfloat16)`로 설정하면 `GradScaler` 없이도 언더플로우 걱정 없이 FP32와 유사한 학습 안정성을 얻을 수 있습니다.
- **NaN Loss 발생 시**: 만약 AMP 적용 후 Loss가 NaN이 된다면, 정규화(Normalization) 레이어의 수치적 안정성을 확인하거나, `GradScaler`의 초기 스케일 값을 조절해 보십시오.
