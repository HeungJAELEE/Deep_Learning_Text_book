# Case 2.3 Part 3. CMP 학습: 신호 정제 및 강인한 학습 전략

실제 현장의 CMP 신호는 기계적 진동, 슬러리 공급 불균일, 패드 노후화 등으로 인해 매우 지저분합니다. 이를 정밀하게 학습하기 위해서는 단순한 모델 구조보다 **데이터 정제(Denoising)**와 **적응형 스케일링**이 더 중요합니다.

## 1. Wavelet Transform을 이용한 다해상도 분석 (Denoising)
Moving Average는 신호의 변곡점(Edge)까지 뭉개버려 검출 지연을 유발할 수 있습니다. **웨이블릿 변환(Discrete Wavelet Transform, DWT)**을 사용하면 노이즈 성분만 제거하고 박막의 층이 바뀌는 '날카로운 변화'는 보존할 수 있습니다.

```python
import pywt
import numpy as np

def wavelet_denoising(x, wavelet='db4', level=1):
    """
    임계값 필터링을 통해 고주파 노이즈 제거
    """
    coeff = pywt.wavedec(x, wavelet, mode="per")
    # 고주파 성분(Detail coefficients) 제거
    sigma = np.median(np.abs(coeff[-level])) / 0.6745
    uthresh = sigma * np.sqrt(2 * np.log(len(x)))
    coeff[1:] = [pywt.threshold(i, value=uthresh, mode='hard') for i in coeff[1:]]
    # 신호 복구
    return pywt.waverec(coeff, wavelet, mode='per')
```

## 2. 적응형 정규화: 패드 노후화 보정
연마 패드는 사용할수록 표면이 마모되어 모터 전류의 베이스라인이 천천히 상승합니다.
- **Batch Normalization**: 단순히 전체 평균을 빼는 것이 아니라, 동일 패드 수명(Pad Age) 내의 샘플들을 하나의 배치로 묶어 정규화합니다.
- **Incremental Normalization**: 실시간으로 들어오는 신호의 이전 10초 평균을 기준으로 현재 값을 상대화하여 장기적인 드리프트(Drift)를 상쇄합니다.

---

## 🛠️ 실무 팁: "Label Smoothing과 검출 지연"
- **Weighted Loss**: 연마 중단 지점 직전의 데이터에 높은 가중치를 부여하여, 모델이 '절정(Peak)'의 징후에 더 민감하게 반응하도록 유도하세요.
- **Augmentation**: 시간축 상의 미세한 밀림(Time-shift)이나 진폭의 노이즈 강도를 조절하는 방식으로 데이터를 증강하여 다양한 설비 환경에 대응하게 합니다.

---
- **[다음 단계: Part 4. 검출 정확도 및 공정 감도 평가](./Part_4_Eval.md)**
- **[이전 단계: Part 2. 변화점 탐지(CPD)와 딥러닝 모델링](./Part_2_Model.md)**
