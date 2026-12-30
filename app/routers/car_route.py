from fastapi import APIRouter,HTTPException
from app.schemas.carDetails import CarDetails
from app.services.car_service import predict_price

router = APIRouter()


@router.get("/")
def home():
    return {
        "message":"welcome to car price prediction"
    }


@router.post("/predict")
def predict_car_price(car:CarDetails):
    try:
        car_price = predict_price(car)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    
    return car_price