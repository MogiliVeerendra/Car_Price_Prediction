from pydantic import BaseModel,Field
from typing import Literal

class CarDetails(BaseModel):
    name:str = Field(min_length=2)
    year: int = Field(ge=1990,le=2027)
    km_driven:int = Field(ge=0)
    fuel:Literal[
        "CNG",
        "Diesel",
        "Electric",
        "LPG",
        "Petrol"
    ]
    seller_type:Literal[
        "Dealer",
        "Individual",
        "Trustmake Dealer"
    ]
    transmission:Literal[
        "Automatic",
        "manual"
    ]
    owner:Literal[
        "First Owner",
        "Second Owner",
        "Third Owner",
        "Fourth & Above Owner"
    ]