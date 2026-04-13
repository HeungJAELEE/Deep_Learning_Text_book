# CS03 Part 5. Edge Deployment & Active Learning: 끊기지 않는 개선

> **"모델은 배포되는 순간 퇴화하기 시작합니다. 현장에서 스스로 학습하며 진화하게 만들어야 합니다."**

이 파트에서는 현장 검사 PC(Edge)에서 모델을 고속으로 돌리기 위한 **ONNX 변환**과, 현장에서 발생하는 애매한 데이터를 골라내 모델을 재학습시키는 **Active Learning** 기법을 다룹니다.

---

## 1. 모델 경량화 및 ONNX 변환 (Edge 배포)

현장의 산업용 PC는 GPU 성능이 낮거나 없을 수 있습니다. TensorRT나 OpenVINO 등 다양한 환경에서 호환되도록 ONNX 포맷으로 변환합니다.

```python
import torch

def export_to_onnx(model, dummy_input, output_path="qc_model.onnx"):
    # 1. 모델을 추론 모드로 변경
    model.eval()
    
    # 2. ONNX Export 실행
    torch.onnx.export(
        model, 
        dummy_input, 
        output_path,
        export_params=True,
        opset_version=12,
        do_constant_folding=True,
        input_names=['input'],
        output_names=['output'],
        dynamic_axes={'input': {0: 'batch_size'}, 'output': {0: 'batch_size'}}
    )
    print(f"Model successfully exported to {output_path}")

# dummy_img = torch.randn(1, 3, 224, 224)
# export_to_onnx(unet_model, dummy_img)
```

---

## 2. 능동 학습 (Active Learning: Uncertainty Sampling)

검사원이 모든 데이터를 라벨링할 수는 없습니다. 모델이 "가장 헷갈리는(Confidence가 중간인)" 데이터만 골라 라벨링을 요청하여 최소 비용으로 최대 성능 향상을 꾀합니다.

```python
import numpy as np

def select_data_to_label(predicted_probs, n_samples=100):
    """
    Entropy 기반 Uncertainty Sampling
    확률이 0.5 근처인 (헷갈리는) 데이터를 우선 추출
    """
    # 1. Entropy 계산
    entropy = -np.sum(predicted_probs * np.log(predicted_probs + 1e-10), axis=1)
    
    # 2. 엔트로피가 가장 높은 상위 데이터 인덱스 추출
    uncertain_indices = np.argsort(entropy)[-n_samples:]
    
    return uncertain_indices

# next_label_idx = select_data_to_label(unlabeled_data_probs)
```

---

## 🛠️ 실무 트러블슈팅 팁: "어제는 잡았는데 오늘은 왜 못 잡지?"

1. **Illumination Noise**: 조명의 밝기나 각도가 1도만 틀어져도 비전 모델은 바보가 됩니다. 하드웨어적으로 '조명 고정(Diffuser 사용)'이 가장 우선이며, 소프트웨어적으로는 `Part 1`의 광학적 증강을 강화하세요.
2. **Class Drift**: 새로운 종류의 불량이 발생하면 모델은 기존 불량으로 오판하거나 정상으로 보냅니다. `Part 5`의 Active Learning으로 새로운 불량을 빠르게 학습 데이터셋에 추가해야 합니다.
3. **Camera Vibration**: 카메라 진동으로 이미지가 떨릴(Blur) 경우 추론 성능이 극감합니다. `Laplacian Variance` 등으로 이미지 선명도를 먼저 체크하는 전처리 단계를 꼭 넣으세요.

---

## 🌟 축하합니다!
비전과 신호를 아우르는 품질 관리 AI 전문가로 거듭나셨습니다. 이제 여러분의 'AI 눈'으로 세상의 모든 불량을 잡아내 보세요.

---
- **[이전 단계: Part 4. Inspection Metrics & Post-processing](./Part_4_Eval.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
