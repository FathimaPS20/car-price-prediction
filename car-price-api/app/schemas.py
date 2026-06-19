from pydantic import BaseModel


class CarFeatures(BaseModel):
    present_price: float
    kms_driven: int
    past_owners: int
    age: int
    fuel_type: str
    seller_type: str
    transmission: str