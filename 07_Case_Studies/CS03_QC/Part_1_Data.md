# CS03 Part 1. Data Augmentation & Signal Processing: 불량을 만드는 데이터

> **"학습할 불량 데이터가 없다면, 물리학적으로 타당한 방식으로 직접 만들어냅니다."**

품질 관리(QC) 현장은 정상 데이터가 99.9%, 불량 데이터가 0.1% 미만인 '극도로 불균형한 환경'입니다. 이 파트에서는 부족한 불량 데이터를 증강하는 **이미지 증강**과 진동 신호를 이미지로 바꾸는 **스펙트로그램 변환**을 다룹니다.

---

## 1. Albumentations 기반 비전 데이터 증강

품질 검사용 이미지는 일반 이미지와 달리 아주 미세한 변형으로도 불량 여부가 갈릴 수 있으므로 주의 깊은 증강이 필요합니다.

```python
import albumentations as A
import cv2

def get_inspection_transform():
    return A.Compose([
        # 1. 기하학적 변형 (회전, 반사)
        A.HorizontalFlip(p=0.5),
        A.VerticalFlip(p=0.5),
        A.RandomRotate90(p=0.5),
        
        # 2. 광학적 변형 (노이즈, 블러 - 현장의 조명 변화 모사)
        A.GaussNoise(var_limit=(10.0, 50.0), p=0.3),
        A.RandomBrightnessContrast(brightness_limit=0.2, contrast_limit=0.2, p=0.3),
        
        # 3. Cutout (일부 영역을 지워 강건함 확보)
        A.CoarseDropout(max_holes=8, max_height=8, max_width=8, p=0.5),
    ], bbox_params=A.BboxParams(format='yolo'))

# 실행 예시
# transform = get_inspection_transform()
# transformed = transform(image=img, bboxes=boxes)
```

---

## 2. 진동/소리 신호의 이미지화 (STFT)

베어링 결함이나 미세 진동을 분석할 때, 1차원 신호를 2차원 '스펙트로그램'으로 변환하면 일반 Vision 모델(ResNet, EfficientNet)을 그대로 활용할 수 있습니다.

```python
import librosa
import librosa.display
import numpy as np

def signal_to_spectrogram(signal, sr=1000, n_fft=256):
    """
    1차원 진동 신호를 2차원 Mel-Spectrogram으로 변환
    """
    # 1. Short-Time Fourier Transform 수행
    stft = librosa.stft(signal, n_fft=n_fft, hop_length=n_fft//4)
    
    # 2. 진폭을 데시벨(dB) 스케일로 변환
    spectrogram_db = librosa.amplitude_to_db(np.abs(stft), ref=np.max)
    
    return spectrogram_db

# dummy_signal = np.random.randn(1000)
# spec = signal_to_spectrogram(dummy_signal)
# print(f"Spectrogram Shape: {spec.shape}")
```

---

## 🛠️ 실무 팁: 과한 증강(Over-augmentation) 주의

- **Domain Knowledge**: 식품 QC에서 '색상(Color)'이 상한 정도를 판단하는 기준이라면, `ColorJitter` 증강은 독이 됩니다. 도메인에서 '불변량(Invariant)'이 무엇인지 식별하세요.
- **Background Context**: 불량이 발생하는 배경(배경 텍스처)이 일정하다면 가급적 실제 노이즈 데이터를 수집하여 `Mixup` 하는 것이 가짜 노이즈 생성보다 효과적입니다.

---
- **[다음 단계: Part 2. Vision Architecture (YOLO & Unet)](./Part_2_Model.md)**
- **[이전 단계: CS03 Index](./README.md)**
