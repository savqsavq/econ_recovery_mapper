def save_all(data, future, corr):
    data.to_csv("historical_recovery_data.csv", index=False)
    future.to_csv("forecast_projection.csv", index=False)
    corr.to_csv("economic_correlations.csv")
    print("exports complete -> csv files + plot")