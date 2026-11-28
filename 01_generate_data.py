"""Generates a realistic SYNTHETIC India import-export trade dataset (2023-2025).
Run: python 01_generate_data.py  ->  trade_data.csv
NOTE: Data is simulated for portfolio practice. Say so in your README/resume."""
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
N = 12000

products = {  # product: (category, unit_price_USD_low, high)
 "Basmati Rice":("Agriculture",900,1300),"Tea":("Agriculture",2200,3500),
 "Spices":("Agriculture",2500,6000),"Cotton Yarn":("Textiles",2800,4200),
 "Readymade Garments":("Textiles",8000,15000),"Pharmaceuticals":("Pharma",12000,30000),
 "Auto Components":("Engineering",5000,12000),"Machinery":("Engineering",15000,45000),
 "Gems & Jewellery":("Gems",20000,60000),"Petroleum Products":("Energy",600,900),
 "Electronics":("Electronics",9000,25000),"Chemicals":("Chemicals",1500,5000)}
countries = {"USA":"North America","UAE":"Middle East","China":"Asia","Germany":"Europe",
 "UK":"Europe","Singapore":"Asia","Saudi Arabia":"Middle East","Japan":"Asia",
 "Australia":"Oceania","Netherlands":"Europe","Bangladesh":"Asia","Russia":"Europe"}
ports = ["Mumbai (JNPT)","Chennai","Mundra","Kolkata","Visakhapatnam","Cochin"]
modes = ["Sea","Air","Road"]

dates = pd.to_datetime(rng.integers(pd.Timestamp("2023-01-01").value,
        pd.Timestamp("2025-12-31").value, N)).normalize()
prod = rng.choice(list(products), N)
df = pd.DataFrame({
 "order_id":[f"ORD{100000+i}" for i in range(N)],
 "order_date":dates,
 "trade_type":rng.choice(["Export","Import"], N, p=[0.55,0.45]),
 "product":prod,
 "category":[products[p][0] for p in prod],
 "country":rng.choice(list(countries), N),
 "port":rng.choice(ports, N, p=[.28,.18,.22,.1,.12,.1]),
 "shipping_mode":rng.choice(modes, N, p=[.72,.2,.08]),
 "quantity_tonnes":rng.integers(5,500,N),
})
df["region"] = df["country"].map(countries)
df["unit_price_usd"] = [round(rng.uniform(products[p][1],products[p][2]),2) for p in prod]
# seasonality: Q4 boost
season = np.where(df.order_date.dt.month.isin([10,11,12]),1.15,1.0)
df["trade_value_usd"] = (df.quantity_tonnes*df.unit_price_usd*season/10).round(2)
df["shipping_cost_usd"] = (df.trade_value_usd*rng.uniform(0.02,0.08,N)).round(2)
df["profit_margin_pct"] = rng.normal(12,4,N).clip(-5,28).round(2)
df["profit_usd"] = (df.trade_value_usd*df.profit_margin_pct/100).round(2)
df["delivery_days"] = np.select([df.shipping_mode=="Air",df.shipping_mode=="Road"],
   [rng.integers(2,7,N),rng.integers(4,12,N)], rng.integers(12,40,N))
df["status"] = rng.choice(["Delivered","In Transit","Delayed","Cancelled"],N,p=[.82,.06,.09,.03])
# deliberate dirt for cleaning practice (~1%)
idx = rng.choice(N,120,replace=False)
df.loc[idx[:40],"country"] = df.loc[idx[:40],"country"].str.lower()
df.loc[idx[40:80],"shipping_cost_usd"] = np.nan
df = pd.concat([df, df.sample(30, random_state=1)])  # duplicates
df.to_csv("trade_data.csv", index=False)
print(df.shape); print(df.head())
