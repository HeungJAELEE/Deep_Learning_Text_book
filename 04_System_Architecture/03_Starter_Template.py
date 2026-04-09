"""
🚀 PyTorch 딥러닝 황금 템플릿 (Starter Template)
- 대상: 왕왕초보 (입문자)
- 예제: MNIST (손글씨 숫자 분류)
- 설명: 이 코드를 기반으로 모델 구조(Brain)와 데이터 경로만 바꾸면 거의 모든 AI 학습이 가능합니다.
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

# ==========================================
# 1. 하이퍼파라미터 설정 (Config)
# ==========================================
BATCH_SIZE = 64        # 한 번에 풀 문제 수
EPOCHS = 5             # 전체 문제집을 총 몇 번 반복해서 볼 것인가
LEARNING_RATE = 0.001  # 모델이 지식을 수정하는 보폭 (너무 크면 발광, 작으면 거북이)
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu") # GPU 있으면 쓰고 없음 CPU

print(f"Using {DEVICE} device")

# ==========================================
# 2. 데이터 준비 (Data Preparation)
# ==========================================
# 이미지를 0~1 사이의 숫자로 바꾸고 정규화하는 전처리
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.1307,), (0.3081,))
])

# 학습 데이터와 테스트 데이터 다운로드/불러오기
train_dataset = datasets.MNIST(root='./data', train=True, download=True, transform=transform)
test_dataset = datasets.MNIST(root='./data', train=False, transform=transform)

# DataLoader: 데이터를 묶어서 배달해주는 트럭 역할
train_loader = DataLoader(dataset=train_dataset, batch_size=BATCH_SIZE, shuffle=True)
test_loader = DataLoader(dataset=test_dataset, batch_size=BATCH_SIZE, shuffle=False)


# ==========================================
# 3. 모델 설계 (Model Architecture)
# ==========================================
class SimpleBrain(nn.Module):
    def __init__(self):
        super(SimpleBrain, self).__init__()
        # 28x28 이미지를 한 줄로 펴서(784) 입력받음 -> 128개 특징 추출 -> 최종 10개(0~9)로 분류
        self.flatten = nn.Flatten()
        self.linear_relu_stack = nn.Sequential(
            nn.Linear(28*28, 128),
            nn.ReLU(),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 10)
        )

    def forward(self, x):
        x = self.flatten(x)
        logits = self.linear_relu_stack(x)
        return logits

# 모델 인스턴스 생성 + GPU/CPU로 보내기
model = SimpleBrain().to(DEVICE)


# ==========================================
# 4. 손실함수 및 옵티마이저 (Loss & Optimizer)
# ==========================================
criterion = nn.CrossEntropyLoss()                 # 분류 문제의 표준 '간보기' (정답과 얼마나 다른지)
optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE) # 똑똑한 요리사 (공부하는 방식 정하기)


# ==========================================
# 5. 학습 루프 (Training Loop)
# ==========================================
def train():
    model.train() # 학습 모드 시작
    for epoch in range(EPOCHS):
        total_loss = 0
        for batch_idx, (data, target) in enumerate(train_loader):
            # 데이터를 기기(GPU/CPU)로 보내기
            data, target = data.to(DEVICE), target.to(DEVICE)

            # 1단계: 기울기 초기화 (지난번 오답노트 지우기)
            optimizer.zero_grad()
            
            # 2단계: 예측 (모델에 데이터 넣기)
            output = model(data)
            
            # 3단계: 손실 계산 (얼마나 틀렸나?)
            loss = criterion(output, target)
            
            # 4단계: 역전파 (틀린 원인을 뒤에서부터 찾기)
            loss.backward()
            
            # 5단계: 가중치 업데이트 (진짜 공부하기)
            optimizer.step()
            
            total_loss += loss.item()
            
            if batch_idx % 100 == 0:
                print(f"Epoch {epoch+1} [{batch_idx * len(data)}/{len(train_loader.dataset)}] Loss: {loss.item():.6f}")
        
        print(f"===> Epoch {epoch+1} Finished! Avg Loss: {total_loss/len(train_loader):.4f}")


# ==========================================
# 6. 테스트/평가 (Evaluation)
# ==========================================
def test():
    model.eval() # 평가 모드 (기울기 계산 중단, Dropout 등 끔)
    correct = 0
    with torch.no_grad(): # 메모리 절약을 위해 '공부(기울기 계산)'는 안 함
        for data, target in test_loader:
            data, target = data.to(DEVICE), target.to(DEVICE)
            output = model(data)
            pred = output.argmax(dim=1, keepdim=True) # 가장 높은 확률인 숫자를 정답으로 선택
            correct += pred.eq(target.view_as(pred)).sum().item()

    print(f"\n[Test Result] Accuracy: {100. * correct / len(test_loader.dataset):.2f}%")


# ==========================================
# 실행부 (Main)
# ==========================================
if __name__ == "__main__":
    print("Starting Training...")
    train()
    print("\nStarting Evaluation...")
    test()
    print("\nMission Accomplished! 🚀")
