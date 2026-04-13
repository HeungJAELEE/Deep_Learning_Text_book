# CS02 Part 4. RCA & XAI Analysis: 불량의 목소리를 듣다

> **"불량이 발생한 후 분석하는 것이 아니라, 수율을 떨어뜨린 핵심 원인(Root Cause)을 데이터로 추적합니다."**

이 파트에서는 블랙박스인 AI 모델 내부를 해석하여, 어떤 센서 변수가 수율 하락에 가장 기여했는지 도출하는 **Root Cause Analysis (RCA)** 기법을 SHAP 라이브러리로 구현합니다.

---

## 1. SHAP을 활용한 불량 인자 분석 (RCA)

개별 제품별로 수율 하락의 원인을 핀포인트로 집어내거나, 전체 공정의 트렌드 변화를 분석합니다.

```python
import shap
import matplotlib.pyplot as plt

def perform_rca_analysis(model, X_input):
    """
    model: 학습된 VM/Yield 예측 모델
    X_input: 분석 대상 공정 데이터 [Wafers, Features]
    """
    # 1. Explainer 생성
    explainer = shap.TreeExplainer(model)
    
    # 2. SHAP Value 계산 (각 변수가 예측값에 미친 영향력)
    shap_values = explainer.shap_values(X_input)
    
    # 3. 전체 중요도 요약 (Summary Plot)
    plt.figure(figsize=(10, 6))
    shap.summary_plot(shap_values, X_input, plot_type="bar")
    
    return shap_values

# 분석 실행
# shap_result = perform_rca_analysis(vm_engine, current_process_data)
```

---

## 2. 특정 불량 제품 상세 분석 (Force Plot)

"이 7번 웨이퍼는 왜 불량인가요?"라는 질문에 데이터로 답변하는 로직입니다.

```python
def explain_specific_failure(explainer, shap_values, product_idx, feature_names):
    """
    특정 제품의 예측 결과에 대한 세부 원인 시각화
    """
    # JS 기반 시각화가 아닌 정적 이미지를 위해 waterfall 사용 (최신 SHAP 기준)
    shap.plots.waterfall(shap.Explanation(
        values=shap_values[product_idx],
        base_values=explainer.expected_value,
        data=X_input.iloc[product_idx],
        feature_names=feature_names
    ))

# explain_specific_failure(explainer, shap_values, product_idx=7, feature_names=X.columns)
```

---

## 🛠️ 실무 팁: RCA 결과의 해석

- **Correlation vs Causality**: SHAP은 상관관계를 보여줍니다. 만약 '냉각수 온도'가 주요 원인으로 나왔다면, 이것이 정말 물리적인 원인인지 아니면 다른 설비 결함의 결과인지를 공정 엔지니어와 반드시 교차 검증해야 합니다.
- **Top-N 인자 관리**: SHAP 파레토 차트(Pareto)에서 상위 3~5개 인자만 집중적으로 관리해도 전체 수율 하락분의 80% 이상을 방어할 수 있습니다.

---
- **[다음 단계: Part 5. System Integration](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. APC & Control Logic](./Part_3_Train.md)**
