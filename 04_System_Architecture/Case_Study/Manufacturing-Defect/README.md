# 🏭 제조 공정 불량 탐지 통합 프로토타입 가이드

이 프로젝트는 16개 쿡북 챕터의 핵심 기법들을 하나의 완성된 파이프라인(`integrated_prototype.py`)으로 통합한 실무 예제입니다.

## 📌 코드 섹션별 챕터 매핑 (Chapter Mapping)

| 파이프라인 단계 | 주요 기능 | 참조 챕터 (Link) |
| :--- | :--- | :--- |
| **Step 1: Data Load** | DVC 기반 데이터 로드 시뮬레이션 | [02_03 DVC 활용](../../01_Data_Preprocessing/02_03_DVC%ED%99%9C%EC%9A%A9.md) |
| **Step 2: Cleaning** | 결측치(Sensor) KNN 보간 | [01_01 고급 결측치 처리](../../01_Data_Preprocessing/01_01_%EA%B3%A0%EA%B8%89_%EA%B2%B0%EC%B8%A1%EC%B9%98_%EC%B2%98%EB%A6%AC_%EC%8B%A4%EB%AC%B4.md) |
| **Step 3: Engineering** | 시계열 특징(Lag) 생성 | [01_06 시계열 피처 생성](../../01_Data_Preprocessing/01_06_%EC%8B%9C%EA%B3%84%EC%97%B4_%ED%94%BC%EC%B2%98_%EC%83%9D%EC%84%B1_%EB%B0%8F_Lag_%EB%8D%B0%EC%9D%B4%ED%84%B0.md) |
| **Step 3: Sampling** | 불균형 데이터 처리(SMOTE) | [01_05 SMOTE 불균형 처리](../../01_Data_Preprocessing/01_05_%EB%B6%88%EA%B2%A0%ED%98%95_%EB%8D%B0%EC%9D%B4%ED%84%B0_%ED%95%B4%EA%B2%B0_SMOTE.md) |
| **Dataset Design** | Multimodal(Img+Sensor) 데이터셋 | [01_07 데이터로드 최적화](../../01_Data_Preprocessing/06_Engineering_MLOps/01_07_Tensor%EB%B3%80%ED%99%98_%EB%B0%8F_%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%A1%9C%EB%93%9C_%EC%B5%9C%EC%A0%81%ED%99%94.md) |
| **Step 4: Training** | Mixed Precision 가속 학습 | [03_02 Mixed Precision 가속](../../01_Data_Preprocessing/06_Engineering_MLOps/03_02_Mixed_Precision_%ED%95%99%EC%8A%B5_%EA%B0%80%EC%86%8D%ED%99%94_%EB%B0%8F_%EB%A9%94%EB%AA%A8%EB%A6%AC_%EC%A0%88%EC%95%BD.md) |
| **Step 5: Logging** | MLflow 실험 추적 및 등록 | [04_02 MLflow 모델 레지스트리](../../01_Data_Preprocessing/06_Engineering_MLOps/04_02_MLflow%EB%A5%BC_%ED%99%9C%EC%9A%A9%ED%95%9C_%EB%AA%A8%EB%8D%B8_%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%EB%A6%AC_%EB%B0%8F_%EB%B2%84%EC%A0%84_%EA%B4%80%EB%A6%AC.md) |
| **Step 7: Monitoring** | 데이터 드리프트 감지 시뮬레이션 | [04_03 지표 모니터링 및 재학습](../../01_Data_Preprocessing/04_03_%EC%A7%80%ED%91%9C_%EB%AA%A8%EB%88%88%ED%84%B0%EB%A7%81_%EB%B0%8F_%EC%9E%90%EB%8F%99_%EC%9E%AC%ED%95%99%EC%8A%B5_%ED%8A%B8%EB%A6%AC%EA%B1%B0_%EC%84%A4%EA%B3%84.md) |

## 🚀 실행 방법 (How to Run)

1.  필요 라이브러리 설치:
    ```bash
    pip install torch pandas scikit-learn imbalanced-learn mlflow evidently
    ```
2.  스크립트 실행:
    ```bash
    python integrated_prototype.py
    ```

## 💡 활용 팁
- 이 코드는 **'뼈대(Skeleton)'**입니다. 실제 프로젝트에 적용할 때는 `load_data()` 부분을 실제 DB나 스토리지 로직으로 바꾸고, 각 전처리 단계의 하이퍼파라미터를 조정하여 사용하십시오.
