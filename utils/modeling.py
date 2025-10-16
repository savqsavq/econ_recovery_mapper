import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

def fit_growth_model(df):
    X = df[["inflation_rate", "unemployment"]]
    y = df["gdp_growth"]
    model = LinearRegression().fit(X, y)
    preds = model.predict(X)
    df["predicted_gdp"] = preds
    df["residual"] = (df["gdp_growth"] - preds).round(3)
    summary = {
        "coeff": dict(zip(X.columns, model.coef_)),
        "r2": round(r2_score(y, preds), 3)
    }
    return df, model, summary

def forecast_future(model, last_recovery, inflation, unemployment, years):
    f = pd.DataFrame({"year": years,
                      "inflation_rate": inflation,
                      "unemployment": unemployment})
    f["predicted_gdp"] = model.predict(f[["inflation_rate","unemployment"]])
    f["recovery_index"] = last_recovery + np.cumsum(f["predicted_gdp"])
    return f