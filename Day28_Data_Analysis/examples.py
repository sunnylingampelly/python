"""
Day 28 - Data analysis with NumPy, Pandas and Matplotlib
Run:  python examples.py

Needs third-party libraries. Install them once with:
    pip install numpy pandas matplotlib

Reads:   sales_data.csv (in this folder)
Writes:  charts/*.png   and   output/*.csv
"""

import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Check the libraries FIRST, so the learner gets a clear message
# ---------------------------------------------------------------------------
MISSING = []
try:
    import numpy as np
except ImportError:
    MISSING.append("numpy")
try:
    import pandas as pd
except ImportError:
    MISSING.append("pandas")
try:
    import matplotlib
    matplotlib.use("Agg")          # draw into files, never open a window
    import matplotlib.pyplot as plt
except ImportError:
    MISSING.append("matplotlib")

if MISSING:
    print("This lesson needs some libraries that are not installed yet:", ", ".join(MISSING))
    print("Install them with:")
    print("    pip install numpy pandas matplotlib")
    print("Then run this file again.")
    sys.exit(0)

HERE = Path(__file__).parent
DATA_FILE = HERE / "sales_data.csv"
CHARTS = HERE / "charts"
OUTPUT = HERE / "output"
CHARTS.mkdir(exist_ok=True)
OUTPUT.mkdir(exist_ok=True)

pd.set_option("display.width", 120)        # print wide tables on one line
pd.set_option("display.max_columns", 20)

print("numpy", np.__version__, "| pandas", pd.__version__, "| matplotlib", matplotlib.__version__)

# ===========================================================================
# PART 1 - NUMPY
# ===========================================================================
print("\n=== 1. Creating arrays ===")
a = np.array([1, 2, 3, 4])
print("a =", a, "| dtype:", a.dtype, "| shape:", a.shape, "| ndim:", a.ndim)
m = np.array([[1, 2, 3], [4, 5, 6]])
print("m =\n", m, "\nshape:", m.shape, "| size:", m.size)
print("zeros   :", np.zeros(3))
print("ones    :\n", np.ones((2, 2)))
print("arange  :", np.arange(0, 10, 2))
print("linspace:", np.linspace(0, 1, 5))
print("reshape :\n", np.arange(6).reshape(2, 3))


print("\n=== 2. Vectorized operations (no loops) ===")
prices = np.array([10.0, 20.0, 30.0])
print("prices * 1.2 :", prices * 1.2)
print("prices + prices:", prices + prices)
print("prices ** 2  :", prices ** 2)
print("np.sqrt      :", np.sqrt(prices).round(2))
print("prices > 15  :", prices > 15)
print("list * 2 is different:", [1, 2] * 2, "vs array * 2:", np.array([1, 2]) * 2)


print("\n=== 3. Broadcasting ===")
print("m + 10:\n", m + 10)
print("m * [1, 10, 100]:\n", m * np.array([1, 10, 100]))
col = np.array([[100], [200]])     # shape (2, 1) -> stretched across columns
print("m + column (2,1):\n", m + col)


print("\n=== 4. Indexing, slicing, boolean masks ===")
a = np.array([10, 20, 30, 40, 50])
print("a[0], a[-1]:", a[0], a[-1], "| a[1:4]:", a[1:4])
grid = np.arange(1, 10).reshape(3, 3)
print("grid:\n", grid)
print("grid[1, 2]:", grid[1, 2], "| column 0:", grid[:, 0], "| row 0:", grid[0, :])
print("a[a > 25]:", a[a > 25])
print("a[(a > 15) & (a < 45)]:", a[(a > 15) & (a < 45)])
a2 = a.copy()
a2[a2 > 30] = 0                    # change values with a mask
print("set >30 to 0:", a2)


print("\n=== 5. Aggregate functions ===")
nums = np.array([4, 8, 15, 16, 23, 42])
print("sum:", nums.sum(), "| mean:", nums.mean(), "| min:", nums.min(), "| max:", nums.max())
print("std:", round(nums.std(), 3), "| median:", np.median(nums), "| argmax:", nums.argmax())
print("cumsum:", np.cumsum(nums))
mm = np.array([[1, 2], [3, 4]])
print("sum axis=0 (down columns):", mm.sum(axis=0), "| axis=1 (across rows):", mm.sum(axis=1))


