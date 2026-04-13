# Case 1.3 Part 1. 음향 데이터: 소음에서 결함을 분리하기

> **"컴프레서가 작동하는 공장은 매우 시끄럽습니다. 단순히 소리가 크다/작다로 판단할 수 없습니다. 핵심은 특정 주파수의 '결(Pattern)'을 시각화하는 것입니다."**

소리 데이터는 보통 WAV 포맷으로 수집되며, 고주파수 누설음을 포착하기 위해 **44.1kHz 이상의 고해상도 샘플링**이 권장됩니다.

---

## 1. 멜-스펙트로그램(Mel-Spectrogram) 변환
사람의 귀가 소리를 인지하는 방식(Mel-scale)을 적용하여, 저주파수는 세밀하게, 고주파수는 뭉뚱그려 특징을 추출합니다.

```python
import librosa
import numpy as np

def extract_mel_spec(file_path):
    """
    오디오 파일을 읽어 멜-스펙트로그램으로 변환
    """
    # y: 오디오 시그널, sr: 샘플링 레이트
    y, sr = librosa.load(file_path, sr=44100) 
    # n_mels: 주파수 대역 개수, fmax: 최대 주파수 (누설음은 고주파에 분포)
    S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128, fmax=16000)
    S_dB = librosa.power_to_db(S, ref=np.max)
    return S_dB
```

## 2. 시간 도메인 타일링 (Audio Chunking)
긴 오디오 파일을 딥러닝 모델에 적합한 1~3초 단위의 클립으로 쪼갭니다. 이때 **Stride**를 두어 중첩 분할하면 이벤트 포착 누락을 방지할 수 있습니다.

---

## 🛠️ 실무 팁: "공장 성분 분해"
- **Heterogeneous Noise**: 지게차 경적, 작업자 목소리 등 결함과 무관한 소리가 학습 데이터에 섞여야 합니다. 이를 위해 정상 작동 중인 공장의 배경음을 수집하여 **Background Noise Overlay** 증강을 수행하세요.
- **Ultrasound Detection**: 미세 누설음은 초음파 대역(20kHz 이상)에 에너지가 집중됩니다. 일반적인 오디오 라이브러리 설정 대신, 하드웨어가 지원하는 최대 샘플링 레이트를 사용해 초음파 정보를 손실 없이 확보해야 합니다.

---
- **[다음 단계: Part 2. CRNN 기반 소리 패턴 학습 모델](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
