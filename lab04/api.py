from enum import Enum
from typing import Optional

import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, field_validator


class Gender(str, Enum):
    male = "male"
    female = "female"


class titanic_input(BaseModel):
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


class titanic_output(titanic_input):
    pred: bool
    pred_proba: float


def make_prediction(pipe, inp):
    inp_df = pd.DataFrame(jsonable_encoder(inp), index=[0])
    y_pred = pipe.predict(inp_df)
    y_pred_proba = pipe.predict_proba(inp_df)

    return {"pred": y_pred[0], "pred_proba": y_pred_proba[0][1]}


pipe = joblib.load("../models/titanic_pipeline.joblib")


app = FastAPI()


@app.post("/predict", response_model=titanic_output)
async def predict(inp: titanic_input):
    res = make_prediction(pipe, inp)

    response = inp.dict(by_alias=True)
    response.update(res)
    return response
