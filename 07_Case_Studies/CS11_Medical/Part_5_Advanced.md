# CS11 Part 5. Medical AI System: 병원 시스템 속으로

> **"훌륭한 알고리즘이 훌륭한 의료기기가 되는 것은 아닙니다. 의사의 워크플로우를 방해하지 않고 자연스럽게 녹아들 때 AI는 비로소 도구가 됩니다."**

의료 AI 연구의 최종 목적지는 논문이 아니라 실제 진료 현장입니다. 이를 위해 병원 정보 시스템과의 연동(PACS Integration), 의료기기 인허가(Compliance), 그리고 생명 윤리(Ethics)를 고려해야 합니다.

---

## 1. PACS & DICOM 통신 (Worklist Integration)

AI 서버는 병원의 이미지 저장 전송 시스템(PACS)으로부터 영상을 받아 판독 결과를 다시 전송해야 합니다. **DICOM C-STORE, C-FIND** 프로토콜이 활용됩니다.

```python
# [Conceptual Logic]
# 1. 병원 PACS로부터 새로운 영상(DICOM) 수신 대기
# 2. 수신된 영상에 대해 AI 판독 루틴(Part 1~4) 실행
# 3. 판독 결과(Mask, Report)를 다시 DICOM Encapsulated PDF 혹은 
#    DICOM Secondary Capture 이미지로 생성하여 PACS로 Push
```

---

## 2. SaMD (Software as a Medical Device) 인허가

단순 연구용 SW가 아닌 '의료기기'로 인정받기 위해서는 식약처(KFDA), FDA 등의 승인이 필요합니다.

- **임상 시험(Clinical Trial)**: 확증적 임상 시험을 통해 AI의 유효성을 통계적으로 증명해야 합니다.
- **소프트웨어 수명 주기(IEC 62304)**: 개발 과정의 문서화, 위험 관리, 형상 관리가 규격에 맞게 이루어져야 합니다.
- **사후 모니터링(Post-market Surveillance)**: 배포 후 발생하는 오류나 성능 저하를 추적하고 업데이트하는 체계가 필수입니다.

---

## 🛠️ 실무 인사이트: "의료 AI 개발자의 윤리"

- **Interpretability over Black-box**: "AI가 암이라고 하네요"라는 말은 의사에게 충분하지 않습니다. **Grad-CAM** 등을 활용해 "이미지의 이 부위가 암의 전형적인 패턴과 일치합니다"라고 시각적 근거를 제시하여 의사의 최종 결정을 도와야 합니다.
- **Bias & Diversity**: 특정 인종이나 특정 촬영 장비에서만 잘 작동하는 모델은 위험합니다. 데이터셋의 다양성(Diversity)을 확보하여 **'공평한 의료 서비스(Equity)'**를 제공하는지 끊임없이 의심하세요.
- **Liability (책임 소재)**: AI는 의사를 '대체'하는 것이 아니라 '보조'하는 도구입니다. 최종 진단 책임은 항상 면허를 가진 의사에게 있음을 명시하고, AI의 판독 결과가 의사의 판단과 다를 경우 이를 어떻게 인터페이스 상에서 보여줄지(AI vs Human) 설계하는 것이 중요합니다.

---
- **[다음 케이스: CS12. 금융 보안 (Fraud Detection)](../CS12_Finance/README.md)**
- **[이전 단계: Part 4. Clinical Accuracy & Dice Score](./Part_4_Eval.md)**
