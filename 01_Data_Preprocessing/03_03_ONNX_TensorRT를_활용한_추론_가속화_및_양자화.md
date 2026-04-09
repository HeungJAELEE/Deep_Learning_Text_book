# 03_03 ONNX/TensorRT를 활용한 추론 가속화 및 양자화

모델 학습이 완료되었다면, 이제 실제 서비스 환경에서 얼마나 빠르고 가볍게 동작하느냐가 중요합니다. PyTorch의 동적 그래프 한계를 넘어, **ONNX** 표준 포맷 변환과 **NVIDIA TensorRT** 가속, 그리고 **INT8 양자화**를 통해 추론 성능을 극한으로 끌어올리는 방법을 다룹니다.

### 🔴 [문제 상황: Problem]

- **추론 지연(Latency)**: PyTorch의 무거운 엔진을 실서비스 환경에 그대로 올리면 응답 속도가 느려 실시간 서비스(Real-time)가 불가능한 현상.
- **VRAM 점유**: 여러 개의 모델을 서빙해야 할 때, 고정밀도(FP32) 모델들이 VRAM을 과도하게 차지하여 인프라 비용이 급증함.
- **이식성 문제**: 특정 프레임워크와 하드웨어에 종속되어, 모바일이나 클라우드 등 다양한 환경으로 배포가 까다로움.

### 🟢 [해결 코드: Solution Snippet]

현재 프로젝트의 `Unet` 모델을 ONNX로 변환하고 추론 성능을 최적화하는 코드입니다.

```python
# [단계 1] - PyTorch 모델을 ONNX 표준 포맷으로 익스포트
import torch
from src.Models import Unet

# 1. 모델 로드 및 평가 모드 전환
model = Unet(num_classes=6, encoder='efficientnet-b3', pre_weight='imagenet')
model.eval()

# 2. 더미 입력 생성 (이미지 1장, 3채널, 256x256 해상도 예시)
dummy_input = torch.randn(1, 3, 256, 256)

# 3. ONNX 익스포트
torch.onnx.export(
    model, 
    dummy_input, 
    "intel_unet_optimized.onnx",
    export_params=True,        # 모델 파라미터 포함
    opset_version=13,          # 최신 연산 지원을 위한 opset 지정
    do_constant_folding=True,  # 최적화를 위한 상수 폴딩 적용
    input_names=['input'], 
    output_names=['output'],
    dynamic_axes={'input': {0: 'batch_size'}, 'output': {0: 'batch_size'}} # 가변 배치 지원
)

# [단계 2] - TensorRT를 이용한 INT8 양자화 (개념적 예시)
# TensorRT 엔진을 생성할 때 '--int8' 플래그와 함께 보정(Calibration) 데이터를 주입하면
# 모델의 가중치를 8비트로 압축하여 정확도 손실을 최소화하면서 속도를 3~4배 향상시킵니다.
```

### 💡 [핵심 설명: How it works]

- **ONNX (Open Neural Network Exchange)**: 모델의 구조를 프레임워크에 독립적인 '정적 그래프'로 변환합니다. 이 과정을 통해 중복 연산이 제거되고 하드웨어 최적화 준비가 끝납니다.
- **TensorRT**: NVIDIA GPU의 하드웨어 특성을 분석하여 가장 빠른 CUDA 커널을 선택하고, 여러 레이어를 하나로 융합(Kernel Fusion)하여 메모리 액세스 시간을 단축합니다.
- **INT8 Quantization (양자화)**: 32비트 부동소수점을 8비트 정수로 변환합니다. 데이터 크기가 1/4로 줄어들어 메모리 대역폭 병목을 해결하고, 저전력으로도 연산이 가능해집니다.

### 🚀 [실무 적용 팁: Pro Tip]

- **Dynamic Axes 설정의 중요성**: 배포 시 고정된 해상도가 아닌 다양한 크기의 입력을 처리해야 한다면 반드시 `dynamic_axes`를 설정해야 합니다. 단, 너무 많은 축을 동적으로 설정하면 최적화 효율이 떨어질 수 있습니다.
- **성능 vs 정확도**: INT8 양자화 시 정확도가 크게 떨어진다면 **보정 데이터셋(Calibration Dataset)**의 대표성을 확인하십시오. 학습 데이터 중 500~1000장 정도의 이미지를 무작위로 추출하여 사용하면 품질 저하를 1% 미만으로 막을 수 있습니다.
- **NVIDIA Triton Inference Server**: 변환된 ONNX/TensorRT 모델을 배포할 때는 직접 API 서버를 짜는 것보다 Triton 서버를 사용하는 것을 권장합니다. 동적 배치(Dynamic Batching)와 모델 버전 관리를 자동으로 수행합니다.
