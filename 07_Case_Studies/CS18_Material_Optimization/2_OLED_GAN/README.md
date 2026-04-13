# Case 1.2: 차세대 고효율 OLED 도판트(Dopant) 탐색 (GANs)
> **"수억 개의 분자 공간을 헤엄치며, 인간의 상상력을 뛰어넘는 새로운 발광 구조를 생성합니다."**

본 사례연구는 OLED 디스플레이의 심장이라 불리는 **발광 도판트(Dopant)** 소재 설계에 생성형 AI(Generative AI)를 도입하여, 고효율·장수명 분자를 설계한 실무 사례를 다룹니다.

## 🎯 Mission
- **목표**: 청색(Blue) OLED의 난제인 저수명 문제를 해결할 수 있는 특정 에너지 레벨(HOMO/LUMO)과 안정성을 가진 새로운 유기 분자 구조 생성.
- **ROI**: 후보 물질 발굴 성공 확률 15배 향상 및 후보 물질 스크리닝 비용 연간 10억 원 절감.
- **기술 스택**: Generative Adversarial Networks (GANs), VAE, MolGAN, SMILES Strings, RDKit.

---

## 📈 학습 로드맵
1. **[Part 1. 데이터(SMILES): 화학 구조의 문자열 표기 및 특징 추출](./Part_1_Data.md)**
2. **[Part 2. 모델(MolGAN): 분자 그래프를 직접 생성하는 GAN 설계](./Part_2_Model.md)**
3. **[Part 3. 학습(Condition): 특정 물성을 조준하는 조건부 생성(Conditional Gen)](./Part_3_Train.md)**
4. **[Part 4. 평가(Novelty): 유효성, 독창성 및 합성 가능성 평가](./Part_4_Eval.md)**
5. **[Part 5. 고도화(Multimodal): 양자역학 시뮬레이션(DFT)과 AI의 결합](./Part_5_Advanced.md)**

---
- **[💼 직무 가이드: 소재 R&D 연구원](../../Job_guide/J01_Research_Development_R&D.md)**
