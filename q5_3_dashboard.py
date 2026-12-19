# Name: Harsh Netam
# Roll Number: RU-25-10554
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.3 - Executive Business Analytics Dashboard
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import FuncFormatter

BASE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.linspace(400000, 700000, 12) + rng.normal(0, 25000, 12)
expenses = np.linspace(300000, 480000, 12) + rng.normal(0, 20000, 12)
ad_spend = rng.uniform(20000, 80000, 12)
profit = revenue - expenses
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": profit, "Ad_Spend": ad_spend})
df.round(2).to_csv(os.path.join(BASE, "business_data.csv"), index=False)

categories = ["Electronics", "Clothing", "Grocery", "Furniture", "Toys"]
cat_sales = [820000, 540000, 960000, 410000, 270000]
order_values = rng.gamma(shape=3, scale=600, size=400)

lakh = FuncFormatter(lambda x, _: f"{x / 1e5:.0f}L")

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

ax = axes[0, 0]
ax.plot(df["Month"], df["Revenue"], marker="o", color="#2980b9", label="Revenue")
ax.plot(df["Month"], df["Expenses"], marker="s", color="#c0392b", label="Expenses")
ax.set(title="Monthly Revenue vs Expenses", xlabel="Month", ylabel="Amount (INR lakh)")
ax.yaxis.set_major_formatter(lakh)
ax.legend()

ax = axes[0, 1]
sc = ax.scatter(df["Ad_Spend"], df["Profit"], c=df["Profit"], cmap="viridis", s=90, edgecolor="black", label="Month")
m, b = np.polyfit(df["Ad_Spend"], df["Profit"], 1)
xs = np.linspace(df["Ad_Spend"].min(), df["Ad_Spend"].max(), 50)
ax.plot(xs, m * xs + b, "r--", label="Trend")
ax.set(title="Ad Spend vs Profit", xlabel="Ad Spend (INR)", ylabel="Profit (INR)")
ax.legend()

ax = axes[1, 0]
bars = ax.bar(categories, cat_sales, color=["#16a085", "#8e44ad", "#f39c12", "#2c3e50", "#d35400"], label="Sales")
ax.bar_label(bars, labels=[f"{v / 1e5:.1f}L" for v in cat_sales], padding=3)
ax.set(title="Category-wise Sales", xlabel="Category", ylabel="Sales (INR)")
ax.yaxis.set_major_formatter(lakh)
ax.legend()

ax = axes[1, 1]
ax.hist(order_values, bins=20, color="#27ae60", edgecolor="black", label="Orders")
ax.set(title="Order Value Distribution", xlabel="Order Value (INR)", ylabel="Frequency")
ax.legend()

fig.suptitle("Executive Business Analytics Dashboard", fontsize=18, fontweight="bold")
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig(os.path.join(BASE, "dashboard.png"), dpi=200)
print("Saved dashboard.png")
