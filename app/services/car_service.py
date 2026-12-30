from src.preprocessing import preprocess_car_data
from app.config.config import model,scaler

def predict_price(car):
    
    car_data = car.model_dump()
    processed_data = preprocess_car_data(
        car_data,
        scaler.feature_names_in_
    )

    scaled_data = scaler.transform(processed_data)
    prediction = model.predict(scaled_data)

    return {
        "predicted_price": round(float(prediction[0][0]), 2),
        "currency": "INR"
    }