print("\n=== 6. Random numbers (reproducible with a seed) ===")
rng = np.random.default_rng(seed=42)
print("dice    :", rng.integers(1, 7, size=10))
print("random  :", rng.random(3).round(3))
heights = rng.normal(loc=170, scale=10, size=1000)
print(f"normal  : mean={heights.mean():.1f} std={heights.std():.1f} (expected ~170 and ~10)")
print("choice  :", rng.choice(["rock", "paper", "scissors"], size=5))
rolls = rng.integers(1, 7, size=10_000)
values, counts = np.unique(rolls, return_counts=True)
print("10,000 dice rolls:", dict(zip(values.tolist(), counts.tolist())))


# ===========================================================================
# PART 2 - PANDAS
# ===========================================================================
print("\n=== 7. Series and DataFrame ===")
s = pd.Series([3, 5, 2], index=["apples", "pears", "kiwis"])
print(s)
print("s['pears'] =", s["pears"], "| sum =", s.sum())
people = pd.DataFrame({
    "name": ["Ana", "Ben", "Chen", "Dina"],
    "city": ["Paris", "Berlin", "Paris", "Rome"],
    "age": [21, 35, 28, 42],
})
print(people)


print("\n=== 8. read_csv and first look ===")
df = pd.read_csv(DATA_FILE, parse_dates=["date"])
print("shape:", df.shape)
print("columns:", list(df.columns))
print("\nhead():")
print(df.head())
print("\ninfo():")
df.info()
print("\ndescribe() of the number columns:")
print(df[["units", "unit_price", "discount", "rating"]].describe().round(2))


print("\n=== 9. Selecting columns and rows ===")
print("one column (Series):\n", df["product"].head(3))
print("two columns (DataFrame):\n", df[["product", "units"]].head(3))
print("loc[0:2, ['date', 'region']] (labels, end INCLUDED):\n", df.loc[0:2, ["date", "region"]])
print("iloc[:2, :3] (positions, end excluded):\n", df.iloc[:2, :3])


print("\n=== 10. Handling missing values ===")
print("missing per column:\n", df.isna().sum())
median_units = df["units"].median()
df["units"] = df["units"].fillna(median_units).astype(int)       # assign back!
print(f"filled missing units with the median ({median_units})")
print("rating mean (NaN skipped):", round(df["rating"].mean(), 2))
rated = df.dropna(subset=["rating"])
print("rows with a rating:", len(rated), "of", len(df))


print("\n=== 11. New columns (vectorized) ===")
df["revenue"] = (df["units"] * df["unit_price"] * (1 - df["discount"])).round(2)
df["month"] = df["date"].dt.strftime("%Y-%m")
df["weekday"] = df["date"].dt.day_name()
df["order_size"] = df["units"].apply(lambda u: "big" if u >= 20 else "small")
print(df[["date", "product", "units", "unit_price", "discount", "revenue", "month", "weekday", "order_size"]].head())


print("\n=== 12. Filtering ===")
big = df[df["revenue"] > 2000]
print("orders with revenue > 2000:", len(big))
north_office = df[(df["region"] == "North") & (df["category"] == "Office")]
print("North + Office orders:", len(north_office))
print("North or South:", len(df[df["region"].isin(["North", "South"])]))
print("not Electronics:", len(df[~(df["category"] == "Electronics")]))
print("product contains 'Pen':", df[df["product"].str.contains("Pen")]["product"].unique())
print("query():\n", df.query("units >= 50 and region == 'East'")[["date", "product", "units"]])


print("\n=== 13. Sorting ===")
print("top 5 orders by revenue:")
print(df.sort_values("revenue", ascending=False).head(5)[["order_id", "product", "region", "revenue"]])
print("nlargest(3, 'units'):")
print(df.nlargest(3, "units")[["product", "units"]])


print("\n=== 14. groupby and agg ===")
print("revenue per region:")
print(df.groupby("region")["revenue"].sum().sort_values(ascending=False).round(2))
summary = df.groupby("category").agg(
    orders=("order_id", "count"),
    units=("units", "sum"),
    revenue=("revenue", "sum"),
    avg_rating=("rating", "mean"),
).round(2).sort_values("revenue", ascending=False)
print("\nsummary per category:")
print(summary)
print("\npivot table: revenue by region x category")
pivot = df.pivot_table(index="region", columns="category", values="revenue",
                       aggfunc="sum", fill_value=0).round(0)
print(pivot)
monthly = df.groupby("month")["revenue"].sum().round(2)
print("\nrevenue per month:")
print(monthly)
print("\nbest salesperson:", df.groupby("salesperson")["revenue"].sum().idxmax())


print("\n=== 15. value_counts, unique, nunique ===")
print(df["region"].value_counts())
print("share per category:\n", df["category"].value_counts(normalize=True).round(3))
print("products:", sorted(df["product"].unique()), "| how many:", df["product"].nunique())


