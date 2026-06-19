import joblib
import pandas as pd

from app.config import MODEL_PATH

# Load saved artifacts
artifacts = joblib.load(MODEL_PATH)

model = artifacts["model"]
MODEL_COLUMNS = artifacts["feature_columns"]


def prepare_features(data: dict):

    df = pd.DataFrame([{
        "Present_Price(lacs)": data["present_price"] / 100000,
        "Kms_Driven": data["kms_driven"],
        "Past_Owners": data["past_owners"],
        "Age": data["age"],
        "Fuel_Type_Diesel": 1 if data["fuel_type"] == "Diesel" else 0,
        "Fuel_Type_Petrol": 1 if data["fuel_type"] == "Petrol" else 0,
        "Seller_Type_Individual": 1 if data["seller_type"] == "Individual" else 0,
        "Transmission_Manual": 1 if data["transmission"] == "Manual" else 0,
    }])

    df = df.reindex(columns=MODEL_COLUMNS, fill_value=0)

    return df


def predict_price(data: dict):

    features = prepare_features(data)

    prediction = model.predict(features)

    return round(float(prediction[0]), 2)