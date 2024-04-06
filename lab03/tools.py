import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.metrics import mean_squared_error, r2_score


def get_training_data(
    csv_fp: str = None, remove_lat_lon: bool = True
) -> tuple[pd.DataFrame, np.array]:
    """
    Loads our dataset
    """
    if not csv_fp:
        df = pd.read_csv("../data/ames_housing/ames.csv", sep=";")
    else:
        df = pd.read_csv("../data/ames_housing/ames_broken.csv", sep=";")

    df = df.assign(
        Longitude=lambda x: x.Longitude.str.replace(",", ".").astype(np.float32),
        Latitude=lambda x: x.Latitude.str.replace(",", ".").astype(np.float32),
    )

    if remove_lat_lon:
        df = df.drop(["Longitude", "Latitude"], axis=1)

    TARGET = "Sale_Price"

    return df[[x for x in df.columns if x != TARGET]], np.array(df[TARGET])


class AddFeature(BaseEstimator, TransformerMixin):
    def __init__(self, fn):
        self.fn = fn
        self.cols_out = None

    def fit(self, X, y=None):
        return self

    def transform(self, X, y=None):
        df1 = self.fn(X)
        self.cols_out = df1.columns
        return df1

    def get_feature_names_out(self, input_features):
        return self.cols_out


def evaluate(model, X, y, typ):
    pred = model.predict(X)

    print("=" * 50)
    print(typ)
    print("=" * 50)
    print(f"train rmse:\t\t {mean_squared_error(y, pred, squared=False):.1f}")
    print(
        f"train rmse log:\t\t {mean_squared_error(np.log(y), np.log(pred), squared=False):.3f}"
    )
    print(f"train r2:\t\t {r2_score(y, pred):.3f}")
    print(f"mean salesPrice:\t {np.mean(y):.1f}")
    print(f"mean pred:\t\t {np.mean(pred):.1f}")
    print(f"mean log salesPrice:\t {np.mean(np.log(y)):.5f}")
    print(f"mean log pred:\t\t {np.mean(np.log(pred)):.5f}")
