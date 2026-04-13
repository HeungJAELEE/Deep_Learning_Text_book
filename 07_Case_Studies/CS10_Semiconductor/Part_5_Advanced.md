# CS10 Part 5. Root Cause Analysis: 불량의 뿌리를 뽑다

> **"결함을 찾는 것은 시작일 뿐입니다. 진짜 실력은 그 결함이 '어떤 공정'의 '어떤 변수' 때문에 발생했는지 역으로 추적해내는 분석력에 있습니다."**

반도체 지능화의 최종 단계는 비전(Vision) 데이터와 설비(Log) 데이터를 결합하여 불량의 원인을 규명하는 **RCA(Root Cause Analysis)**입니다. 이를 통해 단순 검사를 넘어 공정 자체를 최적화(Process Control)합니다.

---

## 1. 이미지-로그 상관관계 분석 (Cross-domain Fusion)

발견된 결함 이미지의 특성(모양, 크기, 위치)과 당시 공정 장비의 센서 데이터(온도, 압력 등)를 머신러닝 모델에 넣어 상관관계를 파악합니다.

```python
def correlate_defect_with_logs(defect_features, sensor_logs):
    """
    결함 특징 벡터와 센서 로그 시계열을 결합하여 원인 분석
    """
    # 1. 특정 공정 기간의 로그 추출
    # 2. 결함 발생 빈도와 센서 변동 사이의 상호 정보량(Mutual Information) 계산
    # 3. 주요 기여 변수(Factor) 도출
    pass
```

---

## 2. 결함 생애 주기 추적 (Defect Tracking)

동일한 웨이퍼가 여러 공정을 거칠 때, 이전 공정의 결함이 다음 공정에서 어떻게 변하는지 추적하여 사고의 전이 과정을 분석합니다.

```python
def track_defect_evolution(wafer_id, process_step_A, process_step_B):
    # 웨이퍼 좌표 보정(Alignment) 후
    # A단계의 Spot이 B단계에서 Short로 발전했는지 패턴 매칭
    pass
```

---

## 🛠️ 실무 인사이트: "수율의 혁신, AI Yield"

- **Criticality Sorting**: 모든 결함이 수율 하락(Yield Loss)으로 이어지지는 않습니다. AI를 이용해 **'이 결함은 성능에 무관함(Good)'**과 **'이 결함은 칩을 죽임(Fatal)'**을 구분해내면, 불필요한 폐기를 줄이고 수율을 즉각적으로 올릴 수 있습니다.
- **Recipe Optimization**: AI가 불량 원인을 파악하면, 역으로 **'공정 레시피(Recipe)'**를 어떻게 수정해야 할지 가이드(Advice)를 제공합니다. 이것이 바로 **지능형 공정 제어(APC: Advanced Process Control)**의 핵심입니다.
- **Knowledge Base (Defect Library)**: 전 세계 공장에 흩어진 결함 사례를 하나의 AI 라이브러리로 구축하세요. 새로운 결함이 나타났을 때 "과거 00공장에서 발생했던 사례와 95% 유사합니다"라고 알려주면 엔지니어의 시행착오를 수개월 단축할 수 있습니다.

---
- **[다음 케이스: CS11. 의료 영상 (Segmentation)](../CS11_Medical/README.md)**
- **[이전 단계: Part 4. Speed & Precision](./Part_4_Eval.md)**
