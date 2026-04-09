# 🏛️ 파이토치 코드 청사진 (PyTorch Blueprint)

> [!IMPORTANT]
> 인공지능 코드는 위에서 아래로 흐르는 단순한 스크립트가 아니라, **'선언부'**와 **'실행부'**가 나뉘어 있습니다. 이 구조만 익숙해지면 다른 사람의 복잡한 코드도 단번에 읽힙니다.

---

## 🏗️ 전체 구조도 (Layout)

보통 하나의 딥러닝 소스 파일(.py)은 아래와 같은 4개의 주요 블록으로 구성됩니다.

### 1. 전역 설정 (Config & Imports)
- **내용**: 라이브러리 임포트, 하이퍼파라미터(Batch Size, Learning Rate) 설정.
- **팁**: 나중에 실험을 여러 번 할 때 이 부분만 바꿔가며 돌립니다.

### 2. 모델 정의부 (Class Definition)
- **내용**: 인공지능의 '뇌 구조'를 설계합니다. (`nn.Module` 상속)
- **핵심 함수**:
    - `__init__`: 쓸 부품(Liner, Conv, ReLU 등)을 바구니에 담아둠.
    - `forward`: 입력 데이터가 부품들을 어떤 순서로 통과할지 결정.

### 3. 데이터 및 기기 설정 (Setup)
- **내용**: CPU/GPU 중 어디를 쓸지 정하고, 데이터를 덩어리(Batch)로 가져올 도구를 만듭니다.
- **도구**: `device`, `Dataset`, `DataLoader`

### 4. 학습 루프 (The Train Loop)
- **내용**: [00번 문서]에서 배운 실전 반복문이 들어가는 곳입니다.
- **핵심**: `loss.backward()` (채점 및 오답노트) -> `optimizer.step()` (공부)

---

## 🗺️ 코드 맵 (Code Mapping)

5단계 파티프라인이 실제 코드에서는 어떻게 배치되는지 대조해 보세요.

| 단계 | 실제 코드 키워드 | 위치 (Block) |
|:---:|:---|:---|
| **1. 데이터** | `DataLoader`, `ToTensor()` | **3. Setup** |
| **2. 모델** | `def forward(self, x):` | **2. Class Definition** |
| **3. 손실/옵티마** | `nn.CrossEntropyLoss()`, `Adam()` | **4. Train Loop** (입구) |
| **4. 학습** | `for batch in dataloader:` | **4. Train Loop** (내부) |
| **5. 평가** | `with torch.no_grad():` | **4. Train Loop** (출구) |

---

## 🎨 시각적 구조 (Mermaid Flow)

```mermaid
graph TD
    subgraph "Class Definition"
    M[Model Class]
    end
    
    subgraph "Main Script"
    A[Data Prep] --> B[Instance Model]
    B --> C[Loop: Start Epoch]
    C --> D[Loop: Start Batch]
    D --> E[Forward / Prediction]
    E --> F[Loss Calculation]
    F --> G[Backprop / Optimize]
    G --> D
    D -- End Batch --> C
    C -- End Epoch --> H[Result / Save Model]
    end
```

> [!TIP]
> **"어디를 고쳐야 하는가?"**
> - 인공지능을 더 똑똑하게 만들고 싶다 ➜ **2. Class Definition** (모델 구조) 변경
> - 학습을 더 안정적으로 하고 싶다 ➜ **1. Config** (Learning Rate 등) 변경
> - 학습 속도를 올리고 싶다 ➜ **1. Config** (Batch Size) 또는 **3. Setup** (GPU 설정) 변경

---
- **[이전 장으로: 에폭과 배치의 개념](./01_Batch_Epoch_Iterator.md)**
- **[다음 장으로: 복붙 가능한 황금 템플릿 코드](./03_Starter_Template.py)**
