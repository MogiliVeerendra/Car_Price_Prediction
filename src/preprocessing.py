import pandas as pd

REFERENCE_YEAR = 2026

OWNER_MAPPING = {
    "First Owner": 1,
    "Second Owner": 2,
    "Third Owner": 3,
    "Fourth & Above Owner": 4
}


def preprocess_car_data(car, expected_features):

    # Convert input dictionary into DataFrame
    car = pd.DataFrame([car])

    # Feature engineering
    car["car_Age"] = REFERENCE_YEAR - car["year"]

    car["kms_per_year"] = (
        car["km_driven"] /
        car["car_Age"].replace(0, 1)
    )

    car["Brand"] = car["name"].str.split().str[0]

    car = pd.get_dummies(
        car,
        columns=["fuel"],
        dtype="int"
    )

    car = pd.get_dummies(
        car,
        columns=["seller_type"],
        dtype="int"
    )

    car["owner"] = car["owner"].map(OWNER_MAPPING)
    car = pd.get_dummies(
        car,
        columns=["owner"],
        dtype="int"
    )

    car = pd.get_dummies(
        car,
        columns=["transmission"],
        dtype="int"
    )

    car = pd.get_dummies(
        car,
        columns=["Brand"],
        dtype="int"
    )
    car = car.drop(columns=["name"])

    car = car.reindex(
        columns=expected_features,
        fill_value=0
    )

    return car