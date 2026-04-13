# 🚗 J05. 자율주행 인지 및 센서 퓨전 가이드: 3D 공간의 창조

<p align="center">
  <img src="https://img.shields.io/badge/Job-Autonomous_Driving-blue?style=flat-square" />
  <img src="https://img.shields.io/badge/Tech-Sensor_Fusion_/_BEV_Perception-red?style=flat-square" />
  <img src="https://img.shields.io/badge/Standard-AEC_Q100-green?style=flat-square" />
</p>

> **"데이터의 노이즈를 걷어내고, 도로 위의 물리적 진실(Ground Truth)을 실시간으로 추정합니다."**
>
> 자율주행 인지 직무는 단순히 객체를 찾는 것을 넘어, 카메라/라이다/레이더의 물리적 특성을 결합하여 완벽한 '디지털 트윈' 환경을 구축하는 시스템 엔지니어링의 정점입니다.

---

## 1. 산업 배경 및 AI 전환 필요성

자율주행 산업은 현재 'Rule-based' 제어에서 **'End-to-End Foundation Model'** 중심으로 급격히 이동하고 있습니다. 과거에는 차선과 차량을 개별적으로 검출했다면, 이제는 도심 아키텍처 전체를 이해하는 'Occupancy Grid'와 'BeV(Bird's Eye View)' 인지가 필수적입니다. 인간의 눈보다 정확한 거리감과 야간/악천후 시력을 확보하는 것이 AI 도입의 핵심 목적입니다.

---

## 2. 핵심 기술 스택 (Core Tech Stack)

| 구분 | 내용 | 주요 모델/기술 |
|:---:|:---|:---|
| **역할** | Multi-Modal 센서 통합 및 3D 객체 추론 | Perception & Fusion |
| **모델** | PointCloud 기반 3D Detection / Segmentation | YOLOv9, CenterPoint, SegFormer |
| **데이터** | Lidar-Camera Sync 데이터, HD Map | nuScenes, KITTI, Waymo Dataset |
| **출력** | 3D Bounding Box (x, y, z, w, h, l, theta, v) | Vector Space Map |

---

## 3. AI 도입 로드맵: 인지 시스템 아키텍처

```mermaid
graph TD
    A[Sensor Data: Camera/Lidar/Radar] --> B[Extrinsic/Intrinsic Calibration]
    B --> C{Fusion Type}
    C -->|Early Fusion| D[Point-Level Concat]
    C -->|Middle Fusion| E[Feature-Map Alignment]
    E --> F[BEV Transformation]
    F --> G[3D Object Detection & Tracking]
    G --> H[Occupancy Grid Mapping]
    H --> I[Prediction & Planning]
```

---

## 4. 심화 실무 시나리오 (Use Cases)

### CASE 1: 악천후(안개/폭우) 센서 강건성 확보

- **문제**: 안개 시 라이다 노이즈 급증 및 카메라 시계 확보 불가로 인지 거리 70% 감소.
- **해결**: FMCW 레이더의 속도 정보를 카메라 피처와 공간적 정렬(Spatial Alignment).
- **성과**: 가시거리 20m 미만 환경에서 전방 차량 감지 성공률 95% 이상 유지.

### CASE 2: 고속도로 합류부 궤적 예측 (Trajectory Prediction)

- **문제**: 합류 지점에서 타 차량의 무리한 끼어들기로 인한 급제동 발생.
- **해결**: LSTM/Transformer 기반 시계열 예측 모델로 주변 차량의 3초 뒤 경로군(Multimodal Trajectory) 계산.
- **성과**: 급제동 이벤트(Hard Braking) 발생 빈도 40% 감소.

### CASE 3: 도심 이면도로 '비정형 장애물' 세그멘테이션

- **문제**: 배달 박스, 쓰레기 봉투 등 학습 데이터에 없는 물체를 배경으로 오인.
- **해결**: Panoptic Segmentation을 적용하여 모든 픽셀에 대해 '추론'이 아닌 '점유 여부' 판단.
- **성과**: 미등록 이동 장애물 충돌 위험 탐지율 99.8% 달성.

### CASE 4: Edge AI 최적화 및 Latency 단축

- **문제**: 고정밀 모델 사용 시 온보드 컴퓨팅 리소스 부족으로 인지 지연(Latency) 발생.
- **해결**: TensorRT 엔진 최적화 및 모델 경량화(Int8 Quantization) 적용.
- **성과**: End-to-End 지연 시간 120ms에서 35ms로 단축 (시속 100km 주행 시 제동 거리 2.3m 단축 효과).

---

## 5. 성과 검증 지표 (KPI & Metrics)

| KPI | 측정 방식 | 목표 수치 (Industry Std.) |
|:---|:---|:---|
| **mAP (3D)** | 3D 공간상의 평균 정밀도 (IoU 0.7 기준) | > 75% |
| **NDS** | nuScenes 특화 점수 (위치, 속도, 방향성 종합) | > 0.65 |
| **Latency** | 센서 입력 ~ 인지 결과 출력 시간 | < 50ms |
| **NDR** | Non-Detection Rate (미검출율) | < 0.01% (Critical Obj) |

---

## 6. 면접 대비 실전 Q&A

- **Q: Early Fusion과 Late Fusion 중 어떤 방식이 자율주행 인지에 더 유리한가요?**
- **Keywords**: Semantic Loss, Data Synchronization, Feature Alignment
- **A**: Early Fusion은 원시 데이터의 손실을 최소화해 정밀한 인지가 가능하지만 센서 동기화 오차에 취약합니다. 실무에서는 특징 추출 후 BEV 공간에서 결합하는 **Middle Fusion**이 강건성 측면에서 선호되는 추세입니다.

---

## 7. 추천 학습 경로 및 연동 가이드

- **심화 학습**: [C15. Multimodal & CLIP 심화 학습](../02_Deep_Learning_Models/Chapters/C15_Multimodal_CLIP_Deep_Dive.md)
- **평가 기준**: [03. 모델 강건성(Robustness) 평가 표준](../03_Model_Evaluation/00_Deep_Learning_Evaluation_Standard.md)
- **데이터 분석**: [V1. 포인트 클라우드 전처리 기법](../01_Data_Preprocessing/V1_Point_Cloud_Processing.md)

---

### 🌱 [실무자를 위한 30초 요약]
>
> 자율주행 인지는 '얼마나 정확한가'보다 **'어떤 상황에서도 실패하지 않는가(Stability)'**가 더 중요합니다. 특히 `Latency`는 생명과 직결되는 지표이므로, 모델 구축 시 반드시 **[04. 시스템 아키텍처: 실시간 추론 시스템](../04_System_Architecture/01_Realtime_Inference_Strategy.md)**의 양자화 가이드를 병행 숙지하시기 바랍니다.

---

- **[메인 인덱스: Industry Job Map](../Industry_Map.md)**
- **[다음 직무: J06. ADAS 신뢰성 검증 가이드](./J06_ADAS_Reliability.md)**
