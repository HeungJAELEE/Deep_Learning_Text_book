# CS12 Part 5. Real-time FDS: 생생한 전장 위의 AI

> **"결제가 완료되기 전 0.1초 안에 답을 내야 합니다. 모델의 정밀함만큼이나, 그 결과를 현장에 배포하고 운영하는 시스템의 견고함이 중요합니다."**

금융 업무의 정점은 실시간 서빙(Serving)과 결과에 대한 책임입니다. 지연 시간(Latency)을 최소화하면서도 왜 그런 결정을 내렸는지 설명할 수 있는 체계를 갖추어야 합니다.

---

## 1. Ultra-low Latency Serving (속도 최적화)

딥러닝 모델의 연산 속도를 높이기 위해 Graph 최적화 및 경량화 기법을 사용합니다.

```python
# [Conceptual Logic]
# 1. 모델 양자화(Quantization): FP32를 INT8로 변환하여 속도 3~4배 향상
# 2. Redis/Aerospike 활용: 최근 결제 이력(Context)을 0.001초 만에 불러오기
# 3. 비동기 추론: 승인 프로세스와 병렬로 AI 검사 수행 (위험도 높을 때만 승인 보류)
```

---

## 2. 규제 대응을 위한 설명 가능한 AI (XAI)

금융 감독 기관은 "AI가 그냥 안 된다고 했어요"라는 답변을 인정하지 않습니다. 정확한 거절 사유를 코드화해야 합니다.

```python
import shap

def get_fraud_reasons(model, input_data):
    explainer = shap.TreeExplainer(model)
    shap_values = explainer.shap_values(input_data)
    
    # 영향력이 가장 컸던 상위 3개 변수 추출
    # 예: [('recent_txn_count', 0.45), ('location_change', 0.3), ('amount_anomaly', 0.15)]
    return sorted_reasons
```

---

## 🛠️ 실무 인사이트: "FDS의 미래"

- **Human-in-the-loop**: AI가 모든 것을 결정하게 하지 마세요. '확신이 낮은 사기'는 숙련된 상담원에게 즉시 토스하여 직접 전화를 걸게 하는 워크플로우를 설계하는 것이 가장 안전합니다.
- **Concept Drift Detector**: 사기 패턴이 변해서 모델 성능이 떨어지는 것을 실시간으로 감지(Monitoring)하세요. 갑자기 정상 결제의 거절률이 높아진다면 즉시 모델을 롤백하거나 긴급 재학습에 들어가야 합니다.
- **Privacy-Preserving AI**: 고객의 개인정보를 직접 다루지 않고도 사기를 잡을 수 있는 **연합 학습(Federated Learning)**이나 **차분 프라이버시(Differential Privacy)**가 금융권에서 점차 필수 기술이 되고 있습니다.

---
- **[다음 케이스: CS13. 미디어 추천 (Personalization)](../CS13_Media/README.md)**
- **[이전 단계: Part 4. Fraud Evaluation](./Part_4_Eval.md)**
