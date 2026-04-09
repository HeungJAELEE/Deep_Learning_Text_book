# 19. Feast 기반 피처 스토어 구축 및 서빙 데이터 관리

학습 시와 추론 시 데이터 전처리 로직이 달라져 발생하는 **'Training-Serving Skew'** 문제를 해결하고, 전사적으로 데이터 피처를 공유/관리하는 **피처 스토어(Feature Store)** 활용법을 다룹니다.

---

## 1. 피처 스토어(Feature Store)란?
데이터 엔지니어링을 통해 만들어진 특징(Feature)들을 중앙 저장소에 보관하고, 학습(Batch) 및 추론(Online) 시점에 동일한 데이터를 제공하는 인프라입니다. 본 챕터에서는 오픈소스인 **Feast**를 기준으로 설명합니다.

## 2. Feast 핵심 워크플로우

### [단계 1] 피처 정의 (Feature Definition)
데이터 소스와 엔티티(Entity), 피처 뷰(Feature View)를 정의합니다.

```python
# feature_definition.py
from datetime import timedelta
from feast import Entity, FeatureView, Field, FileSource
from feast.types import Float32, Int64

# [데이터 소스] DVC로 관리되는 로컬 혹은 원격 파일
sensor_source = FileSource(
    path="data/sensor_stats.parquet",
    event_timestamp_column="event_timestamp",
)

# [엔티티] 식별자 (예: 장비 ID)
machine = Entity(name="machine_id", join_keys=["machine_id"])

# [피처 뷰] 실제 피처들의 모음
sensor_stats_view = FeatureView(
    name="sensor_stats",
    entities=[machine],
    ttl=timedelta(days=1),
    schema=[
        Field(name="avg_temp", dtype=Float32),
        Field(name="max_vibration", dtype=Float32),
    ],
    online=True,
    source=sensor_source,
)
```

### [단계 2] 배포 및 데이터 로드 (Apply & Materialize)
정의된 설정을 저장소에 배포하고, 추론을 위해 온라인 저장소(Redis 등)로 데이터를 적재합니다.

```bash
# Feast 저장소 배포 (설계 정보를 메타데이터 저장소에 반영)
feast apply

# 온라인 저장소로 최신 데이터 로드 (추론 준비)
feast materialize-incremental 2024-01-01T00:00:00
```

### [단계 3] 데이터 조회 (Historical vs Online)

```python
from feast import FeatureStore

store = FeatureStore(repo_path=".")

# 학습용 (Historical Features): 특정 시점의 과거 데이터 정합성 유지
training_df = store.get_historical_features(
    entity_df=entity_df,
    features=["sensor_stats:avg_temp", "sensor_stats:max_vibration"]
).to_df()

# 추론용 (Online Features): 실시간 저지연 조회
online_features = store.get_online_features(
    features=["sensor_stats:avg_temp", "sensor_stats:max_vibration"],
    entity_rows=[{"machine_id": 101}]
).to_dict()
```

## 3. 실무 이점
- **일관성 보장**: 학습 단계에서 썼던 복잡한 집계 로직(Windowing 등)을 추론 단계에서 별도로 코딩할 필요 없이, `get_online_features` 하나로 그대로 가져와 쓸 수 있습니다.
- **피처 재사용**: A 팀이 만든 '진동 피처'를 B 팀이 별도의 가공 없이 바로 자신의 모델에 연결해 쓸 수 있습니다.

---
> [!IMPORTANT]
> **전처리 모듈과의 연결**  
> 모듈 1(01_01 ~ 01_07)에서 수행한 **스케일링, 인코딩 결과**를 피처 스토어에 등록해 두면, 추론 서버에서 `StandardScaler.transform`을 수동으로 호출하는 과정에서 발생하는 실수를 원천 차단할 수 있습니다.
