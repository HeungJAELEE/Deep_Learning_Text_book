# 04_01 GitLab CI/CD를 이용한 학습 자동화

모델 개발 과정이 안정화되었다면, 이제는 코드가 수정될 때마다 자동으로 학습과 검증이 수행되는 **자동화 파이프라인(Automated Pipeline)**을 구축할 차례입니다. GitLab CI/CD를 활용하여 MLOps Level 0에서 Level 1로 진화하는 핵심 전략을 다룹니다.

### 🔴 [문제 상황: Problem]

- **환경 파편화**: 데이터 과학자의 로컬 환경과 실제 학습 서버의 라이브러리 버전이 달라 "내 컴퓨터에서는 되는데 서버에선 오류가 난다"는 현상이 반복됨.
- **수동 개입의 한계**: 코드 한 줄만 고쳐도 사람이 직접 SSH로 서버에 접속해 스크립트를 재실행해야 하므로 휴먼 에러가 발생하기 쉬움.
- **추적 불가**: 특정 시점의 학습 모델과 해당 모델을 만든 코드가 일치하지 않아 모델의 재현성(Reproducibility)을 잃게 됨.

### 🟢 [해결 코드: Solution Snippet]

프로젝트 루트에 `.gitlab-ci.yml` 파일을 생성하여 전체 파이프라인을 정의합니다.

```yaml
# 1. 공통 환경 설정
image: pytorch/pytorch:2.1.0-cuda12.1-cudnn8-runtime

stages:
  - lint
  - train
  - evaluate

# 2. 코드 품질 검사 (CPU Runner 활용)
flake8_lint:
  stage: lint
  tags: [shared-cpu-runner]
  script:
    - pip install flake8
    - flake8 src/

# 3. 자동 모델 학습 (GPU Runner 활용)
model_training:
  stage: train
  tags: [gpu-runner]
  script:
    - pip install -r requirements.txt
    - python src/Train.py
  artifacts:
    paths:
      - models/best_model.pth  # 학습 결과물을 다음 스테이지로 전달
    expire_in: 1 week

# 4. 성능 기반 배포 결정 (Validation Gate)
performance_gate:
  stage: evaluate
  tags: [shared-cpu-runner]
  script:
    - python src/check_metrics.py --threshold 0.85
  dependencies:
    - model_training
```

### 💡 [핵심 설명: How it works]

- **Stages (단계)**: 작업을 논리적 단위로 분리합니다. `lint` 단계에서 오류가 나면 비싼 GPU 자원을 쓰는 `train` 단계로 진입하지 않도록 차단하여 비용을 절감합니다.
- **Docker-based Runner**: 모든 작업은 격리된 컨테이너 환경에서 실행됩니다. 이를 통해 전 세계 어디서 실행하든 동일한 라이브러리 버전을 보장합니다.
- **Artifacts (아티팩트)**: 컨테이너는 종료 시 모든 데이터가 사라지지만, `artifacts`로 지정한 경로(`best_model.pth`)는 GitLab 서버에 저장되어 다음 단계에서 내려받거나 수동으로 다운로드할 수 있습니다.

### 🚀 [실무 적용 팁: Pro Tip]

- **Validation Gates**: 위 예제의 `performance_gate` 처럼, 새로 학습된 모델의 성능이 기존 모델(Production)보다 낮을 경우 파이프라인을 강제로 실패(Fail)시켜 저품질 모델의 배포를 자동 차단하십시오.
- **Resource Tagging**: 모든 작업을 GPU 서버에서 돌리면 비용 낭비가 심합니다. `tags`를 이용해 가벼운 전처리와 Lint는 CPU 서버에서, 실제 학습만 GPU 서버에서 수행하도록 리소스를 분리(Decoupling)하십시오.
- **GitLab Runner 설치**: 로컬 GPU 서버를 Runner로 등록하려면 `gitlab-runner register` 명령어를 사용하고, `volumes = ["/var/run/docker.sock:/var/run/docker.sock", "/cache"]` 설정을 통해 도커 인 도커(DinD) 환경을 구축해야 합니다.
