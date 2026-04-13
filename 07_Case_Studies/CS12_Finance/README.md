# CS12. 금융 보안(Finance): 보이지 않는 도둑을 잡다

> **"수백만 건의 결제 데이터 속에서 AI는 단 1초 만에 이상 징후를 발견합니다. 창과 방패의 대결인 금융 보안에서 AI는 가장 강력한 방패입니다."**

본 패키지는 신용카드 부정 결제(Fraud Detection), 비정상 거래(Anomaly Detection), 그리고 자금 세탁 방지(AML)를 위한 **그래프 및 시계열 딥러닝** 기술을 다룹니다. 초단위로 발생하는 방대한 로그 속에서 범죄를 예방하는 실무 가이드를 제공합니다.

---

## 🛠️ Technical Stack & Library Setup

고속 데이터 처리 및 정형/그래프 데이터 분석을 위해 다음 라이브러리가 필요합니다.

```bash
# 1. 고속 데이터 분석 및 불균형 데이터 처리
pip install pandas scikit-learn imbalanced-learn

# 2. 정형 데이터 딥러닝 (TabNet, Transformer-based Tabular)
pip install pytorch-tabnet

# 3. 그래프 신경망 (거래 관계망 분석용)
pip install torch-geometric

# 4. 고성능 부스팅 모델 (비교용)
pip install xgboost lightgbm catboost
```

---

## 🗺️ Case Study Roadmap (Part 1~5)

1. **[Part 1. Transaction Log & Feature Engineering](./Part_1_Data.md)**: 
   - 시계열 기반의 결제 패턴 추출 및 가변적 특징(Variable-length) 처리.
2. **[Part 2. Tabular Deep Learning Models](./Part_2_Model.md)**: 
   - 엑셀 데이터를 이미지처럼 이해하는 TabNet과 Transformer 아키텍처.
3. **[Part 3. Graph Neural Networks (GNN) for Money Laundering](./Part_3_Train.md)**: 
   - 거래 당사자 간의 관계망을 분석하여 조직적 범죄 포착하기.
4. **[Part 4. Precision-Recall in High Stake](./Part_4_Eval.md)**: 
   - 0.01%의 클래스 불균형을 극복하는 평가 지표와 비용 함수 설계.
5. **[Part 5. Real-time Serving & Risk Control](./Part_5_Advanced.md)**: 
   - 지연 시간 최소화(Ultra-low Latency)를 위한 서빙 환경과 리스크 대시보드.

---

## 🧪 Quick Test: Distance from Normal Pattern

환전, 해외 결제 등 평소와 다른 사용자의 위치 기반 이상 징후를 판단하는 기초 로직입니다.

```python
import numpy as np

def check_location_anomaly(last_locations, new_location, time_diff_hours):
    """
    물리적 이동 한계(속도)를 이용한 단순 이상 감지
    """
    if last_locations:
        last_loc = last_locations[-1]
        dist = np.linalg.norm(np.array(new_location) - np.array(last_loc))
        
        # 시속 900km(비행기 속도) 이상의 이동이 발생했는지 확인
        speed = dist / time_diff_hours
        if speed > 900:
            print(f"🚨 [ALERT] Impossible Speed: {speed:.2f} km/h")
            return True
    return False
```

---

## 📚 References & Resources

- **TabNet**: "TabNet: Attentive Interpretable Tabular Learning" (Arik & Pfister, 2021) - [arXiv:1908.07442](https://arxiv.org/abs/1908.07442)
- **GNN for Anti-Money Laundering**: "Anti-Money Laundering in Bitcoin: Experimenting with Graph Convolutional Networks" (Weber et al., 2019) - [arXiv:1908.02591](https://arxiv.org/abs/1908.02591)
- **Financial Fraud Detection**: "Deep Learning for Financial Applications: A Survey" (Ozbayoglu et al., 2020)
- **Theory & Architecture**:
  - [C03: RNN & LSTM (로그 데이터 순차 분석)](../../02_Deep_Learning_Models/Chapters/C03_RNN_LSTM_Deep_Dive.md)
  - [C09: Transformer (비정형 패턴 포착)](../../02_Deep_Learning_Models/Chapters/C09_Transformer_BERT_Deep_Dive.md)
  - [C13: GNN (거래 네트워크 관계망 분석)](../../02_Deep_Learning_Models/Chapters/C13_GNN_Deep_Dive.md)
- **Master Sources**: [Job_guide/SOURCES.md](../../Job_guide/SOURCES.md)

---
- **[이전 단계: 금융 보안 직무 가이드](../../Job_guide/J12_Finance_Security_Fraud_Detection.md)**
- **[메인 네비게이터: Industry Map](../../Job_guide/Industry_Map.md)**
