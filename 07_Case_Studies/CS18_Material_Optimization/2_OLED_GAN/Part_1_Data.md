# Case 1.2 Part 1. 분자 데이터: SMILES 문자열 및 특징 추출

유기 분자의 구조를 컴퓨터가 이해하기 위해서는 이를 디지털 언어로 번역해야 합니다. OLED 소재 설계에서 가장 널리 쓰이는 **SMILES** 표기법과 데이터 전처리 과정을 다룹니다.

## 1. SMILES (문자열 표기법)의 이해
SMILES는 분자 구조를 한 줄의 텍스트로 표현하는 방식입니다.
- **예시**: 벤젠은 `c1ccccc1`, 톨루엔은 `Cc1ccccc1`로 표기됩니다.
- **장점**: 텍스트 데이터이므로 자연어 처리(NLP) 기법(Transformer, RNN)을 분자 구조 설계에 그대로 적용할 수 있습니다.
- **단점**: 동일한 분자라도 표기 순서에 따라 여러 개의 문자열이 나올 수 있으므로, 'Canonical SMILES'로 불리는 표준화 과정이 필수입니다.

## 2. 분자 지표 (Descriptors) 추출
추천되는 도구인 **RDKit** 라이브러리를 통해 문자열에서 물리/화학적 지표를 추출합니다.
- **HOMO/LUMO**: 분자의 에너지 레벨. OLED의 발광 색상과 효율을 결정하는 핵심 지표입니다.
- **Molecular Weight**: 분자량. 합성이 용이한지 판단하는 기준 중 하나입니다.
- **TPSA**: 분자의 표면적. 열적 안정성과 관련이 있습니다.

```python
# RDKit을 활용한 분자 데이터 처리 예시
from rdkit import Chem
from rdkit.Chem import Descriptors

def smiles_to_features(smiles):
    mol = Chem.MolFromSmiles(smiles)
    if mol:
        # 분자량 및 에너지 레벨과 상관관계가 있는 지표 추출
        mw = Descriptors.MolWt(mol)
        logp = Descriptors.MolLogP(mol)
        return {"MW": mw, "LogP": logp}
    return None
```

## 3. 원-핫 인코딩 및 토큰화
GAN 모델에 입력하기 위해 SMILES 문자열을 숫자 벡터로 바꿉니다.
- `C`, `N`, `O`, `=`, `(`, `)` 등 분자 구조에 사용되는 기호들을 사전에 정의하고, 이를 고정된 길이의 벡터로 인코딩합니다.

---

## 🛠️ 실무 팁: "Data Augmentation for SMILES"
- **SMILES Enumeration**: 한 분자를 여러 가지 유효한 SMILES 문자열로 중복 표현하여 학습 데이터를 늘리는 기술입니다. 데이터가 적은 소재 분야에서 생성 모델의 창의성을 높이는 데 매우 효과적입니다.

---
- **[다음 단계: Part 2. 분자 그래프를 직접 생성하는 MolGAN 아키텍처](./Part_2_Model.md)**
- **[이전 단계: README](./README.md)**
