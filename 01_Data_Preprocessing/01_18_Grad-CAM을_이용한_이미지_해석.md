# 18. Grad-CAM을 이용한 이미지 불량 부위 히트맵 분석

비전 AI 모델이 이미지의 어느 부분을 보고 '불량' 혹은 '정상'으로 판정했는지 시각화하는 기술인 **Grad-CAM (Gradient-weighted Class Activation Mapping)**의 실무 적용법을 다룹니다.

---

## 1. Grad-CAM이란?
Grad-CAM은 마지막 컨볼루션 레이어(Convolutional Layer)로 들어오는 경사도(Gradient) 정보를 활용하여, 특정 클래스 판정에 가장 큰 영향을 준 이미지 영역을 히트맵(Heatmap) 형태로 추출합니다.

## 2. 실무 구현 (PyTorch)

```python
import torch
import torch.nn.functional as F
import cv2
import numpy as np

# [단계 1] hook을 통한 특성 맵 및 그래디언트 추출
def get_gradcam(model, input_image, target_layer, target_class):
    # 특성 맵과 그래디언트를 저장할 리스트
    feature_maps = []
    gradients = []

    def save_feature_map(module, input, output):
        feature_maps.append(output)
    def save_gradient(module, grad_input, grad_output):
        gradients.append(grad_output[0])

    # 타겟 레이어에 Hook 등록
    target_layer.register_forward_hook(save_feature_map)
    target_layer.register_full_backward_hook(save_gradient)

    # Forward Pass
    model.zero_grad()
    output = model(input_image)
    
    # Target Class에 대해 Backward Pass
    loss = output[0, target_class]
    loss.backward()

    # [단계 2] 히트맵 계산
    grads = gradients[0].cpu().data.numpy()
    f_maps = feature_maps[0].cpu().data.numpy()
    
    # 채널별 가중치 평균 계산
    weights = np.mean(grads, axis=(2, 3))[0]
    
    # 가중치 합산 특성 맵 생성
    cam = np.zeros(f_maps.shape[2:], dtype=np.float32)
    for i, w in enumerate(weights):
        cam += w * f_maps[0, i, :, :]

    # ReLU 적용 (양의 기여도만 추출) 및 정규화
    cam = np.maximum(cam, 0)
    cam = cv2.resize(cam, (224, 224))
    cam = cam - np.min(cam)
    cam = cam / np.max(cam)
    
    return cam

# [단계 3] 원본 이미지와 합성
def visualize_gradcam(img_path, mask):
    img = cv2.imread(img_path)
    heatmap = cv2.applyColorMap(np.uint8(255 * mask), cv2.COLORMAP_JET)
    result = cv2.addWeighted(img, 0.6, heatmap, 0.4, 0)
    cv2.imwrite('defect_heatmap.jpg', result)
```

## 3. 실무 적용 시나리오
> [!TIP]
> **품질 검사원(QC)의 의사결정 보조**  
> 1. AI가 외관 검사에서 '불량'을 감지합니다.  
> 2. Grad-CAM 히트맵을 생성하여 제품 표면의 어느 지점(스크래치, 오염 등)이 문제인지 강조합니다.  
> 3. 검사원은 화면에 붉게 표시된 지점만 핀포인트로 확인하여 최종 판정을 내립니다. 이는 검사 시간을 비약적으로 단축시킵니다.

## 4. 고급 팁: 레이어 선택
- **어떤 레이어를 선택할 것인가?**: 보통 모델의 **마지막 컨볼루션 레이어**가 가장 추상화된 고차원 시각적 특징을 담고 있어 Grad-CAM 추출에 가장 적합합니다. 
- **ResNet 예시**: `model.layer4[-1]` (마지막 Residual Block의 마지막 Conv 레이어) 사용 권장.

---
> [!CAUTION]
> **XAI의 한계**  
> Grad-CAM은 모델이 '어디'를 봤는지는 알려주지만, 그곳을 보고 '왜' 그렇게 판단했는지는 (예: 색상이 이상해서인지, 모양이 이상해서인지) 완벽히 설명하지 못합니다. 따라서 정량적 수치 해석인 SHAP(Chapter 17)과 병행하여 사용하는 것이 가장 강력합니다.
