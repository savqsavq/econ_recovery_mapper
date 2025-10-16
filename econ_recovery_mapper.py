import pandas as pd

data = pd.DataFrame({
    "year":[2020,2021,2022,2023],
    "gdp_growth":[-3.5,5.9,2.7,2.3]
})
data["recovery_index"] = data["gdp_growth"].cumsum()
print(data)