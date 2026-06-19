from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from app.schemas import CarFeatures
from app.predictor import predict_price

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/predict")
def predict(car: CarFeatures):
    price = predict_price(car.model_dump())

    return {
        "predicted_price_lacs": price
    }