print("\n=== 16. merge (like SQL JOIN) ===")
targets = pd.DataFrame({"region": ["North", "South", "East", "West", "Central"],
                        "target": [40000, 35000, 45000, 30000, 10000]})
by_region = df.groupby("region", as_index=False)["revenue"].sum()
result = targets.merge(by_region, on="region", how="left")
result["revenue"] = result["revenue"].fillna(0).round(2)
result["hit_target"] = result["revenue"] >= result["target"]
print(result)


print("\n=== 17. Saving to CSV ===")
clean_path = OUTPUT / "clean_sales.csv"
df.to_csv(clean_path, index=False)
summary.to_csv(OUTPUT / "category_summary.csv")     # keep index: it is the category name
print("saved:", clean_path.name, "and category_summary.csv in", OUTPUT.name + "/")
print("read back rows:", len(pd.read_csv(clean_path)))


# ===========================================================================
# PART 3 - MATPLOTLIB
# ===========================================================================
print("\n=== 18. Line chart ===")
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(monthly.index, monthly.values, marker="o", color="tab:blue", label="revenue")
ax.set_title("Revenue per month (Jul-Dec 2026)")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.grid(alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig(CHARTS / "1_line_monthly_revenue.png", dpi=100)
plt.close(fig)
print("saved charts/1_line_monthly_revenue.png")


print("\n=== 19. Bar chart ===")
region_rev = df.groupby("region")["revenue"].sum().sort_values()
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(region_rev.index, region_rev.values, color="tab:green")
ax.bar_label(bars, fmt="%.0f", padding=3)       # numbers at the end of the bars
ax.set_title("Revenue by region")
ax.set_xlabel("Revenue")
fig.tight_layout()
fig.savefig(CHARTS / "2_bar_region_revenue.png", dpi=100)
plt.close(fig)
print("saved charts/2_bar_region_revenue.png")


print("\n=== 20. Scatter plot ===")
fig, ax = plt.subplots(figsize=(7, 4))
for category, group in df.groupby("category"):
    ax.scatter(group["unit_price"], group["units"], label=category, alpha=0.7)
ax.set_xscale("log")                             # prices go from 4.5 to 950 -> log scale helps
ax.set_title("Price vs units per order")
ax.set_xlabel("Unit price (log scale)")
ax.set_ylabel("Units")
ax.legend()
fig.tight_layout()
fig.savefig(CHARTS / "3_scatter_price_units.png", dpi=100)
plt.close(fig)
print("saved charts/3_scatter_price_units.png")


print("\n=== 21. Histogram ===")
fig, ax = plt.subplots(figsize=(7, 4))
ax.hist(df["revenue"], bins=15, color="tab:orange", edgecolor="white")
ax.axvline(df["revenue"].mean(), color="black", linestyle="--", label="mean")
ax.set_title("Distribution of order revenue")
ax.set_xlabel("Revenue per order")
ax.set_ylabel("Number of orders")
ax.legend()
fig.tight_layout()
fig.savefig(CHARTS / "4_hist_order_revenue.png", dpi=100)
plt.close(fig)
print("saved charts/4_hist_order_revenue.png")


print("\n=== 22. Subplots: a small dashboard ===")
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
axes[0, 0].plot(monthly.index, monthly.values, marker="o")
axes[0, 0].set_title("Monthly revenue")
cat_rev = summary["revenue"]
axes[0, 1].bar(cat_rev.index, cat_rev.values, color="tab:purple")
axes[0, 1].set_title("Revenue by category")
axes[0, 1].tick_params(axis="x", rotation=20)
axes[1, 0].hist(heights, bins=30, color="tab:gray")
axes[1, 0].set_title("NumPy: 1000 random heights")
counts_by_weekday = df["weekday"].value_counts().reindex(
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], fill_value=0)
axes[1, 1].bar(counts_by_weekday.index.str[:3], counts_by_weekday.values, color="tab:red")
axes[1, 1].set_title("Orders per weekday")
fig.suptitle("Sales dashboard - Jul to Dec 2026", fontsize=14)
fig.tight_layout()
fig.savefig(CHARTS / "5_dashboard.png", dpi=100)
plt.close(fig)
print("saved charts/5_dashboard.png")


print("\n=== 23. Plotting directly from pandas ===")
ax = pivot.plot(kind="bar", stacked=True, figsize=(8, 4), title="Revenue by region and category")
ax.set_ylabel("Revenue")
ax.figure.tight_layout()
ax.figure.savefig(CHARTS / "6_pandas_stacked_bar.png", dpi=100)
plt.close(ax.figure)
print("saved charts/6_pandas_stacked_bar.png")

print(f"\nDone! Open the '{CHARTS.name}' folder to see the 6 charts.")
