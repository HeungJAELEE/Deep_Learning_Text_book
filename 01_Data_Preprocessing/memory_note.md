# 📋 Volume 8: Specialized Domains 맥락노트 (Context Note)

## 1. 배경
- 본 프로젝트는 단순한 튜토리얼을 넘어 전 산업군 딥러닝 개발자를 위한 '백과사전'을 지향함.
- Volume 1~7에서 정형, 비전, NLP, 위성, 의료 등을 다루었으며, Volume 8은 기술적으로 가장 난이도가 높은 오디오 및 특수 센서 데이터를 다룸.

## 2. 기술적 의사결정
- **오디오:** Mel-Spectrogram 변환 시 SFX(특수효과)와 음성(Speech)의 특성을 구분하여 Hop length와 N_FFT 값을 제안함.
- **유전체:** 대규모 서열 데이터를 위한 메모리 효율적인 `k-mer` 카운팅 방식 채택.
- **LiDAR:** 정규화(Normalization)와 가설 좌표계(Local vs Global) 정합 이슈를 집중적으로 다룸.

## 3. 계승된 원칙
- `Why-First`: 왜 이 전처리 기법이 필요한지(예: 왜 오디오는 FFT가 아닌 Mel-Spec을 주로 쓰는가?)를 우선 설명.
- `No placeholders`: 모든 코드는 더미 데이터 생성 로직을 포함하여 즉시 실행 가능해야 함.
