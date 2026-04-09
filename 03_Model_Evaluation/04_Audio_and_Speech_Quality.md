# 🎧 음향 및 음성 품질 평가 (Audio & Speech Quality)

> [!CAUTION]
> 오디오 품질은 물리적 손실(L1/L2 loss)만큼이나 인간의 청각적 특성(Psychoacoustics)을 고려한 평가지표 확보가 필수적입니다.

---

## 1. 음성 명료도 및 지각 품질 (Speech Perception)

원본 음성과 비교하여 통신상의 손실이나 왜곡을 측정하는 '전통적' 지표입니다.

- **PESQ (Perceptual Evaluation of Speech Quality)**: 
    - 전화 통화와 같은 협대역 음성 품질 측정의 세계 표준 (MOS 점수 $1 \sim 5$로 매핑).
- **POLQA (Perceptual Objective Listening Quality Analysis)**:
    - PESQ의 후속 지표. 광대역($HD \, Voice$) 및 지연 시간이 불규칙한 $VoIP$망 평가에 적합.
- **STOI (Short-Time Objective Intelligibility)**:
    - 음성 감지나 배경 소음 제거 성능 평가에 주로 사용되는 명료도 지표.

---

## 2. 생성 오디오 품질 지표 (Generative Audio)

데이터 분포를 비교하여 생성된 소리의 자연스러움을 측정합니다.

| 지표 (Metric) | 용도 (Usage) | 관련 표준 |
|:---:|:---|:---|
| **FAD** | 음악 및 환경음 생성 성능 | ISO/IEC 25059 |
| **SDR** | 음원 분리 및 소음 제거 | ISO/IEC 23001-11 |
| **LSD** | 보코더 품질 측정 | ISO/IEC 14496-3 |

---

## 3. 신경망 기반 주관적 점수 예측 (Neural MOS)

정답 데이터 없이 생성된 오디오만으로 인간이 부여할 '주관적 점수(MOS)'를 딥러닝이 예측합니다.

- **DNSMOS**: 배경 소음 제거(Denoising) 성능을 평가하기 위해 모델링된 지표.
- **NISQA**: 통신 환경에서의 실시간 음성 품질을 예측 (Speech Quality, Noisiness, Coloration 등 다면 평가).
- **MOSNet**: 데이터 기반으로 인간의 평균 의견 점수를 따라하도록 훈련된 네트워크.

---

## 🧩 심화 학습: 음성 지능 및 생성 품질의 공학적 판단

### 1. WER (Word Error Rate)의 분석적 분해
음성 인식(STT) 모델의 성능을 단순히 '정확도'로 따지지 않는 이유는 오인식의 형태에 따라 개선 방향이 다르기 때문입니다.

- **수학적 구조 (Levenshtein Distance)**:
  $$WER = \frac{S + D + I}{N}$$
  - **$S$ (Substitution)**: 다른 단어로 대체 (발음 유사성 문제)
  - **$D$ (Deletion)**: 단어 누락 (음량/주변 소음 문제)
  - **$I$ (Insertion)**: 환각 증상으로 단어 추가 (모델 노이즈 문제)

```mermaid
graph TD
    A[정답: I Love AI] --> B{모델 출력}
    B -- "I Like AI" --> C[Substitution: Love -> Like]
    B -- "I AI" --> D[Deletion: Love 누락]
    B -- "I Really Love AI" --> E[Insertion: Really 추가]
```

### 2. LSD (Log-Spectral Distance)의 물리적 의미
생성된 오디오(TTS/보코더)가 원본 신호의 주파수 특성을 얼마나 잘 복원했는지 측정합니다.

- **수식 (Frequency Domain)**:
  $$LSD = \sqrt{\frac{1}{K}\sum_{k=1}^{K} (10 \log_{10} \frac{|P(k)|^2}{|\hat{P}(k)|^2})^2}$$
  - 주파수 $k$에서의 파워 스펙트럼 차이를 로그 스케일로 계산하여 인간의 비선형적 청각 특성을 일부 반영합니다.

### 3. MOS (Mean Opinion Score)와 실무적 한계
- **MOS**: 1~5점 척도의 주관적 평가. 편차가 크고 비용이 높음.
- **MUSHRA**: 기준점(Anchor)을 제공하여 작은 품질 차이를 더 정밀하게 변별하는 방법론. High-end 오디오 모델 검증 시 필수적입니다.

---

## 🛠️ 오디오 평가 시 주의사항
1. **Sample Rate**: 지표 사용 전 비교군과 대조군의 샘플 레이트(e.g., $16kHz$ vs $44.1kHz$)를 일치시켜야 합니다.
2. **Phase Error**: 인간은 위상 차이에 둔감하지만 픽셀/데이터 레벨 지표에는 큰 영향을 주므로, LPIPS나 FAD 같은 특징기반 지표를 권장합니다.

---

## 🏗️ 실전 분석 벤치마크 (Practical Benchmark)

오디오 품질은 $MOS$($1\sim5$) 점수 기반의 직관적인 해석이 주로 사용됩니다.

| 지표 | SOTA | Good | Fail | 대응 가이드 | 관련 표준 |
|:---:|:---:|:---:|:---:|:---|:---|
| **PESQ** | $4.2 \uparrow$ | $3.5 \sim 4.0$ | $3.0 \downarrow$ | 대역폭 및 손실 보전 | ITU-T P.862 |
| **DNSMOS** | $4.0 \uparrow$ | $3.0 \sim 3.8$ | $2.5 \downarrow$ | 노이즈 제거 고도화 | ISO/IEC 25059 |
| **FAD** | $0.5 \downarrow$ | $0.6 \sim 1.5$ | $3.0 \uparrow$ | 오디오 다양성 보강 | ISO/IEC 25059 |
| **SDR** | $15dB \uparrow$ | $8dB \sim 12dB$ | $5dB \downarrow$ | 분리 정확도 확보 | ISO/IEC 23001-11 |

## 🛠️ 품질 저하 시 모델 개선 가이드 (Action Items)

| 문제 현상 | 원인 진단 | 개선 방향 (Solution) |
|:---:|:---|:---|
| **Low PESQ/DNSMOS** | 배경 노이즈 제거 실패 | **Denoising** 전처리 강화, 대역폭 확장 모델($BWE$) 도입 |
| **High FAD** | 합성 음성의 부자연스러움 | 스피커 다양성($Embedding$) 보강, 훈련 데이터 노이즈 세척 |
| **Low SDR** | 소리 분리 품질 저하 | 마스크 기반 분리 알고리즘 고도화, **Attention** 기반 모델 전환 |
| **WER 저하** | 발음 불분명 및 가사 이질성 | 비표준어/사투리 데이터 학습 보강, 하이레벨 언어 모델 병행 |

---
- **[메인 인덱스로 돌아가기](./00_Deep_Learning_Evaluation_Standard.md)**
- **[다음 장: RAG 및 시스템 효율성 평가](./05_RAG_and_System_Efficiency.md)**

---
*Reference: NotebookLM Source [52-71]*
