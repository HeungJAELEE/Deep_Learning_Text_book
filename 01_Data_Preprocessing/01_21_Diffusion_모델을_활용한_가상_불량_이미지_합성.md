# 21. Diffusion 모델을 활용한 가상 불량 이미지 합성 및 학습 최적화

제조 현장에서 가장 큰 문제인 '불량 데이터 부족'을 해결하기 위해, 최신 생성 AI 기술인 **디퓨전 모델(Diffusion Model)**을 활용하여 초고화질 가상 불량 이미지를 생성하고 학습에 투입하는 파이프라인을 다룹니다.

---

## 1. 생성형 데이터 증강(Generative Augmentation)의 필요성
전통적인 증강(회전, 대칭 등)은 데이터의 '수량'은 늘려주지만, 새로운 '불량 패턴'을 만들어내지는 못합니다. Diffusion 모델을 사용하면 정상 샘플 위에 물리적으로 타당한 다양한 결함(스크래치, 오염, 파손)을 자연스럽게 합성할 수 있습니다.

## 2. 실무 구현 전략: ControlNet & In-painting
단순 생성이 아닌, **기존 정상 제품의 형상을 유지하며 특정 부위에만 결함을 추가**하는 In-painting 방식이 실무에서 핵심입니다.

```python
# [개념적 구현] Diffusers 라이브러리 활용 예시
from diffusers import StableDiffusionInpaintPipeline
import torch
from PIL import Image

def generate_defect_sample(normal_img, mask_img, prompt="metallic surface with deep scratch, industrial defect"):
    # 사전 학습된 In-painting 파이프라인 로드
    pipe = StableDiffusionInpaintPipeline.from_pretrained(
        "runwayml/stable-diffusion-inpainting", 
        torch_dtype=torch.float16
    ).to("cuda")

    # 정상 이미지 위에 마커로 표시한 영역(mask)에만 불량 패턴 합성
    # prompt를 통해 결함의 종류 조절 가능
    synthetic_defect = pipe(
        prompt=prompt, 
        image=normal_img, 
        mask_image=mask_img
    ).images[0]
    
    return synthetic_defect
```

## 3. 학습 최적화 루프 (Simulation-to-Real)
생성된 데이터가 실제 모델 성능 향상에 기여하려면 다음 단계가 필요합니다.
1.  **품질 필터링**: 생성된 이미지 중 너무 인위적이거나 비현실적인 이미지는 CLIP Score 등을 활용해 자동 제거합니다.
2.  **데이터 혼합 비율**: 학습 세트 구성 시 `[원본 정상:원본 불량:생성 불량]`의 비율을 실험을 통해 최적화합니다 (일반적으로 생성 데이터 비중이 20~30%일 때 효과적).
3.  **Final Alignment**: [Chapter 20]에서 배포한 데이터 감사 파이프라인을 통해, 생성된 데이터의 통계적 분포가 실제 불량 데이터와 유사한지 검증합니다.

---

## 4. 실무 이점
- **엣지 케이스 정복**: 발생 빈도는 낮지만 치명적인 '특수 불량' 데이터를 미리 확보하여 모델의 강건성(Robustness)을 높입니다.
- **수동 레이블링 비용 절감**: 이미 불량 패턴과 위치 정보(Prompt/Mask)를 알고 생성하므로, 추가적인 레이블링 작업 없이 학습 세트에 즉시 투입 가능합니다.

---
> [!IMPORTANT]
> **전처리 파이프라인의 완성**  
> 모듈 1~3이 이미 존재하는 데이터를 정제하는 과정이었다면, 본 챕터는 **데이터를 능동적으로 창조**하여 파이프라인의 입력을 풍성하게 만드는 'Future-proof' 기술입니다. 
