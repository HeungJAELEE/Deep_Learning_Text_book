# 04_02 MLflow 모델 레지스트리 및 버전 관리

학습된 모델 파일(`.pth`, `.onnx`)이 늘어날수록, 어떤 모델이 최신이며 어떤 검증을 통과했는지 관리하기 어려워집니다. **MLflow Model Registry**를 통해 모델의 생애주기(Lifecycle)를 중앙에서 제어하고 운영 환경으로 안전하게 넘기는 '모델 거버넌스' 구축 방법을 다룹니다.

### 🔴 [문제 상황: Problem]

- **모델 관리 혼선**: 여러 명의 데이터 과학자가 생성한 모델 파일이 공유 폴더나 로컬 디스크에 흩어져 있어, 현재 프로덕션에 배포된 모델의 정확한 버전을 알 수 없음.
- **핸드오프(Handoff) 오류**: 모델 파일만 엔지니어에게 넘겨줄 경우, 학습 당시의 특정 라이브러리 버전이나 전처리 로직이 누락되어 배포 직후 오류가 발생함.
- **배포 이력 부재**: 모델이 어떤 승인 절차를 거쳐 배포되었는지 기록이 남아있지 않아 규제 대응 및 사후 감사가 불가능함.

### 🟢 [해결 코드: Solution Snippet]

`MlflowClient`를 사용하여 모델을 공식 등록하고 배포 단계를 전환하는 파이썬 스크립트입니다.

```python
import mlflow
from mlflow.client import MlflowClient

# 1. 모델 학습 완료 후 레지스트리에 등록
with mlflow.start_run() as run:
    # (학습 및 로깅 생략)
    mlflow.pytorch.log_model(
        pytorch_model=model,
        artifact_path="unet_model",
        registered_model_name="Intel_Unet_Model" # 등록 모델 이름 지정
    )

# 2. 모델 라이프사이클 관리 (Client 활용)
client = MlflowClient()
model_name = "Intel_Unet_Model"
latest_version = client.get_latest_versions(model_name, stages=["None"])[0].version

# 3. 모델 상태를 'Staging'으로 전환 (통합 테스트 준비)
client.transition_model_version_stage(
    name=model_name,
    version=latest_version,
    stage="Staging"
)

# 4. 검증 통과 시 'Production'으로 격상
client.transition_model_version_stage(
    name=model_name,
    version=latest_version,
    stage="Production",
    archive_existing_versions=True # 기존 프로덕션 모델은 자동으로 Archived 처리
)
```

### 💡 [핵심 설명: How it works]

- **Registered Model**: 이름표(예: `Intel_Unet_Model`)를 가진 모델의 논리적 묶음입니다. 이 아래에 버전 1, 2, 3이 차곡차곡 쌓입니다.
- **Self-contained Packaging**: `log_model` 실행 시 모델 가중치뿐만 아니라 `conda.yaml`, `requirements.txt` 등 의존 환경이 함께 저장됩니다. 배포 환경은 이를 읽어 동일한 환경을 재구성합니다.
- **Stage Transition**: 모델의 상태를 `None (신규)` -> `Staging (검증 중)` -> `Production (운영 중)` -> `Archived (보관)`로 전환합니다. 이 기록은 완벽한 감사 추적(Audit Trail)이 됩니다.

### 🚀 [실무 적용 팁: Pro Tip]

- **거버넌스 게이트(Governance Gate)**: 데이터 과학자는 모델을 `Staging`까지만 올리고, 실제 `Production` 전환은 검증 자동화 시스템이나 리드 엔지니어가 승인하는 R&R 분리 체계를 구축하십시오.
- **자동 배포 트리거**: CD(Continuous Deployment) 시스템이 MLflow API를 주기적으로 체크하다가 특정 모델이 `Production` 상태로 변하는 즉시 운영 서버에 모델을 끌어오는(Pull) 방식을 사용하면 배포 속도를 획기적으로 높일 수 있습니다.
- **Roll-back 전략**: 신규 모델에 문제가 생겼을 경우, `Archived` 상태에 있는 직전 버전을 다시 `Production`으로 전환하는 것만으로 신속한 롤백이 가능합니다.
