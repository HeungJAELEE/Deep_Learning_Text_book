# 📚 딥러닝 전처리 백과사전 (Preprocessing Encyclopedia)

> 모든 데이터 도메인과 산업계를 아우르는 전처리 기술의 정수.  
> 단순한 기법 나열을 넘어, 실제 동작 원리와 실무 코드가 결합된 거대 지식 저장소입니다.

---

## 🏗️ 전체 정보 아키텍처 (Universal Architecture)

```mermaid
graph TD
    Home[<b>Encyclopedia Home</b>] --> Vol0[Volume 0: 입문 가이드]
    Home --> Vol1[Volume 1: 기초 및 MLOps]
    Home --> Vol2[Volume 2: 의료 및 헬스케어]
    Home --> Vol3[Volume 3: 금융 및 퀀트]
    Home --> Vol4[Volume 4: 위성 및 지리정보]
    Home --> Vol5[Volume 5: 3D 및 비디오]
    Home --> Vol6[Volume 6~8: 심화 및 통합]
```

---

## 📚 볼륨별 상세 구성 (Volume Details)

### [Volume 0] 왕초보 입문 가이드 (Beginner's Guide)
- [V0_01. 왕초보를 위한 모델별 전처리 입문 가이드](V0_01_%EC%99%95%EC%B4%88%EB%B3%B4%EB%A5%BC_%EC%9C%84%ED%95%9C_%EB%AA%A8%EB%8D%B8%EB%B3%84_%EC%A0%84%EC%B2%98%EB%A6%AC_%EC%9E%85%EB%AC%B8_%EA%B0%80%EC%9D%B4%EB%93%9C.md)

### [Volume 1] 기초 전처리 및 MLOps (Basic & MLOps)
- [00_Index_딥러닝_전처리_및_MLOps_쿡북.md](00_Index_%EB%94%A5%EB%9F%AC%EB%8B%9D_%EC%A0%84%EC%B2%98%EB%A6%AC_%EB%B0%8F_MLOps_%EC%BF%A1%EB%B6%81.md)

### [Volume 2] 의료 및 헬스케어 (Medical & Bio)
- [V2_01. DICOM 표준 전처리 및 HU 스케일링](V2_01_DICOM_%EC%A0%84%EC%B2%98%EB%A6%AC_%EB%B0%8F_HU_%EC%8A%A4%EC%BC%80%EC%9D%BC%EB%A7%81.md)
- [V2_02. 의료 영상 레지스트레이션 및 보간](V2_02_%EC%9D%98%EB%A3%8C_%EC%98%81%EC%83%81_%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EB%B3%B4%EA%B0%84.md)
- [V2_03. 유전체 데이터 배치 효과 제거 (ComBat)](V2_03_%EC%9C%A0%EC%A0%84%EC%B2%B4_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EB%B0%B0%EC%B9%98_%ED%9A%A8%EA%B3%BC_%EC%A0%9C%EA%B1%B0.md)
- [V2_04. 생체 신호 필터링 및 아티팩트 제거](V2_04_%EC%83%9D%EC%B2%B4_%EC%8B%A0%ED%98%B8_%ED%95%84%ED%84%B0%EB%A7%81_%EB%B0%8F_%EC%95%84%ED%8B%B0%ED%8C%A9%ED%8A%B8_%EC%A0%9C%EA%B1%B0.md)
- [V2_05. 의료 텍스트 마스킹](V2_05_%EC%9D%98%EB%A3%8C_%ED%85%8D%EC%8A%A4%ED%8A%B8_%EB%A7%88%EC%8A%A4%ED%82%B9.md)

### [Volume 3] 금융 및 퀀트 (Finance & Risk)
- [V3_01. 정상성 확보를 위한 소수점 차분 (FracDiff)](V3_01_%EC%86%8C%EC%88%98%EC%A0%90_%EC%B0%A8%EB%B6%84_FracDiff.md)
- [V3_02. 비동기 데이터 정합 및 마이크로스트럭처](V3_02_%EB%B9%84%EB%8F%99%EA%B8%B0_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%A0%95%ED%95%A9_%EB%B0%8F_%EB%A7%88%EC%9D%B4%ED%81%AC%EB%A1%9C%EC%8A%A4%ED%8A%B8%EB%9F%AD%EC%B2%98.md)
- [V3_03. 팻테일 대응 Quantile 변환](V3_03_%ED%8C%BB%ED%85%8C%EC%9D%BC_%EB%8C%80%EC%9D%91_Quantile_%EB%B3%80%ED%99%98.md)
- [V3_04. 피처 중립화 (Neutralization)](V3_04_%ED%94%BC%EC%B2%98_%EC%A4%91%EB%A6%BD%ED%99%94.md)
- [V3_05. 라벨링 전략 및 중복 방지](V3_05_%EB%9D%BC%EB%B2%A8%EB%A7%81_%EC%10%EC%A0%84%EB%9E%B5_%EB%B0%8F_%EC%A4%91%EB%B3%B5_%EB%B0%A9%EC%A7%80.md)

### [Volume 4] 위성 및 지리정보 (Satellite & GIS)
- [V4_01. 대기 보정 및 복사 보정](V4_01_%EB%8C%80%EA%B8%B0_%EB%B3%B4%EC%A0%95_%EB%B0%8F_%EB%B3%B5%EC%82%AC_%EB%B3%B4%EC%A0%95.md)
- [V4_02. 정사 보정 및 지형 왜곡 수정](V4_02_%EC%A0%95%EC%82%AC_%EB%B3%B4%EC%A0%95_%EB%B0%8F_%EC%A7%80%ED%98%95_%EC%99%9C%EA%B3%A1_%EC%88%98%EC%A0%95.md)
- [V4_03. 분광 지수 산출 (NDVI/NDWI/EVI)](V4_03_%EB%B6%84%EA%B4%91_%EC%A7%80%EC%88%98_%EC%82%B0%EC%B6%9C.md)

