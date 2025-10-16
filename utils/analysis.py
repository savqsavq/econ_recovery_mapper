import pandas as pd
import matplotlib.pyplot as plt

def merge_timeline(past, future):
    return pd.concat([past, future], ignore_index=True)

def basic_plot(df, actual_df, outname="gdp_projection.png"):
    plt.figure(figsize=(7,4))
    plt.plot(df["year"], df["predicted_gdp"], label="predicted", color="#b8a278")
    plt.plot(actual_df["year"], actual_df["gdp_growth"], "o-", label="actual", color="#5f5f5f")
    plt.axhline(0, color="gray", linestyle="--", linewidth=0.8)
    plt.title("GDP Growth & Projection")
    plt.xlabel("year")
    plt.ylabel("growth rate (%)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(outname)
    print("saved ->", outname)