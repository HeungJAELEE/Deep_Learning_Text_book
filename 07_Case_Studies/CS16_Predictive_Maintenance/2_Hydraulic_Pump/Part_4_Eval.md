# Case 1.2 Part 4. 모델 평가 및 신뢰성: 딥러닝 내부 들여다보기(Grad-CAM)

> **"현장 엔지니어는 '99% 정확도'보다 '왜 이 모델이 이것을 결함으로 보았는가?'를 더 궁금해합니다. AI의 블랙박스를 열어 신뢰를 확보해야 합니다."**

## 1. Grad-CAM (Class Activation Mapping)
CNN 모델이 이미지(스펙트로그램)의 어느 부분을 보고 결함이라고 판단했는지 히트맵(Heatmap) 형태로 시각화합니다.

```python
import numpy as np
import tensorflow as tf

def get_grad_cam(model, img_array, last_conv_layer_name):
    """
    CNN의 마지막 컨볼루션 레이어 활성화 맵 추출
    """
    grad_model = tf.keras.models.Model(
        [model.inputs], [model.get_layer(last_conv_layer_name).output, model.output]
    )
    
    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_array)
        loss = predictions[:, np.argmax(predictions[0])]
        
    grads = tape.gradient(loss, conv_outputs)
    # ... (가중치 평균 처리 루틴)
    return heatmap
```

---

# Case 1.2 Part 5. 고도화: 멀티모달 데이터와 유질(Oil) 분석

압력 파형만으로는 펌프 수명(RUL)을 정밀하게 예측하기 어렵습니다. **오일의 특성**과 **온도** 데이터를 결합하여 완성도 높은 시스템을 구축합니다.

## 1. 다중 센서 데이터 퓨전 (Multi-modal Fusion)
- **압력(Waveform)**: 펌프의 기계적 이상 실시간 감지 (CNN).
- **유온(Temperature)**: 점도 변화 및 과열 상태 모니터링 (RNN).
- **청정도(NAS Class)**: 오일 내 마모 입자 및 오염도 데이터 (TabNet).

## 🛠️ 실무 팁: "융합의 힘"
- **Oil Degradation**: 오일의 산가가 높아지거나 수분이 유입되면 압력 리플(Ripple)이 불규칙해집니다. 이를 고장으로 오판하지 않도록 '오일 품질 지수'를 모델의 입력 피처로 추가하세요.
- **Explainability**: Grad-CAM 결과가 특정 주파수 대역에 집중된다면, 해당 대역이 펌프의 어떤 물리적 소음(예: 베인 펌프의 날개 수 x RPM)과 일치하는지 엔지니어와 검토하여 도메인 지식을 강화하세요.

---
- **[이전 단계: Part 3. 모델 학습 전략](./Part_2_Model.md)**
- **[CS16 메인으로 이동](../README.md)**
