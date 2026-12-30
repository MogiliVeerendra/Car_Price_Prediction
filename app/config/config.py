import joblib as jb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

try:
    scaler = jb.load(BASE_DIR / "models" / "scaler.pkl")
    model = jb.load(BASE_DIR / "final_model" / "KNeighborsRegressor3.pkl")

    print("ML model loaded successfully")
    print("Scaler loaded successfully")

except FileNotFoundError:
    print("Scaler or model file is missing!")

except Exception as e:
    print(f"Error loading ML model: {e}")
    
