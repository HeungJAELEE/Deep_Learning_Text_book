# 🗺️ INTEL_PROJECT 아키텍처 지도 (Project Map)

> **"실무급 프로젝트는 파일 하나에 다 때려 넣지 않습니다."**
> `INTEL_PROJECT`는 기능별로 방을 나누어 관리하는 **모듈형 구조**의 정석을 보여줍니다.

---

## 🏗️ 전체 폴더 구조 (Tree)

우리가 가장 주목해야 할 곳은 실제 코드가 들어있는 `1.AI모델 소스코드/code` 하위 폴더입니다.

```mermaid
graph TD
    Root[INTEL_PROJECT] --> Docs[교과서 문서들 .md]
    Root --> CodeDir[1.AI모델 소스코드/code]
    
    subgraph "실제 인공지능 공장 (Core)"
    CodeDir --> Main[main.py]
    CodeDir --> Src[src /]
    Src --> Datasets[Datasets.py]
    Src --> Models[Models.py]
    Src --> Train[Train.py]
    Src --> Eval[Evaluation.py]
    Src --> Utils[Utils.py]
    end
```

---

## 🏷️ 각 파트별 역할 요약 (Role)

이 프로젝트는 마치 **대형 음식점**처럼 분업화되어 있습니다.

| 파일/폴더 | 비유 (Role) | 담당 업무 |
|:---:|:---:|:---|
| **`main.py`** | **점장 (Manager)** | 손님의 주문을 받고, 데이터팀과 주방팀에 명령을 내림. |
| **`src/Datasets.py`** | **재료팀 (Data)** | 원재료(Raw Data)를 씻고 다듬어서 요리하기 좋게 포장함. |
| **`src/Models.py`** | **레시피 (Blueprint)** | 인공지능의 '뇌 구조'를 어떻게 설계할지 정함. |
| **`src/Train.py`** | **메인 셰프 (Chef)** | 재료와 레시피를 가지고 실제로 음식을 만듦 (학습 실행). |
| **`src/Evaluation.py`** | **감별사 (Critic)** | 완성된 음식이 맛있는지 점수를 매김 (정확도 확인). |
| **`src/Utils.py`** | **주방 도구 (Tools)** | 타이머, 저울, 로그 기록 등 공통적으로 쓰는 비품 관리. |

---

## 💡 이 지도를 보는 법
1. **흐름**: `main.py`가 실행되면 ➜ `Datasets`에서 데이터를 가져오고 ➜ `Models`를 불러와서 ➜ `Train`으로 학습시킵니다.
2. **분리**: 만약 인공지능 모델 구조만 바꾸고 싶다면? ➜ 다른 파일은 건드리지 않고 **`Models.py`**만 열면 됩니다. 기가 막히죠?

---
- **[다음 장으로: 왜 이렇게 복잡하게 나누나요? (관심사 분리)](./02_Why_Modular_Coding.md)**
- **[기술 심화: 파일 연결 원리 및 주의사항](./04_How_to_Connect_and_Precautions.md)**
- **[메인 인덱스로 가기](../../Deep_Learning_Models_Overview.md)**
