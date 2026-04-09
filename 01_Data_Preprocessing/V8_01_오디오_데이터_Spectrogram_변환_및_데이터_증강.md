# V8_01. 오디오 데이터 Spectrogram 변환 및 데이터 증강 (Advanced SpecAugment)

오디오 딥러닝에서 원본 파형(Waveform)을 직접 사용하는 대신, 시간-주파수 정보를 시각화한 스펙트로그램(Spectrogram)을 사용하는 것이 일반적입니다. 특히 제조 현장의 장비 소리나 음성 폰트 변환 시, 모델의 일반화 성능을 극대화하기 위한 **SpecAugment** 기법은 필수적인 전처리 공정입니다.

---

### 🔴 [문제 상황: Problem]

- **도메인 복잡성**: 산업용 모터나 회전체 소리는 미세한 주파수 변화에 고장 징후가 포함되어 있으나, 데이터 수집 환경에 따라 특정 대역의 노이즈가 강하게 섞이거나 녹음 길이가 제각각인 경우가 많습니다.
- **과적합(Overfitting)**: 단순한 백색 소음 추가만으로는 오디오 모델이 특정 주파수 대역에 과적합되는 것을 막기 어렵습니다.

---

### 🟢 [해결 코드: Solution Snippet]

- **환경**: PyTorch 2.10.0 / torchaudio 2.1.0
- **Input Shape**: `(Batch, Channels, Time)` (Waveform)
- **Output Shape**: `(Batch, 1, n_mels, Time_frames)` (Augmented Spectrogram)

```python
import torch
import torchaudio
import torchaudio.transforms as T
import matplotlib.pyplot as plt

def get_advanced_audio_pipeline(sample_rate=16000, n_mels=128):
    """
    고해상도 Mel-Spectrogram 변환 및 SpecAugment 파이프라인
    Input: (B, T) -> Output: (B, 1, n_mels, T')
    """
    # 1. Mel-Spectrogram 변환기 설정
    mel_spectrogram = T.MelSpectrogram(
        sample_rate=sample_rate,
        n_fft=1024,
        win_length=None,
        hop_length=512,
        center=True,
        pad_mode="reflect",
        power=2.0,
        norm='slaney',
        onesided=True,
        n_mels=n_mels,
    )

    # 2. SpecAugment (Time & Frequency Masking)
    # 특정 주파수 대역(freq_mask_param)과 시간 구간(time_mask_param)을 가림
    spec_aug = torch.nn.Sequential(
        T.FrequencyMasking(freq_mask_param=30),
        T.TimeMasking(time_mask_param=50)
    )

    return mel_spectrogram, spec_aug

# --- 실무 적용 예시 ---
# waveform: (1, 16000) -> 1초 오디오
waveform, sr = torchaudio.load("industrial_motor_sound.wav") 
mel_trans, aug_trans = get_advanced_audio_pipeline(sr)

# Mel-Spec 변환 및 dB 스케일링
mel_spec = mel_trans(waveform)
mel_spec_db = T.AmplitudeToDB()(mel_spec)

# SpecAugment 적용
augmented_spec = aug_trans(mel_spec_db)

print(f"Original Shape: {waveform.shape}")  # (1, 16000)
print(f"Spectrogram Shape: {augmented_spec.shape}") # (1, 128, 32)
```

---

### 💡 [핵심 설명: How it works]

- **SpecAugment**: 원본 오디오를 변형하는 대신, 이미 생성된 **스펙트로그램 이미지의 일부를 마스킹(0으로 채움)** 처리하여 모델이 특정 시간에 의존하거나 특정 주파수(예: 고정 노이즈)에 고착되지 않도록 학습을 강제합니다.
- **AmplitudeToDB**: 오디오 에너지를 데시벨(dB) 단위로 변환하여 인간의 청각 인지 체계와 유사하게 스케일링하며, 이는 합성곱 신경망(CNN)이 특징을 추출하기에 훨씬 유리한 분포를 만듭니다.

---

### 🚀 [실무 적용 팁: Pro Tip]

- **산업용 초고주파 대응**: 고속 회전체나 초음파 센서 데이터의 경우 `n_fft`를 2048 이상으로 늘려 주파수 분해능을 확보해야 합니다. 반면, 드론 소음처럼 변화가 빠른 신호는 `hop_length`를 줄여 시간 분해능을 높이는 것이 유리합니다.
- **데이터 로더 통합**: `Datasets.py` 수준에서 파이프라인을 통합할 때, `FrequencyMasking`을 훈련(Training) 단계에서만 활성화하고 검증(Validation) 단계에서는 비활성화하도록 `if self.is_train` 분기를 설정하십시오.
- ⭐ **(+보강: NotebookLM)**: Mel-Scale은 음악/음성에는 적합하나, 비선형적인 특징이 중요한 **기계 결함 음향**에서는 일반적인 `Linear Spectrogram`이 더 높은 성능을 보일 수 있으므로 실험적 검증이 필요합니다.
