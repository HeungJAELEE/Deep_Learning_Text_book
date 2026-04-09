# V6_05. LLM 학습 데이터 세정 및 유니코드 정규화

인터넷에서 수집된 방대하고 지저분한(Dirty) 텍스트 데이터를 LLM이 고품질로 학습할 수 있도록 유니코드(Unicode) 수준에서 정교하게 세정하는 기술을 다룹니다.

---

## 1. 전처리의 필요성
- **데이터 오염**: 웹 크롤링 데이터에는 깨진 글자(Mojibake), 불필요한 HTML 태그, 특수 유니코드 공백 등이 섞여 있습니다.
- **해결책**: 유니코드 정규화(NFC/NFKC)를 통해 같은 글자를 하나로 통합하고, 품질 필터링(Quality Filtering)을 통해 저품질 텍스트(광고성 글, 반복적인 기호 등)를 걸러냅니다.

## 2. 핵심 전처리 기법

### [가] 유니코드 정규화 (NFC vs NFKC)
- **NFKC (Compatibility Composition)**: '①'을 '1'로, '㉑'을 '21'로 변환하는 등 시각적으로는 다르지만 의미가 같은 글자들을 표준 형태로 통합합니다. LLM이 동일한 의미를 다르게 학습하는 것을 방지합니다.

### [나] FTFY (Fixed That For You)
- 'â€'와 같이 인코딩 오류로 깨진 텍스트를 자동으로 감지하여 원문으로 복구합니다.

### [다] 품질 필터링 (Heuristic Filtering)
- **Gopher 필터링 기법**: 단어 수 대비 구두점 비율이 너무 높거나, 중복되는 문장이 반복되는 문서를 제거합니다.

## 3. 실무 구현 (FTFY 및 unicodedata 활용)

```python
import unicodedata
import ftfy

def clean_llm_text(text):
    # [1] 인코딩 오류 복구 (Mojibake 제거)
    text = ftfy.fix_text(text)
    
    # [2] 유니코드 정규화 (NFKC 권장 - 호환성 강조)
    # 한글 자모 분리 현상 등을 해결하고 표준 규격으로 통합
    text = unicodedata.normalize('NFKC', text)
    
    # [3] 불필요한 특수 공백 및 기호 제거
    # 유니코드의 제어 문자(Control characters) 제거
    text = "".join(ch for ch in text if unicodedata.category(ch)[0] != "C")
    
    # [4] 과도한 공백 정규화
    text = " ".join(text.split())
    
    return text

# 실무 예시
# messy_input = "âœ”ï¸  ì•ˆë…•í•˜ì„¸ìš”!! (Gopher filtering) \n\n\n\n"
# clean_output = clean_llm_text(messy_input)
# print(clean_output) # "✔ 안녕하세요!! (Gopher filtering)"
```

## 4. 실무 적용 시나리오
> [!IMPORTANT]
> **고품질 언어 모델(LLM) 데이터셋 구축 (Pre-training)**  
> Gopher나 Chinchilla와 같은 거대 모델들의 성능 비결은 모델 크기뿐만 아니라 '얼마나 깨끗한 데이터를 먹였는가'에 있습니다. **유니코드 정규화**와 **인코딩 복구** 전처리를 거치지 않으면, 모델은 무의미한 깨진 글자를 학습하느라 파라미터를 낭비하게 됩니다. 데이터의 양보다 '순도'를 높이는 것이 현대 LLM 전처리의 핵심 전략입니다.

---
> [!TIP]
> **Perplexity 필터링**  
> 더 정교한 세정이 필요하다면, 소규모 언어 모델을 사용하여 각 문서의 당혹도(Perplexity)를 측정하십시오. 점수가 너무 높은(이상한 문장이 많은) 데이터는 학습에서 과감히 제외하는 것이 좋습니다.