### [Volume 5] 3D 및 비디오 (3D/Video)
- [V5_01. 포인트 클라우드 전처리](V5_01_%ED%8F%AC%EC%9D%B8%ED%8A%B8_%ED%81%B4%EB%9D%BC%EC%9A%B0%EB%93%9C_%EC%A0%84%EC%B2%98%EB%A6%AC.md)
- [V5_02. 영상 흔들림 보정 및 광학 흐름 추출](V5_02_%EC%98%81%EC%83%81_%ED%9D%94%EB%93%A4%EB%A6%BC_%EB%B3%B4%EC%A0%95_%EB%B0%8F_%EA%B4%91%ED%95%99_%ED%9D%90%EB%A6%84_%EC%B6%94%EC%B6%9C.md)

### [Volume 6~8] 심화 도메인 (Special Domains)
- [V6_05. LLM 학습 데이터 세정](V6_05_LLM_%ED%95%99%EC%8A%B5_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%84%B8%EC%A0%95.md)
- [V7_05. 상호작용 피처 및 UMAP 차원축소](V7_05_%EC%83%81%ED%98%B8%EC%9E%91%EC%9A%A9_%ED%94%BC%EC%B2%98_%EB%B0%8F_%EC%B0%A8%EC%9B%90_%EC%B6%95%EC%86%8C.md)
- [V8_04. 센서 및 LiDAR 데이터 캘리브레이션](V8_04_%EC%84%BC%EC%84%9C_%EB%B0%8F_LiDAR_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%BA%BC%EB%A6%AC%EB%B8%8C%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EC%A2%8F%ED%91%9C_%EB%B3%80%ED%99%98.md)
- [V8_05. 백과사전 최종 완결 및 통합 인덱싱](V8_05_%EB%B0%B1%EA%B3%BC%EC%82%AC%EC%A0%84_%EC%B5%9C%EC%A2%85_%EC%99%84%EA%B2%B0_%EB%B0%8F_%ED%86%B5%ED%95%A9_%EC%9D%B8%EB%8D%B1%EC%8B%B1.md)

---
> [!NOTE]
> 본 백과사전은 사용자와 함께 지속적으로 연구하며 업데이트됩니다.
��는지 지수로 계산

### [Volume 5] 3D 및 비디오 (3D/Video) - **[완료 ✅]**
> **[입체와 움직임]** 자율주행용 레이더(LiDAR) 데이터와 흔들리는 영상을 다듬는 법
- [V5_01. 포인트 클라우드 전처리](V5_01_%ED%8F%AC%EC%9D%B8%ED%8A%B8_%ED%81%B4%EB%9D%BC%EC%9A%B0%EB%93%9C_%EC%A0%84%EC%B2%98%EB%A6%AC.md): **[3D 점 구름]** 무수히 많은 입체 점 데이터를 AI가 읽기 좋게 정리
- [V5_02. 영상 흔들림 보정 및 광학 흐름 추출](V5_02_%EC%98%81%EC%83%81_%ED%9D%94%EB%93%A4%EB%A6%BC_%EB%B3%B4%EC%A0%95_%EB%B0%8F_%EA%B4%91%ED%95%99_%ED%9D%90%EB%A6%84_%EC%B6%94%EC%B6%9C.md): **[화면 떨림 방지]** 흔들리는 동영상을 안정시키고 물체의 움직임을 추적

### [Volume 6~8] 심화 도메인 (Special Domains) - **[완료 ✅]**
> **[최첨단 전처리]** LLM 학습 데이터 세척부터 센서 정밀 조정까지
- [V6_05. LLM 학습 데이터 세정](V6_05_LLM_%ED%95%99%EC%8A%B5_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%84%B8%EC%A0%95.md): **[챗봇 공부자료]** AI가 이상한 말을 배우지 않도록 나쁜 글자들을 걸러내기
- [V7_05. 상호작용 피처 및 UMAP 차원축소](V7_05_%EC%83%81%ED%98%B8%EC%9E%91%EC%9A%A9_%ED%94%BC%EC%B2%98_%EB%B0%8F_%EC%B0%A8%EC%9B%90_%EC%B6%95%EC%86%8C.md): **[데이터 압축]** 복잡한 성질의 데이터를 핵심만 추려 평면에 펼치기
- [V8_04. 센서 및 LiDAR 데이터 캘리브레이션](V8_04_%EC%84%BC%EC%84%9C_%EB%B0%8F_LiDAR_%EB%8D%B0%EC%9D%B4%ED%84%B0_%EC%BA%BC%EB%A6%AC%EB%B8%8C%EB%A0%88%EC%9D%B4%EC%85%98_%EB%B0%8F_%EC%A2%8C%ED%91%9C_%EB%B3%80%ED%99%98.md): **[영점 조절]** 감지 장비(센서)의 오차를 딱 맞게 교정하기
- [V8_05. 백과사전 최종 완결 및 통합 인덱싱](V8_05_%EB%B0%B1%EA%B3%BC%EC%82%AC%EC%A0%84_%EC%B5%9C%EC%A2%85_%EC%99%84%EA%B2%B0_%EB%B0%8F_%ED%86%B5%ED%95%A9_%EC%9D%B8%EB%8D%B1%EC%8B%B1.md): **[마지막 페이지]** 모든 지식을 하나로 묶는 최종 지도

---
> [!NOTE]
> 본 백과사전은 사용자와 함께 지속적으로 연구하며 업데이트됩니다.
