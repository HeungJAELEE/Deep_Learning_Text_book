# Case 2.3 Part 4. CMP 평가: 검출 지연 방지와 공정 정밀도 평가

CMP에서 '잘 학습된 모델'이란 단순히 손실(Loss)이 낮은 모델이 아니라, 실제 물리적인 박막 두께 변화와 얼마나 일치하게 신호를 포착했는지를 의미합니다. 검출 속도와 정확도 사이의 트레이드오프(Trade-off)를 균형 있게 평가해야 합니다.

## 1. 핵심 지표: EPD 검출 지연 (Detection Latency)
박막의 경계면에 도달한 실제 시간($T_{real}$)과 모델이 정지 신호를 보낸 시간($T_{pred}$) 사이의 차이를 평가합니다.

- **MAE (Seconds)**: 평균적으로 몇 초의 오차가 발생하는가? (0.5초 이내 권장)
- **Over-Polishing Risk**: $T_{pred} > T_{real}$인 비율. 하부 배선(Metal line)까지 깎아낼 위험이 있으므로 가장 엄격하게 관리합니다.
- **Under-Polishing Rate**: $T_{pred} < T_{real}$인 비율. 연마가 덜 된 경우 다시 장비에 넣는 '재작업(Re-work)' 비용이 발생합니다.

## 2. 공정 상관관계 분석 (Sensitivity Analysis)
AI 모델의 예측값이 실제 물리량과 얼마나 동기화되어 있는지 확인하기 위해 **연마율(Removal Rate, RR)**과의 상관관계를 분석합니다.
- **Signal-to-Thickness Correlation**: 모터 전류의 변화폭($\Delta I$)과 실제 연마된 박막 두께($\Delta \text{Thickness}$) 사이의 R-squared 값을 측정합니다.

---

## 🛠️ 실무 팁: "Confusion Matrix의 재정의"
CMP에서는 단순히 '맞다/틀리다'가 아니라, **'연마 창(Polishing Window)'** 내에 들어왔는지를 봅니다.
- **Golden Zone**: 오차 $\pm 0.2$초 이내 (수율 극대화)
- **Warning Zone**: 오차 $\pm 0.5$초 이내 (정기 보수 검토)
- **Failure**: 하부 층 손상 (공정 정지 및 설비 점검)

---
- **[다음 단계: Part 5. 연마 패드 수명 예측 및 설비 고도화](./Part_5_Advanced.md)**
- **[이전 단계: Part 3. 신호 정제 및 강인한 학습 전략](./Part_3_Train.md)**
