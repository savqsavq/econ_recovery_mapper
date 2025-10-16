import pandas as pd
from utils.dataops import build_base, add_sentiment, classify_growth, momentum
from utils.modeling import fit_growth_model, forecast_future
from utils.analysis import merge_timeline, basic_plot
from utils.export import save_all

data = build_base()
data = add_sentiment(data)
data, model, summary = fit_growth_model(data)

print("regression summary:")
print(summary)

data["growth_label"] = data["gdp_growth"].apply(classify_growth)
data = momentum(data)

future = forecast_future(
    model,
    last_recovery=data["recovery_index"].iloc[-1],
    inflation=[2.8, 2.5],
    unemployment=[3.3, 3.1],
    years=[2024, 2025]
)
future["growth_label"] = future["predicted_gdp"].apply(classify_growth)

timeline = merge_timeline(data, future)
print(timeline[["year","gdp_growth","predicted_gdp","recovery_index","growth_label"]])

basic_plot(timeline, data)

corr = data[["gdp_growth","inflation_rate","unemployment","sentiment_score"]].corr().round(2)
print("correlations:\n", corr)

save_all(data, future, corr)