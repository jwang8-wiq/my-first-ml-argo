from fastapi import FastAPI
import numpy as np
import joblib
from pydantic import BaseModel
import starlette
from typing import List

app = FastAPI()

@app.get("/")
def read_main():
    return {"message": "Welcome"}

class WineData(BaseModel):
    fixed_acidity: float
    volatile_acidity: float
    citric_acid: float
    residual_sugar: float
    chlorides: float
    free_sulfur_dioxide: float
    total_sulfur_dioxide: float
    density: float
    pH: float
    sulphates: float
    alcohol: float

@app.post("/winequality/")
def analyze_wine_quality(wine_data: WineData):
    classifier = joblib.load("saved_model/wine_quality_model.pkl")
    print("The data is \n")
    print(wine_data)
    predict_data = [
        wine_data.fixed_acidity,
        wine_data.volatile_acidity,
        wine_data.citric_acid,
        wine_data.residual_sugar,
        wine_data.chlorides,
        wine_data.free_sulfur_dioxide,
        wine_data.total_sulfur_dioxide,
        wine_data.density,
        wine_data.pH,
        wine_data.sulphates,
        wine_data.alcohol,
    ]
    predict_data = np.array(predict_data).reshape(1, -1)
    prediction = classifier.predict(predict_data)
    print("thre predictin is")
    print(prediction, type(prediction))

    return_obj = {"quality": int(prediction)}
    return return_obj