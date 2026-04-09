"""
🏭 통합 실무 예시: 제조 공정 불량 탐지 AI 파이프라인 (Advanced Prototype)

이 코드는 실제 디스크의 이미지와 CSV 파일을 로드하여 동작하는 현업 소형 프로젝트 구조입니다.
실습 전 `data_generator.py`를 먼저 실행하여 가상 데이터를 생성하십시오.
"""

import os
import pandas as pd
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, Dataset
from PIL import Image
from torchvision import transforms
from sklearn.impute import KNNImputer
from sklearn.preprocessing import StandardScaler
import mlflow

# ---------------------------------------------------------
# [단계 1] 데이터 수집 및 로드
# ---------------------------------------------------------
def load_real_world_data():
    print("🚀 [Step 1] Loading data from disk...")
    csv_path = "data/sensor_logs.csv"
    img_dir = "data/images"
    
    if not os.path.exists(csv_path):
        raise FileNotFoundError("먼저 data_generator.py를 실행하여 데이터를 생성하세요!")
        
    df = pd.DataFrame(pd.read_csv(csv_path))
    image_files = sorted([f for f in os.listdir(img_dir) if f.endswith('.jpg')])
    
    return df, img_dir, image_files

# ---------------------------------------------------------
# [단계 2 & 3] 데이터 정제 및 특징 추출
# ---------------------------------------------------------
def preprocess_sensor(df):
    print("🧹 [Step 2 & 3] Preprocessing Sensor Data...")
    
    # 결측치 처리 (01_01)
    # timestamp 칼럼은 전처리에서 제외
    numeric_cols = ['temp', 'vibration']
    imputer = KNNImputer(n_neighbors=3)
    df[numeric_cols] = imputer.fit_transform(df[numeric_cols])
    
    # 스케일링
    scaler = StandardScaler()
    df[numeric_cols] = scaler.fit_transform(df[numeric_cols])
    
    return df, scaler

# [챕터 01_07] 파일 기반 커스텀 Dataset
class FactoryFileDataset(Dataset):
    def __init__(self, df, img_dir, img_files, transform=None):
        self.df = df
        self.img_dir = img_dir
        self.img_files = img_files
        self.transform = transform or transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ])

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        # 이미지 로드
        img_path = os.path.join(self.img_dir, self.img_files[idx])
        image = Image.open(img_path).convert('RGB')
        image = self.transform(image)
        
        # 센서 데이터 및 라벨
        sensor = torch.tensor(self.df.iloc[idx][['temp', 'vibration']].values.astype(np.float32))
        label = torch.tensor(self.df.iloc[idx]['label'], dtype=torch.long)
        
        return image, sensor, label

# ---------------------------------------------------------
# [단계 4] 모델 학습 (03_02 Mixed Precision 적용)
# ---------------------------------------------------------
class MultiModalNet(nn.Module):
    def __init__(self):
        super().__init__()
        # 간단한 이미지 특징 추출기
        self.cnn = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1), nn.ReLU(),
            nn.MaxPool2d(2), nn.Flatten()
        )
        # 피처 결합 (16*112*112 + 2)
        self.fc = nn.Linear(16 * 112 * 112 + 2, 2)

    def forward(self, img, sensor):
        x1 = self.cnn(img)
        combined = torch.cat([x1, sensor], dim=1)
        return self.fc(combined)

def train_one_epoch(model, loader, optimizer, criterion, scaler, device):
    model.train()
    total_loss = 0
    for imgs, sensors, labels in loader:
        imgs, sensors, labels = imgs.to(device), sensors.to(device), labels.to(device)
        
        optimizer.zero_grad()
        with torch.cuda.amp.autocast(enabled=(device == "cuda")):
            outputs = model(imgs, sensors)
            loss = criterion(outputs, labels)
            
        scaler.scale(loss).backward()
        scaler.step(optimizer)
        scaler.update()
        total_loss += loss.item()
    return total_loss / len(loader)

# ---------------------------------------------------------
# [단계 5~7] 파이프라인 통합 실행
# ---------------------------------------------------------
def run_integrated_pipeline():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    mlflow.set_experiment("Manufacturing_Integrated_Project")
    
    with mlflow.start_run():
        # 1. 데이터 로드
        df, img_dir, img_files = load_real_world_data()
        
        # 2. 전처리
        df_processed, _ = preprocess_sensor(df)
        
        # 3. 데이터셋 구축
        dataset = FactoryFileDataset(df_processed, img_dir, img_files)
        loader = DataLoader(dataset, batch_size=4, shuffle=True, num_workers=2) # 03_01 최적화
        
        # 4. 학습 준비
        model = MultiModalNet().to(device)
        optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)
        criterion = nn.CrossEntropyLoss()
        scaler = torch.cuda.amp.GradScaler(enabled=(device == "cuda"))
        
        # 5. 로깅 및 학습
        print(f"🔥 Training on {device}...")
        avg_loss = train_one_epoch(model, loader, optimizer, criterion, scaler, device)
        
        mlflow.log_metric("train_loss", avg_loss)
        print(f"✅ Training Finished. Avg Loss: {avg_loss:.4f}")
        
        # 6. 모델 저장 (04_02)
        mlflow.pytorch.log_model(model, "final_factory_model")
        print("💾 Model registered to Registry.")

if __name__ == "__main__":
    # 프로젝트 실행 경로가 다를 수 있으므로 폴더 위치 확인 필요
    try:
        run_integrated_pipeline()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Tip: Case-Study/Manufacturing-Defect 폴더 내에서 실행 중인지 확인하세요.")
