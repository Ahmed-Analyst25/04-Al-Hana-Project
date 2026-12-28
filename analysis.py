from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

data = Path(__file__).resolve().parent / "Project Analysis" / "data" / "processed"
sales = pd.read_csv(data / "sales_clean.csv", parse_dates=["date"], dayfirst=True)
products = pd.read_csv(data / "products_clean.csv")
assert products.product_id.is_unique and sales.product_id.isin(products.product_id).all()
revenue = sales.line_total_egp.sum()
profit = sales.line_profit_egp.sum()
orders = sales.transaction_id.nunique()
print(f"{len(sales):,} lines | {orders:,} transactions | {sales.product_id.nunique()} products")
print(f"Sales EGP {revenue:,.2f} | Profit EGP {profit:,.2f} | Margin {profit/revenue:.2%} | Basket EGP {revenue/orders:,.2f}")
for category, rate in [("مشروبات", .25), ("بقالة أساسية", .10)]:
    subset = sales.loc[(sales.category_ar == category) & (sales.discount_pct == rate), "line_profit_egp"]
    print(f"{category} at {rate:.0%} | {len(subset):,} lines | {(subset < 0).sum():,} negative | EGP {subset.sum():,.2f}")

names = {"بقالة أساسية":"Staples", "لحوم ودواجن":"Meat & poultry", "ألبان":"Dairy", "حلويات ورمضان":"Sweets & Ramadan",
         "مشروبات":"Beverages", "عناية شخصية":"Personal care", "منظفات ومنزلية":"Household", "خضروات وفاكهة":"Produce",
         "سناكس":"Snacks", "مجمدات":"Frozen food", "مخبوزات":"Bakery"}
summary = sales.groupby("category_ar")[["line_total_egp","line_profit_egp"]].sum().rename(index=names)
summary = summary.sort_values("line_total_egp").tail(6)
fig, axes = plt.subplots(1,2, figsize=(11,3.8), sharey=True)
fig.subplots_adjust(left=.19,right=.94,top=.75,bottom=.07,wspace=.34)
fig.text(.03,.89,"Al Hana Market   /   Top six categories by sales",fontsize=17,weight="bold",color="#152e48")
fig.text(.97,.89,"JAN – MAR 2026",ha="right",fontsize=11,color="#436076")
for ax, values, title, color, fmt in [
    (axes[0],summary.line_total_egp/1000000,"Sales  ·  EGP millions","#245581",".2f"),
    (axes[1],summary.line_profit_egp/summary.line_total_egp,"Profit margin","#087e72",".1%")]:
    bars = ax.barh(values.index,values,height=.55,color=color)
    ax.bar_label(bars,labels=[format(v,fmt) for v in values],padding=6,color="#152e48")
    ax.set_title(title,loc="left",fontsize=11,color=color,weight="bold")
    ax.spines[:].set_visible(False)
    ax.set_xticks([])
    ax.tick_params(axis="y",length=0,pad=9,labelcolor="#152e48")
fig.savefig(data.parents[1]/"categories.png",dpi=160)
