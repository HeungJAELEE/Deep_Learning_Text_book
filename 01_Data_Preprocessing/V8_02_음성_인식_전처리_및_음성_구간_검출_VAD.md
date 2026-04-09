# V8_02. 음성 인식 전처리 및 음성 구간 검출 (VAD & MFCC)

음성 인식(ASR)이나 화자 인식 모델에서 무음 구간(Silence)은 불필요한 연산량을 늘리고 모델의 주의(Attention)를 분산시켜 성능을 저하시킵니다. 이를 해결하기 위해 실제 음성이 존재하는 구간만 정밀하게 추출하는 **VAD(Voice Activity Detection)** 기술과 음성 특징 추출의 정석인 **MFCC**를 다룹니다.

---

### 🔴 [문제 상황: Problem]

- **연산 낭비**: 녹음 파일 중 앞뒤의 무음 구간이나 말 사이의 긴 공백이 포함된 경우, RNN/Transformer 모델이 이를 모두 처리해야 하므로 추론 속도가 느려집니다.
- **노이즈 취약성**: 배경 소음(Background Noise)이 높은 환경에서는 소음 자체를 음성으로 오인하여 인식 결과에 환각(Hallucination)이 발생할 수 있습니다.

---

### 🟢 [해결 코드: Solution Snippet]

- **환경**: PyTorch 2.10.0 / torchaudio (Neural VAD 지원 버전)
- **Input Shape**: `(Batch, Time)` (Waveform)
- **Output Shape**: `(Batch, n_mfcc, Time_frames)` (VAD-applied MFCC)

```python
import torch
import torchaudio
import torchaudio.transforms as T

# 1. Pre-trained VAD 모델 로드 (Silero-VAD 등 활용 가능)
# 여기서는 실무에서 즉시 활용 가능한 에너기 기반 VAD 함수 예시를 사용합니다.
def get_vad_trimmed_waveform(waveform, sample_rate, top_db=20):
    """
    데시벨 임계값(top_db)을 기준으로 무음 구간을 제거(Trim)
    """
    import librosa
    # waveform: (C, T) -> numpy로 변환하여 처리
    y = waveform.squeeze().numpy()
    yt, index = librosa.effects.trim(y, top_db=top_db)
    
    return torch.from_numpy(yt).unsqueeze(0), index

# 2. MFCC 특징 추출 파이프라인
def extract_mfcc_features(sample_rate=16000, n_mfcc=40):
    mfcc_transform = T.MFCC(
        sample_rate=sample_rate,
        n_mfcc=n_mfcc,
        melkwargs={
            "n_fft": 400,
            "hop_length": 160,
            "n_mels": 64,
            "center": False,
        },
    )
    return mfcc_transform

# --- 실무 적용 예시 ---
waveform, sr = torchaudio.load("raw_speech.wav")

# [단계 1] VAD 적용: 말소리가 없는 구간 제거
trimmed_waveform, (start, end) = get_vad_trimmed_waveform(waveform, sr)

# [단계 2] MFCC 변환: 음성 인식 모델의 표준 입력 특징 생성
mfcc_trans = extract_mfcc_features(sr)
mfcc_features = mfcc_trans(trimmed_waveform)

print(f"Original Length: {waveform.shape[-1]}")
print(f"Trimmed Length: {trimmed_waveform.shape[-1]}")
print(f"MFCC Shape: {mfcc_features.shape}") # (1, 40, T_frames)
```

---

### 💡 [핵심 설명: How it works]

- **VAD (Voice Activity Detection)**: 신호의 에너지가 특정 임계값(dB) 이하로 내려가는 구간을 무음으로 판단하여 잘라냅니다. 실무에서는 `torchaudio.pipelines.VAD`와 같은 신경망 기반 VAD를 사용하여 소음 속에서도 말소리만 더 정밀하게 골라낼 수 있습니다.
- **MFCC (Mel-Frequency Cepstral Coefficients)**: Mel-Spectrogram에 이산 코사인 변환(DCT)을 추가로 적용하여 주파수 대역 간의 상관관계를 제거한 특징량입니다. 음성 데이터의 형태(Formant)를 잘 잡아내어 ASR 모델의 대표적인 입력값으로 쓰입니다.

---

### 🚀 [실무 적용 팁: Pro Tip]

- **VAD 임계값 설정**: `top_db` 값이 너무 높으면 속삭이는 소리나 말 끝이 잘릴 수 있고, 너무 낮으면 노이즈가 제거되지 않습니다. 현장 소음 수준에 따라 dynamic threshold를 적용하는 것이 유리합니다.
- **데이터 증강과의 순서**: 반드시 **VAD를 먼저 수행**한 후, [Chapter V8_01]에서 배운 `SpecAugment`를 적용하십시오. 무음 구간에 마스킹을 하는 것은 증강 효과가 거의 없기 때문입니다.
- ⭐ **(+보강: NotebookLM)**: 최신 모델(Wav2Vec 2.0, Whisper 등)은 원본 Waveform을 직접 받기도 하지만, 여전히 데이터 전처리 단계에서 VAD를 통해 **입력 길이를 정규화**하는 것은 배합(Batch) 학습 효율을 획기적으로 높여줍니다.
