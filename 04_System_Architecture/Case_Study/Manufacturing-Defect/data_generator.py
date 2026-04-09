import os
import pandas as pd
import numpy as np
from PIL import Image
import torch

def generate_mock_factory_data(base_path="./", num_samples=20):
    """실무 환경 시뮬레이션을 위한 데이터 생성기"""
    data_path = os.path.join(base_path, "data")
    img_path = os.path.join(data_path, "images")
    os.makedirs(img_path, exist_ok=True)
    
    print(f"🛠️ Generating {num_samples} samples at {data_path}...")
    
    # 1. 샌서 데이터 생성 (정형)
    data = {
        'timestamp': pd.date_range(start='2024-01-01', periods=num_samples, freq='H'),
        'temp': np.random.normal(25, 2, num_samples),
        'vibration': np.random.normal(0.15, 0.05, num_samples),
        'label': np.random.choice([0, 1], size=num_samples, p=[0.9, 0.1])
    }
    
    # 약간의 결측치 주입
    df = pd.DataFrame(data)
    df.loc[np.random.choice(df.index, 2), 'temp'] = np.nan
    df.loc[np.random.choice(df.index, 2), 'vibration'] = np.nan
    
    df.to_csv(os.path.join(data_path, "sensor_logs.csv"), index=False)
    
    # 2. 이미지 데이터 생성 (비정형)
    for i in range(num_samples):
        # 224x224 랜덤 노이즈 이미지 (제조품 표면 흉내)
        img_array = np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8)
        img = Image.fromarray(img_array)
        img.save(os.path.join(img_path, f"sample_{i:03d}.jpg"))
        
    print("✅ Mock data generation complete.")

if __name__ == "__main__":
    generate_mock_factory_data(num_samples=50)
