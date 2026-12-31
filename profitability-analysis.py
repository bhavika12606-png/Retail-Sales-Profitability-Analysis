from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
raw = pd.read_csv(DATA / "retail-sales-raw.csv")
df = raw.drop_duplicates(subset=["order_id"], keep="first").copy()
df["date_parsed"] = pd.to_datetime(df["date"], errors="coerce")
df["category"] = df["category"].astype("string").str.strip().str.title()
df["region"] = df["region"].astype("string").str.strip().str.title()
clean = df.dropna(subset=["unit_price"]).loc[lambda x: x["date_parsed"].notna()].copy()
clean["date"] = clean["date_parsed"].dt.strftime("%Y-%m-%d")
clean = clean.drop(columns=["date_parsed"])
clean["gross_sales"] = clean["quantity"] * clean["unit_price"]
clean["cost"] = clean["quantity"] * clean["unit_cost"]
clean["gross_profit"] = clean["gross_sales"] - clean["cost"]
clean["gross_margin_pct"] = clean["gross_profit"] / clean["gross_sales"] * 100
clean.to_csv(DATA / "cleaned-sales.csv", index=False)
valid = clean[clean["returned"] == 0]
print("Rows:", len(clean), "| non-returned:", len(valid))
print("Sales:", valid["gross_sales"].sum())
print("Profit:", valid["gross_profit"].sum())
print("Margin %:", valid["gross_profit"].sum()/valid["gross_sales"].sum()*100)
