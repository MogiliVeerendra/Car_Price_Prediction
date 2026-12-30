from fastapi import FastAPI
from app.routers.car_route import router


app = FastAPI(
    title="Car Price Prediction",
    description="Predicting second car price"
)

app.include_router(router)