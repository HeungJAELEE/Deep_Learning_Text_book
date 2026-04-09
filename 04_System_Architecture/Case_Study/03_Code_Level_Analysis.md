# 🔍 실전 코드 레벨 분석 (File-Level Analysis)

> **"파일들이 따로 노는 게 아니라, 유기적으로 연결되어 돌아갑니다."**
> `INTEL_PROJECT`의 소스코드(`1.AI모델 소스코드/code`)가 실제로 어떻게 상호작용하는지 뜯어봅시다.

---

## 🚦 전체 실행 흐름도 (Command Center)

모든 명령의 시작은 `main.py`입니다. 이 파일이 나머지 `src` 폴더에 있는 전문가들을 하나씩 호출합니다.

```mermaid
sequenceDiagram
    participant M as main.py (점장)
    participant D as Datasets.py (재료팀)
    participant Md as Models.py (레시피)
    participant T as Train.py (셰프)
    participant E as Evaluation.py (평가팀)

    Note over M: 1. 시스템 설정 (GPU/경로)
    M->>D: 2. 데이터 좀 준비해줘!
    D-->>M: 준비된 데이터 덩어리(DataLoader) 전달
    M->>Md: 3. 어떤 뇌 구조(Model) 쓸까?
    Md-->>M: 설계도(Model Class) 전달
    M->>T: 4. 자, 본격적으로 요리(학습) 시작!
    T->>T: 반복 학습 (Epoch Loop)
    T-->>M: 학습 완료된 모델 전달
    M->>E: 5. 이 모델 맛이 어떤지 점수 매겨줘!
    E-->>M: 최종 정확도(Accuracy) 보고
```

---

## 📂 파일별 "이것만은 꼭!" 핵심 역할

### 1. `main.py` (컨트롤 타워)
- **핵심 코드**: `if __name__ == "__main__":`
- **역할**: 하이퍼파라미터(Batch Size, LR 등)를 정의하고, 파이프라인의 전체 순서를 제어합니다.

### 2. `src/Datasets.py` (데이터 파이이프라인)
- **핵심 코드**: `class CustomDataset(Dataset):`
- **역할**: 이미지 파일을 읽어오고, 사이즈를 조절하고, 인공지능이 이해하기 쉬운 **텐서(Tensor)** 형태로 변형합니다.

### 3. `src/Models.py` (설계도)
- **핵심 코드**: `class MyModel(nn.Module):`
- **역할**: 레이어를 몇 층 쌓을지(Linear, Conv 등), 중간에 어떤 활성화 함수(ReLU 등)를 쓸지 '구조'만 정의합니다.

### 4. `src/Train.py` (학습 엔진)
- **핵심 코드**: `def train_model(...):`
- **역할**: `for loop`를 돌리며 오차를 계산(`Loss`)하고 지식을 업데이트(`Backprop`)하는 가장 땀 흘리는 작업을 수행합니다.

### 5. `src/Evaluation.py` (결과 분석)
- **핵심 코드**: `def evaluate(...):`
- **역할**: 학습되지 않은 새로운 데이터를 주었을 때 모델이 얼마나 정확하게 맞히는지 테스트하고 그래프나 점수로 보여줍니다.

---

## 💡 왕왕초보를 위한 팁
이런 코드를 처음 보신다면, **`main.py`**부터 천천히 읽어내려가는 것이 좋습니다. 거기서 `from src import ...`라고 되어있는 부분을 따라가다 보면 전체 구조가 보물지도처럼 펼쳐질 것입니다.

---
- **[이전 장으로: 왜 이렇게 나누나요?](./02_Why_Modular_Coding.md)**
- **[기술 심화: 파일 연결 원리 및 주의사항](./04_How_to_Connect_and_Precautions.md)**
- **[메인 인덱스로 가기](../../Deep_Learning_Models_Overview.md)**
