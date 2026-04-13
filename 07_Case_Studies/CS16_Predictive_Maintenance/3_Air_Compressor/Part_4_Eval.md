# Case 1.3 Part 4. 평가와 정밀 진단: 소리 이벤트 탐지(SED)의 지표

> **"언제, 어떤 소리가 났는지를 정확히 짚어내는 것이 음향 기반 AI의 최종 목표입니다."**

에어 컴프레서의 이상 탐지는 단순히 '이상하다'를 넘어, **구축된 모델이 실제 누설 시점을 얼마나 정확히 짚어내는가**를 평가해야 합니다.

## 1. SED (Sound Event Detection) 지표
- **Error Rate (ER)**: 정답 윈도우와 모델 예측 윈도우 사이의 삽입(Insertion), 삭제(Deletion), 교체(Substitution) 오차를 합산.
- **F1-Score**: 짧은 소리 이벤트(예: 밸브 개폐음)의 탐지 정확도 측정.

```python
# 실무에서는 sed_eval 라이브러리를 주로 사용합니다.
import sed_eval

def evaluate_sed(results, reference):
    """
    고해상도 소리 이벤트 탐지 결과 평가
    """
    event_based_metrics = sed_eval.sound_event.EventBasedMetrics(
        event_label_list=['Leakage', 'Valve_Failure'],
        t_collar=0.2 # 0.2초 이내의 오차는 정답으로 인정
    )
    # ... 결과 누적 및 산출
    return event_based_metrics.results()
```

---

# Case 1.3 Part 5. 고도화: 소리를 시각화하는 초음파 비전(Acoustic Camera)

단일 마이크로 탐지하는 단계를 넘어, 여러 개의 마이크(Microphone Array)를 사용하여 **누설 위치를 화면에 직접 표시**하는 기술로 확장할 수 있습니다.

## 1. 빔포밍(Beamforming) 원리
여러 센서에 소리가 도달하는 시간 차이(TDOA)를 계산하여 소리의 발생원(Source)을 역추적합니다.

## 2. 히트맵 오버레이 (Acoustic Image)
산업용 카메라 영상 위에 계산된 소리의 강도를 색상(Heatmap)으로 입혀서, 작업자가 누설 부위를 눈으로 보고 직접 정비할 수 있게 지원합니다.

---

## 🛠️ 실무 팁: "시각화의 설득력"
- **Leak Grade**: AI가 소리의 강도와 주파수 특성을 통해 누설량(L/min)을 추정하게 하세요. "지금 고장입니다"보다 "분당 5L의 공기가 새어 매달 5만원의 전기가 낭비되고 있습니다"라고 말할 때 현장은 움직입니다.
- **Continuous Learning**: 정비팀이 실제 누설을 확인하고 수리한 결과(Label)를 다시 모델에 피드백하는 **Active Learning** 파이프라인을 구축하여 모델의 정밀도를 지속적으로 높이세요.

---
- **[이전 단계: Part 3. 오디오 증강 전략](./Part_2_Model.md)**
- **[CS16 메인으로 이동](../README.md)**
