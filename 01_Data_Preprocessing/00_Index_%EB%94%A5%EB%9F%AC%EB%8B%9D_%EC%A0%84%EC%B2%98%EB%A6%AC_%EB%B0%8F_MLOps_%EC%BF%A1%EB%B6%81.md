# 📑 딥러닝 데이터 전처리 및 MLOps 실무 쿡북 (Master Index)

> [!TIP]
> **전체 흐름이 궁금하시다면?**  
> [🚀 실무 데이터 분석 유니버설 로드맵 (제조/의료/금융 통합)](00_SCENARIO_%EC%8B%A4%EB%AC%B4_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EB%B6%84%EC%84%9D_%EB%A1%9C%EB%93%9C%EB%A7%B5.md)  
> [💡 실무 베스트 프랙티스 & Pitfalls (75+개 챕터 요약)](00_BEST_PRACTICES_%EB%94%A5%EB%9F%AC%EB%8B%9D_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%8B%A4%EB%AC%B4_%ED%8C%81.md)  
> 를 먼저 읽어보시는 것을 추천합니다.

본 쿡북은 정형/비정형 데이터부터 의료, 금융, 위성, 오디오, 3D까지 딥러닝 프로젝트 전 영역을 아우르는 **75개 이상의 정밀 실무 지침서**로 구성되어 있습니다.

---

## 🏗️ 지식 체계 및 모듈 구성 (Architecture)

```mermaid
graph TD
    V0[Volume 0: 입문 가이드] --> Vol1[Volume 1: 기초 & MLOps]
    Vol1 --> Expert[전문가 도메인 Volumes]
    subgraph Expert
        V2[Vol 2: 의료/바이오]
        V3[Vol 3: 금융/리스크]
        V4[Vol 4: 위성/GIS]
        V5[Vol 5: 3D/비디오]
        V6[Vol 6: 고급 NLP/LLM]
        V7[Vol 7: 고등 정형/시계열]
        V8[Vol 8: 오디오/센서/LiDAR]
    end
```

---

## 📂 쿡북 마스터 목록 (Master Directory)

### [Volume 0] 입문 및 기본 요령 (Foundation)
- [V0_01 왕초보를 위한 모델별 전처리 입문 가이드](V0_01_%EC%99%95%EC%B4%88%EB%B3%B4%EB%A5%BC_%EC%9C%84%ED%95%9C_%EB%AA%A8%EB%8D%B8%EB%B3%84_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%9E%85%EB%AC%B8_%EA%B0%80%EC%9D%B4%EB%93%9C.md)

### [Volume 1] 기초 전처리 및 MLOps (Module 1~4)
기본적인 정형/비정형 데이터 처리 및 파이프라인 가속화, CI/CD 자동화 기술을 다룹니다.
- **주요 챕터**: [결측치/인코딩](01_01_%EA%B3%A0%EA%B8%89_%EA%B2%B0%EC%B8%A1%EC%B9%98_%EC%B2%98%EB%A6%AC_%EC%8B%A4%EB%AC%B4.md), [불균형(SMOTE)](01_05_%EB%B6%88%EA%B2%A0%ED%98%95_%EB%8D%B0%EC%9D%B4%ED%84%B0_%ED%95%B4%EA%B2%B0_SMOTE.md), [GPU 가속](03_01_GPU_%EB%B3%91%EB%AA%A9_%ED%83%90%EC%A7%80_%EB%B0%8F_DataLoader_%EC%B5%9C%EC%A0%81%ED%99%94.md), [CI/CD](04_01_GitLab_CI_CD%EB%A5%BC_%EC%9D%B4%EC%9A%A9%ED%95%9C_%ED%95%99%EC%8A%B5_%EC%9E%90%EB%8F%99%ED%99%94.md), [모니터링](04_03_%EC%A7%80%ED%91%9C_%EB%AA%A8%EB%88%88%ED%84%B0%EB%A7%81_%EB%B0%8F_%EC%9E%84_%EC%9E%AC%ED%95%99%EC%8A%B5_%ED%8A%B8%EB%A6%AC%EA%B1%B0_%EC%84%A4%EA%B3%84.md)
- [00_Index_기초_및_MLOps_모듈_상세](00_Index_%EB%94%A5%EB%9F%AC%EB%8B%9D_%EC%A0%84%EC%B2%98%EB%A6%AC_%EB%B0%8F_MLOps_%EC%BF%A1%EB%B6%81.md) (전체 30개 상세 목록)

