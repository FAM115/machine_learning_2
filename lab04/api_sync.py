from enum import Enum
from typing import Optional

import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, field_validator

app = FastAPI()

pipe = joblib.load("../models/titanic_pipeline.joblib")


class Gender(str, Enum):
    male = "male"
    female = "female"


class titanicInput(BaseModel):
    pclass: Optional[int]
    sex: Optional[Gender]
    age: Optional[float]
    sibsp: Optional[float]
    parch: Optional[float]
    fare: Optional[float]

    @field_validator("age")
    def age_must_be_bigger_than_zero(cls, v):
        if v <= 0:
            raise ValueError("age must be bigger than 0")
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "pclass": 49,
                "sex": "female",
                "age": 84,
                "sibsp": 30,
                "parch": 73,
                "fare": 48,
            }
        }


class titanicOutput(BaseModel):
    survived: bool
    probability: float


@app.post("/predict", response_model=titanicOutput)
def predict(inp: titanicInput):
    inp_df = pd.DataFrame(jsonable_encoder(inp), index=[0])
    y_pred = pipe.predict(inp_df)
    y_pred_proba = pipe.predict_proba(inp_df)[:, 1]

    return titanicOutput(survived=bool(y_pred), probability=y_pred_proba)


class infoOutputModel(BaseModel):
    description: str
    version: str
    version_number: float


@app.get("/info", response_model=infoOutputModel)
def info():
    return infoOutputModel(
        description="Titanic Survival Prediction", version="v0.1", version_number=0.1
    )
