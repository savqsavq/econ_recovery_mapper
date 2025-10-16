import pandas as pd
import numpy as np

def build_base():
    df = pd.DataFrame({
        "year": [2020, 2021, 2022, 2023],
        "gdp_growth": [-3.5, 5.9, 2.7, 2.3],
        "inflation_rate": [1.2, 4.7, 8.0, 3.4],
        "unemployment": [8.1, 5.4, 3.8, 3.5]
    })
    df["recovery_index"] = df["gdp_growth"].cumsum()
    df["recovery_ratio"] = df["recovery_index"] / abs(df["gdp_growth"].min())
    return df

def add_sentiment(df):
    df["sentiment_score"] = (
        (df["gdp_growth"] - df["inflation_rate"]) / (df["unemployment"] + 0.5)
    ).round(2)
    return df

def classify_growth(x):
    if x > 4:
        return "strong"
    elif x > 2:
        return "moderate"
    elif x > 0:
        return "mild"
    else:
        return "recession"

def momentum(df):
    df["momentum"] = df["recovery_index"].diff().fillna(0)
    df["momentum_signal"] = np.where(df["momentum"] > 0, "up", "down")
    return df