### [Volume 2~8] 전문가 도메인 및 심화 기술 (Expert Domains)
- **[Volume 2] 의료 및 헬스케어**: [DICOM/HU 스케일링](V2_01_DICOM_%EC%A0%84%EC%B2%98%EB%A6%AC_%EB%B0%8F_HU_%EC%8A%A4%EC%BC%80%EC%9D%BC%EB%A7%81.md), [레지스트레이션](V2_02_%EC%9D%98%EB%A3%8C_%EC%98%81%EC%83%81_%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EB%B3%B4%EA%B0%84.md) 등
- **[Volume 3] 금융 및 퀀트**: [소수점 차분(FracDiff)](V3_01_%EC%86%8C%EC%88%98%EC%A0%90_%EC%B0%A8%EB%B6%84_FracDiff.md), [비동기 정합](V3_02_%EB%B9%84%EB%8F%99%EA%B8%B0_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%95%ED%95%A9_%EB%B0%8F_%EB%A7%88%EC%9D%B4%ED%81%AC%EB%A1%9C%EC%8A%A4%ED%8A%B8%EB%9F%AD%EC%B2%98.md) 등
- **[Volume 4] 위성 및 GIS**: [대기/복사 보정](V4_01_%EB%8C%80%EA%B8%B0_%EB%B3%B4%EC%A0%95_%EB%B0%8F_%EB%B3%B5%EC%82%AC_%EB%B3%B4%EC%A0%95.md), [정사 보정](V4_02_%EC%A0%95%EC%82%AC_%EB%B3%B4%EC%A0%95_%EB%B0%8F_%EC%A7%80%ED%98%95_%EC%99%9C%EA%B1%B1_%EC%88%98%EC%A0%95.md) 등
- **[Volume 5] 3D 및 비디오**: [Point Cloud](V5_01_%ED%8F%AC%EC%9D%B8%ED%8A%B8_%ED%81%B4%EB%9D%BC%EC%9A%B0%EB%93%9C_%EC%A0%84%EC%B2%98%EB%A6%AC.md), [객체 정규화](V5_03_3D_%EA%B0%9D%EC%B2%B4_%EC%A0%95%EA%B7%9C%ED%99%94_%EB%B0%8F_%EC%A6%9D%EA%B0%95.md) 등
- **[Volume 6] 고급 NLP/LLM**: [비식별화](V6_02_%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4_%EB%B9%84%EC%8B%9D%EB%B3%84%ED%99%94.md), [LLM 세정](V6_05_LLM_%ED%95%99%EC%8A%B5_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%84%B8%EC%A0%95.md) 등
- **[Volume 7] 고등 정형/시계열**: [상호작용 피처](V7_05_%EC%83%81%ED%98%B8%EC%9E%91%EC%9A%A9_%ED%94%BC%EC%B2%98_%EB%B0%8F_%EC%B0%A8%EC%9B%90_%EC%B6%95%EC%86%8C.md), [UMAP](V7_05_%EC%83%81%ED%98%B8%EC%9E%91%EC%9A%A9_%ED%94%BC%EC%B2%98_%EB%B0%8F_%EC%B0%A8%EC%9B%90_%EC%B6%95%EC%86%8C.md) 등
- **[Volume 8] 오디오/센서/LiDAR**: [LiDAR 캘리브레이션](V8_04_%EC%84%BC%EC%84%9C_%EB%B0%8F_LiDAR_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%BA%BC%EB%A6%AC%EB%B8%8C%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EC%A2%8C%ED%91%9C_%EB%B3%80%ED%99%98.md), [백과사전 최종 완결](V8_05_%EB%B0%B1%EA%B3%BC%EC%82%AC%EC%A0%84_%EC%B5%9C%EC%A2%85_%EC%99%84%EA%B2%B0_%EB%B0%8F_%ED%86%B5%ED%95%A9_%EC%9D%B8%EB%8D%B1%EC%8B%B1.md)

---

> [!IMPORTANT]
> **모든 자료의 허브: [📚 딥러닝 전처리 백과사전 (ENCYCLOPEDIA HOME)](00_ENCYCLOPEDIA_HOME.md)**  
> 특정 기술의 깊이 있는 원리와 예제 코드를 찾으신다면 백과사전을 방문해 주세요.

---

> [!NOTE]
> 모든 챕터는 **[Problem - Solution - How it works - Pro Tip]** 구조를 따라 즉시 실무에 적용 가능합니다.
