import joblib

from preprocessing import preprocess_car_data

scaler = joblib.load("../models/scaler.pkl")
model = joblib.load("../final_model/KNeighborsRegressor3.pkl")
sample_car = {
    "name": "Maruti Swift Dzire",
    "year": 2018,
    "km_driven": 45000,
    "fuel": "Petrol",
    "seller_type": "Individual",
    "transmission": "Manual",
    "owner": "First Owner"
}

processed_data = preprocess_car_data(
    sample_car,
    scaler.feature_names_in_
)

# print(processed_data)
# print("Shape:", processed_data.shape)
# print("Columns:", len(processed_data.columns))

scaled_data = scaler.transform(processed_data)

prediction = model.predict(scaled_data)

# print("Predicted Car Price:", prediction[0])