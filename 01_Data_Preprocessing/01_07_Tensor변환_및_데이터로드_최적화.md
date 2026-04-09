# 01_07 Tensor 변환 및 데이터로드 최적화

딥러닝 모델 학습 시 가장 빈번한 병목은 GPU 연산이 아니라, **CPU의 데이터 준비 속도가 GPU를 따라가지 못하는 'Data Starvation'** 현상입니다. 이를 해결하기 위한 최적의 데이터 파이프라인 구성법을 다룹니다.

### 🔴 [문제 상황: Problem]

- **GPU 유휴 상태(Idleness)**: GPU 사용률이 100%에 도달하지 못하고 40~60%에서 머물며 데이터 로딩 대기 시간 발생.
- **메모리 팽창(Memory Bloating)**: `num_workers`를 늘릴 때 각 프로세스가 메모리를 복사하여 OOM(Out of Memory) 발생.
- **HoL(Head-of-Line) Blocking**: 특정 샘플의 전처리가 늦어져 전체 배치의 학습이 중단되는 현상.

### 🟢 [해결 코드: Solution Snippet]

```python
import torch
from torch.utils.data import Dataset, DataLoader
import numpy as np

# [Input Shape: Numpy Array (N, Features)]
# [Output Shape: PyTorch Tensor (N, Features)]

class TimeSeriesDataset(Dataset):
    """시계열 데이터를 메모리 효율적으로 관리하는 Dataset"""
    def __init__(self, data, labels):
        # 복사 대신 참조를 사용하는 torch.from_numpy 활용
        self.data = torch.from_numpy(data).float()
        self.labels = torch.from_numpy(labels).float()

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        return self.data[idx], self.labels[idx]

def get_optimized_loader(dataset, batch_size=64):
    """GPU 병목을 최소화하는 최적화된 DataLoader 생성"""
    return DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=False,      # 시계열은 순서 유지 권장
        num_workers=4,      # 🔴 핵심: CPU 코어 수에 맞춰 튜닝 (보통 GPU당 4~8)
        pin_memory=True,    # 🔴 핵심: CPU -> GPU 전송 속도 가속 (Page-locked memory)
        prefetch_factor=2,  # 🔴 핵심: 현재 배치 학습 중 다음 2개 배치를 비동기 로딩
        persistent_workers=True # 에포크 교체 시 워커 재생성 오버헤드 방지
    )

# 실행 예시
# dummy_data = np.random.randn(1000, 5)
# dummy_labels = np.random.randn(1000, 1)
# dataset = TimeSeriesDataset(dummy_data, dummy_labels)
# loader = get_optimized_loader(dataset)

# [Expected Output In Loop: (Batch, Features) Tensor]
```

### 💡 [핵심 설명: How it works]

- **`pin_memory=True`**: 데이터를 페이지 고정(Pinned/Non-pageable) 메모리에 배치하여, GPU로 전송할 때 CPU의 간섭 없이 직접 메모리 액세스(DMA)를 가능하게 해 전송 대역폭을 극대화합니다.
- **`torch.from_numpy()`**: 데이터를 새로 할당하지 않고 기존 Numpy 배열의 메모리 버퍼를 공유(Zero-copy)하여 메모리 사용량을 절반으로 줄입니다.
- **`prefetch_factor`**: GPU 연산과 CPU 데이터 로딩을 오버랩(Overlap)시켜 I/O 대기 시간을 0에 수렴하게 만듭니다.

### 🚀 [실무 적용 팁: Pro Tip]

- **GPU 유휴 진단**: 터미널에서 `nvidia-smi dmon` 또는 `nvidia-smi -l 1`을 실행하여 `sm` 가동률은 낮고 `mem` 가동률만 높다면 데이터 로딩 병목입니다.
- **`num_workers` 산정**: 무작정 늘리면 프로세스 간 통신(IPC) 오버헤드로 오히려 느려집니다. 물리 코어 수의 절반부터 시작해 가동률을 보며 튜닝하십시오.
- **Graph Break 주의**: 학습 루프 내에서 `.item()`을 호출하거나 `print()`를 자주 수행하면 GPU 연산 그래프가 끊겨 CPU-GPU 간 동기화 지연이 발생합니다.
- **데이터 샤딩**: 데이터셋이 SSD 용량을 초과할 경우 `WebDataset`이나 `TFRecord`처럼 순차 읽기에 최적화된 포맷 사용을 검토하십시오.

> ⭐ (+보강: NotebookLM)
> **HoL Blocking 해결**: 전처리가 유독 느린 특정 샘플이 배치를 막는 경우, `prefetch_factor`를 높이거나 DALI 라이브러리를 통해 전처리 자체를 GPU로 오프로드하는 것이 대안입니다.
