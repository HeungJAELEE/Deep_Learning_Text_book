# 03_01 GPU 병목 탐지 및 DataLoader 최적화

딥러닝 학습에서 GPU는 강력한 연산 장치이지만, CPU가 데이터를 준비해주는 속도가 느리면 GPU는 데이터를 기다리며 놀게 됩니다. 이를 '데이터 기아(Data Starvation)'라 하며, 이 병목을 해결하는 것이 학습 속도를 2~3배 이상 끌어올리는 가장 가성비 좋은 최적화 방법입니다.

### 🔴 [문제 상황: Problem]

- **GPU 유휴(Idleness)**: `nvidia-smi`로 확인했을 때 GPU 활용률(Utilization)이 80% 미만으로 요동치거나 낮은 수준에 머무는 현상.
- **데이터 기아 및 전처리 병목**: 복잡한 이미지 증강(Augmentation)이나 대규모 이미지 로딩 시, CPU 싱글 스레드만으로는 GPU의 연산 속도를 감당하지 못함.
- **HoL(Head-of-Line) Blocking**: 배치의 마지막 데이터 전처리가 끝날 때까지 전체 학습이 멈추는 비효율성 발생.

### 🟢 [해결 코드: Solution Snippet]

현재 프로젝트(`Train.py`)의 `num_workers=4` 설정을 아래와 같이 성능 최적화 파라미터를 추가하여 개선합니다.

```python
# [개선 전] - Train.py:L82~94
# train_loader = DataLoader(dataset=self.train_dataset, num_workers=4, batch_size=self.batch_size)

# [개선 후] - GPU 활용률극대화를 위한 최적화 설정
from torch.utils.data import DataLoader

train_loader = DataLoader(
    dataset=self.train_dataset,
    batch_size=self.batch_size,
    shuffle=True,
    num_workers=8,               # 권장: GPU당 CPU 코어 4~8개
    pin_memory=True,             # CPU-GPU 데이터 전송 가속 (VRAM 전송 병목 해결)
    prefetch_factor=2,           # 워커당 미리 준비할 배치 수 (비동기 로딩)
    persistent_workers=True,     # 에포크 전환 시 워커 재생성 오버헤드 방지
    collate_fn=collate_fn
)
```

### 💡 [핵심 설명: How it works]

- **Pin Memory**: 데이터를 CPU의 '물리 메모리(Page-locked memory)'에 고정합니다. 이 영역에 있는 데이터는 GPU(VRAM)로 전송될 때 추가 복사 과정 없이 직접 전송(Direct Memory Access)되어 전송 지연 시간을 대폭 단축합니다.
- **Prefetching**: 현재 배치가 모델에서 연산되는 동안, CPU 워커들이 다음 배치를 미리 읽어서 버퍼에 쌓아둡니다. 이를 통해 '연산'과 '로딩' 시간을 겹치게(Overlapping) 만들어 지연을 숨깁니다.
- **Persistent Workers**: 기본적으로 에포크가 끝나면 워커 프로세스가 파괴되고 다시 생성됩니다. 데이터셋이 크고 에포크가 많을 경우 이 오버헤드가 상당한데, `True`로 설정하면 워커를 유지하여 성능을 보존합니다.

### 🚀 [실무 적용 팁: Pro Tip]

- **병목 탐지 실시간 모니터링**: 리눅스 터미널에서 다음 명령어를 실행하십시오.
  ```bash
  nvidia-smi dmon
  ```
  - **결과 해석**: `sm` (연산) 지표는 낮은데 `mem` (메모리 대역폭) 지표가 높다면 데이터 전송/로딩 병목이 확실합니다.
- **num_workers의 골디락스 존**: 워커 수가 많다고 무조건 좋지 않습니다. 프로세스 간 통신(IPC) 오버헤드와 시스템 RAM 점유율이 높아져 오히려 학습이 멈출 수 있습니다. **"GPU 1대당 코어 4개"**를 기본값으로 잡고, 학습 로그의 `step_time`을 보며 조금씩 조절하십시오.
- **PyTorch Profiler 활용**: 더 깊은 분석이 필요하다면 `torch.profiler`를 사용하여 개별 연산 및 데이터 로딩에 소요되는 마이크로초(μs) 단위의 시간을 시각화하여 확인하십시오.
