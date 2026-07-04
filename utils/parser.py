import pandas as pd

def load_transactions(filepath="sample_data.csv"):
    df = pd.read_csv(filepath, parse_dates=["date"])
    df["amount"] = df["amount"].astype(float)
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df

def summarize_by_category(df):
    return df.groupby("category")["amount"].sum().sort_values(ascending=False)

def summarize_by_month(df):
    return df.groupby("month")["amount"].sum()