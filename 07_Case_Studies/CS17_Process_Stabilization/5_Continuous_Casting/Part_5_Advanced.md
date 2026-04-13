# Case 2.5 Part 5. 연주 고도화: 자율 레벨 제어 및 진동(Oscillation) 최적화

연주 공정의 최종 지향점은 기계가 스스로 최적의 주조 조건을 찾아내고 유지하는 **자율 주조(Autonomous Casting)**입니다. 이는 레벨 제어의 자동화와 몰드 물리 제어의 결합으로 완성됩니다.

## 1. 자율 레벨 제어 (RL-based Level Control)
현재의 PID 제어는 주조 속도가 급변하는 과도 상태에서 한계가 있습니다. 이를 보완하기 위해 **심층 강화학습(Deep Reinforcement Learning)**을 도입합니다.
- **Agent**: 스토퍼(Stopper)의 이동량을 결정.
- **State**: 현재 용강 수위, 주조 속도, 소용돌이 강도, 래들 잔량.
- **Reward**: 수위 편차 최소화 및 스토퍼의 불필요한 움직임(Chattering) 억제.
- **효과**: 노즐 막힘이나 침식 상황에서도 인공지능이 과거의 경험을 바탕으로 유연하게 스토퍼 개도를 조절합니다.

## 2. 스마트 진동 제어 (Mold Oscillation Optimization)
용강이 구리판에 달라붙지 않게 하기 위해 몰드는 상하로 진동합니다.
- **Friction Monitoring**: 몰드 내부의 마찰력을 실시간으로 감지하여, 마찰이 커지면 진동 주파수와 행정(Stroke)을 자동으로 조절하여 '스티킹(Sticking)' 브레이크아웃을 원천 차단합니다.
- **Oil/Powder Control**: 몰드 파우더(윤활제)의 투입 시점과 양을 온도 분포에 따라 동적으로 최적화합니다.

## 3. 엣지 컴퓨팅(Edge Computing) 기술의 결합
연주 속도가 빠를수록 데이터 처리 지연(Latency)은 치명적입니다.
- **Real-time Inference**: 클라우드 서버가 아닌 현장의 엣지 게이트웨이에서 ConvLSTM 모델을 구동하여 1ms 단위의 실시간 제어를 구현합니다. (TensorRT, ONNX 활용)

---

## 🛠️ 실무 팁: "Safe Reinforcement Learning"
- **Stability Guard**: 강화학습 모델이 제어권을 가질 때, 물리적인 안전 한계(Safety Boundary)를 설정하세요. AI의 출력이 한계값을 벗어나면 즉시 기존의 검증된 로직(PID)으로 제어권이 전환되는 하이브리드 안전 체계가 필수입니다.

---
- **[공정 안정화 종합 가이드로 돌아가기](../README.md)**
- **[이전 단계: Part 4. 브레이크아웃 조기 경보 및 지수 평가](./Part_4_Eval.md)**
