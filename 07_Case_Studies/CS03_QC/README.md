# CS03. 품질 관리(QC): 불량 제로를 향한 비전 & 센서 퓨전

> **"인간 검사원의 눈을 대신하며(Vision), 보이지 않는 미세 균열까지 소리로 찾아냅니다(Vibration)."**

본 패키지는 품질 관리 직무에서 가장 핵심적으로 다루는 세 가지 기술(딥러닝 비전 검사, 신호 기반 품질 판독, 데이터 기반 공정 최적화)에 대한 **실행 가능한 코드 수준**의 딥다이브를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

이미지 및 신호 기반 품질 분석을 위해 다음 라이브러리 설치가 필요합니다.

```bash
# 1. 컴퓨터 비전 (YOLO, OpenCV)
pip install ultralytics opencv-python

# 2. 이미지 증강 및 세그멘테이션
pip install albumentations segmentation-models-pytorch

# 3. 오디오/진동 신호 처리 (Librosa)
pip install librosa scipy

# 4. 고성능 딥러닝 프레임워크
pip install torch torchvision torchaudio

# 5. 시각화 및 지표 산출
pip install matplotlib seaborn scikit-learn
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Data Augmentation & Signal Processing](./Part_1_Data.md)**: 
   - 불량 이미지 증강(Mosaic, Mixup) 및 진동 데이터의 스펙트로그램 변환 로직.
2. **[Part_2. Vision Architecture (YOLO & Unet)](./Part_2_Model.md)**: 
   - 실시간 객체 탐지(YOLO) 및 미세 균열 세그멘테이션(U-Net) 모델 설계.
3. **[Part_3. Balancing & Loss Engineering](./Part_3_Train.md)**: 
   - 극심한 불량 불균형(Imbalance) 해결을 위한 Focal Loss 및 가중치 샘플링.
4. **[Part_4. Inspection Metrics & Post-processing](./Part_4_Eval.md)**: 
   - mAP, IoU 계산 및 Over-kill(오검출) 방지를 위한 판단 임계치 최적화.
5. **[Part_5. Edge Deployment & Active Learning](./Part_5_Advanced.md)**: 
   - 엣지 디바이스 배포를 위한 ONNX 변환 및 지속적 개선을 위한 능동 학습.

---

## 🧪 Quick Test: Dummy Data Generation

모든 예제 코드는 다음 함수를 기반으로 작동합니다.

```python
import torch
import numpy as np

def make_dummy_data(case_type="vision"):
    if case_type == "vision":
        # 224x224 컬러 이미지와 랜덤 박스 (Class, x, y, w, h)
        image = torch.randn(1, 3, 224, 224)
        target = torch.tensor([[0, 0.5, 0.5, 0.2, 0.2]]) # 정중앙 클래스 0
        return image, target
    
    elif case_type == "vibration":
        # 1초 분량의 진동 데이터 (Sampling Rate 1000Hz)
        t = np.linspace(0, 1, 1000)
        signal = np.sin(2 * np.pi * 60 * t) + np.random.normal(0, 0.1, 1000)
        return torch.tensor(signal, dtype=torch.float32)
```

---
- **[이전 단계: 품질 관리 직무 가이드](../../Job_guide/J03_Quality_Control.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**

---

## 📚 References & Resources

- **Anomaly Detection (PatchCore)**: "Towards Total Recall in Industrial Anomaly Detection" (Roth et al., 2022) - [arXiv:2106.08265](https://arxiv.org/abs/2106.08265)
- **Focal Loss for Dense Object Detection**: (Lin et al., 2017) - [arXiv:1708.02002](https://arxiv.org/abs/1708.02002)
- **YOLO (You Only Look Once)**: "You Only Look Once: Unified, Real-Time Object Detection" (Redmon et al., 2016)
- **Active Learning**: "A Survey on Active Learning for Deep Learning" (Ren et al., 2021) - [arXiv:2009.00236](https://arxiv.org/abs/2009.00236)
- **Theory & Architecture**:
  - [C06: YOLO (원 스테이지 객체 탐지)](../../02_Deep_Learning_Models/Chapters/C06_YOLO_Deep_Dive.md)
  - [C07: U-Net (이미지 세그멘테이션)](../../02_Deep_Learning_Models/Chapters/C07_Unet_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)
