# 🚀 H04. ONNX Interoperability & Deployment Guide (Master Edition)

<p align="center">
  <img src="https://img.shields.io/badge/Expert-Deployment-blueviolet?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Standard-ONNX_Opset_17-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Optimization-TensorRT_Compatible-green?style=for-the-badge" />
</p>

> **연계 학습**: [03_03. 하드웨어 가속화 및 양자화 전략](../../01_Data_Preprocessing/03_03_ONNX_TensorRT%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EC%B0%A8%EB%A1%A0_%EA%B0%80%EC%86%8D%ED%99%94_%EB%B0%8F_%EC%96%91%EC%9E%90%ED%99%94.md)

ONNX(Open Neural Network Exchange)는 서로 다른 딥러닝 프레임워크(PyTorch, TF) 간의 **공용 화폐**입니다. "학습은 PyTorch에서, 배포는 C++ 엔진이나 웹 브라우저에서"와 같은 실무 시나리오의 핵심입니다.

---

## 🧭 파이프라인 개요

```mermaid
graph LR
    P[PyTorch Model] -- "torch.onnx.export" --> O[Raw ONNX]
    O -- "onnx-simplifier" --> S[Optimized ONNX]
    S -- "Inference" --> R[ONNX Runtime]
    S -- "Convert" --> T[TensorRT / OpenVINO]
    
    style P fill:#EE4C2C,color:#fff
    style S fill:#005A9E,color:#fff
    style T fill:#76B900,color:#fff
```

---

## 1. 모델 익스포트 (The Art of Exporting)

단순한 익스포트가 아닌, **배포 환경을 고려한 설계**가 필요합니다.

### 💻 PyTorch → ONNX (Best Practice)
```python
import torch
import torch.onnx

def export_to_onnx(model, path="model.onnx"):
    model.eval()
    # 1. 고정 입력이 아닌 가변 입력(Dynamic Axes)을 고려한 더미 데이터
    dummy_input = torch.randn(1, 3, 224, 224)
    
    torch.onnx.export(
        model, 
        dummy_input, 
        path,
        export_params=True,        # 파라미터(Weight)를 파일에 포함
        opset_version=17,          # 최신 연산(Transformer 등) 지원
        do_constant_folding=True,  # 컴파일 타임 최적화 수행
        input_names=['input_0'], 
        output_names=['output_0'],
        dynamic_axes={             # 배치 사이즈와 시퀀스 길이를 유동적으로 설정
            'input_0': {0: 'batch_size', 2: 'height', 3: 'width'}, 
            'output_0': {0: 'batch_size'}
        }
    )
    print(f"✅ Model saved to {path}")
```

---

## 2. 그래프 시각화 및 검증 (Visualization)

모델이 의도한 대로 변환되었는지 확인하는 것은 실수를 줄이는 지름길입니다.

- **[Netron](https://netron.app/)**: ONNX 파일을 드래그 앤 드롭하여 레이어 구조, 입력/출력 텐서의 Shape, 속성(Attribute)을 시각적으로 확인하세요.
- **무결성 검사**:
    ```python
    import onnx
    onnx_model = onnx.load("model.onnx")
    onnx.checker.check_model(onnx_model) # 에러가 없어야 정상
    ```

---

## 3. 고급 최적화 전략 (Deep Optimization)

### 🛠️ ONNX Simplifier
PyTorch의 Tracing 과정에서 발생하는 수많은 redundant(불필요한) 연산을 제거하여 속도를 높이고 가독성을 개선합니다.
```bash
pip install onnxsim
onnxsim input.onnx output_sim.onnx
```

### 📉 Quantization (양자화)
`fp32` 모델을 `int8`로 변환하여 메모리 사용량을 1/4로 줄이고 추론 속도를 극대화합니다.
```python
from onnxruntime.quantization import quantize_dynamic, QuantType

quantize_dynamic(
    "model_sim.onnx", 
    "model_int8.onnx", 
    weight_type=QuantType.QUInt8
)
```

---

## ⚡ 실무자의 비밀 (Production Secrets)

1. **Static vs Dynamic**: 텐서RT(TensorRT) 배포가 최종 목적이라면 가능한 **Static Shape**로 익스포트하는 것이 최적화 효율이 가장 좋습니다.
2. **Unsupported Ops**: `GridSample`이나 특수 커스텀 레이어는 ONNX에서 지원하지 않을 수 있습니다. 이 경우 `torch.autograd.Function`에 `symbolic` 메서드를 정의해야 합니다.
3. **Consistency Check**:
   - `pytorch_output = model(input)`
   - `onnx_output = ort_session.run(None, {'input': input_np})`
   - 두 값의 차이가 `1e-4` 이내인지 **반드시** 확인하세요. (`np.allclose`)

---
- **[메인 인덱스로 가기](../Deep_Learning_Models_Overview.md)**
- **[H02. 백본 모델 로딩 가이드](./H02_Backbone_Model_Loading_Guide.md)**
- **[H01. 프레임워크 비교 가이드](./H01_Framework_Comparison_Guide.md)**
