# H04. ONNX Interoperability & Deployment Guide

> **관련 전차리 가이드**: [03_03. ONNX/TensorRT 가속화](../../01_Data_Preprocessing/03_03_ONNX_TensorRT%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B0%A8%EB%A1%A0_%EA%B0%80%EC%86%8D%ED%99%94_%EB%B0%8F_%EC%96%91%EC%9E%90%ED%99%94.md)

ONNX(Open Neural Network Exchange)는 서로 다른 딥러닝 프레임워크(PyTorch, TensorFlow 등) 간에 모델을 자유롭게 주고받고, 하드웨어에 최적화된 추론을 수행하기 위한 **공용 표준 포맷**입니다. "학습은 PyTorch에서, 배포는 C++ 엔진에서"와 같은 실무 시나리오의 핵심입니다.

---

## 1. 왜 ONNX인가? (Motivation)

- **상호운용성 (Interoperability)**: 프레임워크에 종속되지 않는 독립적인 모델 파일을 생성합니다.
- **성능 최적화 (Speed)**: 정적 그래프 최적화를 통해 PyTorch 대비 보통 2~5배 이상의 추론 속도 향상을 기대할 수 있습니다.
- **배포 유연성 (Deployment)**: 인공지능 엔지니어가 없는 환경(모바일, 임베디드, 브라우저)에서도 ONNX Runtime만 있으면 실행 가능합니다.

---

## 2. 모델 익스포트 (Exporting Models)

### 💻 PyTorch → ONNX
PyTorch는 모델을 한 번 실행하며 그래프를 기록하는 'Tracing' 방식을 사용합니다.

```python
import torch
import torch.onnx

# 1. 모델 준비 (예: ResNet50)
model = torch.hub.load('pytorch/vision:v0.10.0', 'resnet50', pretrained=True)
model.eval()

# 2. 더미 입력 데이터 생성 (모양 식별용)
dummy_input = torch.randn(1, 3, 224, 224)

# 3. ONNX 익스포트
torch.onnx.export(
    model, 
    dummy_input, 
    "resnet50.onnx",
    export_params=True,        # 파라미터 저장
    opset_version=15,          # 최신 연산 지원 버전
    do_constant_folding=True,  # 상수 폴딩 (미리 계산 가능한 식 제거)
    input_names=['input'], 
    output_names=['output'],
    dynamic_axes={             # 가변 배치 사이즈 대응
        'input': {0: 'batch_size'}, 
        'output': {0: 'batch_size'}
    }
)
```

---

## 3. ONNX 최적화 도구 (Optimization)

익스포트된 모델은 구조가 불필요하게 복잡할 수 있습니다. 이를 정리하는 과정이 필수입니다.

### 🛠️ onnx-simplifier
중복된 레이어를 합치고 정적 노드를 상수로 변환하여 그래프를 단순화합니다.
```bash
# 설치: pip install onnxsim
onnxsim input.onnx output_simplified.onnx
```

### 📉 ONNX Runtime Quantization (양자화)
모델 크기를 줄이고 속도를 높이기 위해 8비트 정수형(INT8)으로 변환합니다.
```python
from onnxruntime.quantization import QuantizationMode, quantize_dynamic

quantize_dynamic(
    "model.onnx", 
    "model_quantized.onnx", 
    weight_type=QuantizationMode.IntegerOps
)
```

---

## 4. 실전 추론 (Inference with ONNX Runtime)

학습기가 없는 배포 환경에서 모델을 실행하는 방법입니다.

```python
import onnxruntime as ort
import numpy as np

# 1. 세션 생성 (GPU 사용 시 CUDAExecutionProvider 추가)
providers = ['CUDAExecutionProvider', 'CPUExecutionProvider']
session = ort.InferenceSession("resnet50.onnx", providers=providers)

# 2. 입력 데이터 준비 (numpy 형식)
input_name = session.get_inputs()[0].name
input_data = np.random.randn(1, 3, 224, 224).astype(np.float32)

# 3. 모델 추론
outputs = session.run(None, {input_name: input_data})
print(f"Output Shape: {outputs[0].shape}")
```

---

## 🚀 실무 체크리스트 (Best Practices)

1. **Opset Version**: 타겟 환경(예: 텐서RT 버전)이 지원하는 Opset 버전을 반드시 확인하세요.
2. **Boolean Logic/If-Else**: 동적 조건문이 많은 모델은 ONNX 변환 시 에러가 발생하기 쉽습니다. 가능한 수식으로 대체하세요.
3. **Shape Inference**: 변환 후 `onnx.checker.check_model(model)`을 통해 모델의 무결성을 검사하세요.
4. **Verification**: 원본 PyTorch 모델의 결과값과 ONNX 모델의 결과값이 소수점 4~5자리까지 일치하는지 반드시 대조(validation)해야 합니다.

---
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
- **[장치별 프레임워크 가이드 (H01)](H01_Framework_Comparison_Guide.md)**
