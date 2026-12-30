# Car Price Prediction

## About the Project

This project predicts the selling price of a used car based on its details.

It uses Machine Learning to estimate the car's price based on information such as brand, manufacturing year, fuel type, transmission, ownership, and kilometres driven.

The trained ML model is integrated with FastAPI to provide predictions through a REST API.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- FastAPI
- Uvicorn
- Joblib

## Machine Learning Model

This project uses **K-Nearest Neighbors (KNN) Regressor** to predict used car prices.

- Model: KNeighborsRegressor
- Number of Neighbors (K): 3
- Feature Scaling: StandardScaler
- Problem Type: Regression

## Project Features

- Predicts used car selling prices.
- Takes car details as input through an API.
- Preprocesses input data before prediction.
- Uses a saved ML model and scaler.
- Validates input data using Pydantic.
- Returns predictions in Indian Rupees (INR).

## Project Structure

```text
Car_Price_Prediction/
│
├── data/
│   ├── raw/
│   └── interim/
│
├── notebooks/
│
├── models/
│   └── scaler.pkl
│
├── final_model/
│   └── KNeighborsRegressor3.pkl
│
├── main.py
├── preprocessing.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MogiliVeerendra/Car_Price_Prediction.git
```

### 2. Open the Project Folder

```bash
cd Car_Price_Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Required Packages

```bash
pip install -r requirements.txt
```

### 5. Run the FastAPI Application

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation.

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Use the `/predict` POST endpoint to predict a car's selling price.

### Sample Request

```json
{
    "name": "Maruti Swift Dzire",
    "year": 2018,
    "km_driven": 45000,
    "fuel": "Petrol",
    "seller_type": "Individual",
    "transmission": "Manual",
    "owner": "First Owner"
}
```

### Sample Response

```json
{
    "predicted_price":  557666.67,
    "currency": "INR"
}
```

## How It Works

1. The user sends car details through the API.
2. FastAPI validates the input data.
3. The preprocessing function prepares the data.
4. The input features are transformed using the saved StandardScaler.
5. The trained KNN model predicts the car price.
6. The API returns the predicted price in INR.

## Future Improvements

- Deploy the API to a cloud platform.
- Build a simple frontend for users.
- Improve prediction accuracy.
- Add more car details and features.
- Monitor model performance.

## Author

**Veerendra Mogili**

GitHub: [MogiliVeerendra](https://github.com/MogiliVeerendra)
