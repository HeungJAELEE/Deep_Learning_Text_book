# V8_03. 유전체 데이터 DNA 서열 인코딩 및 k-mer Counting

유전체(Genomics) 데이터는 A, T, C, G로 구성된 매우 긴 문자열 형태입니다. 이를 딥러닝 모델이 소화할 수 있는 수치형 데이터로 변환하는 가장 대표적인 방법인 **One-hot Encoding**과 서열 특징 추출의 핵심인 **k-mer Counting** 기법을 다룹니다.

---

### 🔴 [문제 상황: Problem]

- **문자열 데이터**: DNA 서열은 수천만 개의 염기쌍으로 구성되어 있으며, 단순한 정수 인코딩(A=1, T=2...)은 염기간의 생물학적 거리를 왜곡할 위험이 있습니다.
- **고차원 정보 추출**: 서열 내의 특정 패턴을 포착하기 위해서는 단일 염기가 아닌 짧은 조각(Subsequence) 단위의 통계적 특징이 필요합니다.

---

### 🟢 [해결 코드: Solution Snippet]

- **환경**: Python 3.x / Scikit-learn / NumPy
- **Input**: `ATCG...` (DNA Sequence String)
- **Output**: `(Length, 4)` (One-hot) or `(4^k,)` (k-mer frequencies)

```python
import numpy as np
from sklearn.preprocessing import OneHotEncoder

# 1. One-hot Encoding (CNN/RNN 입력용)
def dna_one_hot_encoding(seq):
    seq_array = np.array(list(seq)).reshape(-1, 1)
    # A, C, G, T 순서로 인코딩 정의
    encoder = OneHotEncoder(categories=[['A', 'C', 'G', 'T']], sparse=False)
    one_hot = encoder.fit_transform(seq_array)
    return one_hot

# 2. k-mer Counting (Tabular/ML 모델 입력용)
def get_kmers(seq, k=3):
    """
    서열을 길이 k의 겹치는 조각으로 분할
    Example: 'ATCG', k=2 -> ['AT', 'TC', 'CG']
    """
    return [seq[x:x+k] for x in range(len(seq) - k + 1)]

def kmer_frequency(seq, k=3):
    from collections import Counter
    kmers = get_kmers(seq, k)
    counts = Counter(kmers)
    # 전체 k-mer 개수로 나누어 정규화
    total = sum(counts.values())
    return {k: v / total for k, v in counts.items()}

# --- 실무 적용 예시 ---
dna_sample = "ATCGATCGGCTA"
# [단계 1] CNN 모델 입력을 위한 One-hot 변환
one_hot_res = dna_one_hot_encoding(dna_sample)

# [단계 2] 전통적인 ML/FC 레이어 입력을 위한 3-mer 특징 추출
k3_freq = kmer_frequency(dna_sample, k=3)

print(f"One-hot Shape: {one_hot_res.shape}") # (12, 4)
print(f"Top 3-mer Freq: {list(k3_freq.items())[:3]}")
```

---

### 💡 [핵심 설명: How it works]

- **One-hot Encoding**: 각 염기(Base)를 4차원 벡터로 변환하여 모델이 특정 염기 간의 순서 우열을 학습하지 않도록 방지합니다. 이미지의 채널(Channel)처럼 활용됩니다.
- **k-mer Counting**: 자연어 처리의 n-gram과 유사한 개념으로, 유전체 정보의 '문맥'을 수치화합니다. `k=3`이면 코돈(Codon) 정보를, 더 큰 `k`는 프로모터나 인핸서 등의 조절 서열 패턴을 추출하는 데 쓰입니다.

---

### 🚀 [실무 적용 팁: Pro Tip]

- **N(미결정 염기) 처리**: 실제 시퀀싱 데이터에는 'N'이 포함될 수 있습니다. 이를 `[0, 0, 0, 0]`으로 처리하거나 평균값으로 보간하는 전략이 필요합니다.
- **상보적 서열(Reverse Complement)**: 유전체는 이중 나선 구조이므로, 데이터 증강 시 원본 서열뿐만 아니라 상보적 서열을 생성하여 학습 데이터에 포함하는 것이 일반적입니다.
- ⭐ **(+보강: NotebookLM)**: 서열이 매우 길 경우(예: 수만 bp), One-hot 대신 **DNA-BERT**나 **DNABERT-2**와 같은 사전학습된 서열 임베딩 모델을 사용하는 것이 긴 문맥(Long-range dependency)을 파악하는 데 훨씬 효과적입니다.
