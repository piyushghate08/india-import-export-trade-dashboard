import pandas as pd
df = pd.read_csv("trade_data.csv", parse_dates=["order_date"])
print("Raw:", df.shape)
df = df.drop_duplicates(subset="order_id")
df["country"] = df["country"].str.strip().str.title().replace({"Uae":"UAE","Usa":"USA","Uk":"UK"})
# fill missing shipping cost with the median % of value for that shipping mode
pct = (df.shipping_cost_usd/df.trade_value_usd).groupby(df.shipping_mode).median()
mask = df.shipping_cost_usd.isna()
df.loc[mask,"shipping_cost_usd"] = (df.loc[mask,"trade_value_usd"]*df.loc[mask,"shipping_mode"].map(pct)).round(2)
# features for Power BI
df["year"]=df.order_date.dt.year; df["month"]=df.order_date.dt.month_name()
df["quarter"]="Q"+df.order_date.dt.quarter.astype(str)
df["is_delayed"]=(df.status=="Delayed").astype(int)
df.to_csv("trade_data_clean.csv", index=False)
print("Clean:", df.shape)
print(df.groupby("trade_type").trade_value_usd.sum().round(0))
print(df.groupby("category").profit_usd.sum().sort_values(ascending=False).round(0))
