"""
Day 28 - Solutions: NumPy, Pandas, Matplotlib
Run:  python solutions.py
Needs:  pip install numpy pandas matplotlib
Try the exercises yourself first!
"""

import sys
from pathlib import Path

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
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    MISSING.append("matplotlib")

if MISSING:
    print("Missing libraries:", ", ".join(MISSING))
    print("Install them with:  pip install numpy pandas matplotlib")
    sys.exit(0)

HERE = Path(__file__).parent
DATA_FILE = HERE / "sales_data.csv"
CHARTS = HERE / "charts"
pd.set_option("display.width", 120)


# Exercise 1 - vectorized formula on the whole array.
def to_fahrenheit(celsius: "np.ndarray") -> "np.ndarray":
    return (celsius * 9 / 5 + 32).round(1)


# Exercise 2 - aggregates + boolean mask; .sum() of booleans counts the True values.
def score_stats(scores: "np.ndarray") -> dict:
    return {
        "mean": float(scores.mean()),
        "max": int(scores.max()),
        "min": int(scores.min()),
        "passed": int((scores >= 70).sum()),
    }


# Exercise 3 - axis=0 gives one min/max per column; broadcasting does the rest.
def normalize_columns(m: "np.ndarray") -> "np.ndarray":
    col_min = m.min(axis=0)
    col_max = m.max(axis=0)
    return (m - col_min) / (col_max - col_min)


# Exercise 4 - parse_dates makes the date column real datetimes.
def load_sales() -> "pd.DataFrame":
    return pd.read_csv(DATA_FILE, parse_dates=["date"])


# Exercise 5 - value_counts, then sort by the index (region name).
def orders_per_region(df: "pd.DataFrame") -> dict:
    return df["region"].value_counts().sort_index().to_dict()


# Exercise 6 - fill, convert, then a vectorized new column. Work on a copy.
def add_revenue(df: "pd.DataFrame") -> "pd.DataFrame":
    df = df.copy()
    df["units"] = df["units"].fillna(0).astype(int)
    df["revenue"] = df["units"] * df["unit_price"] * (1 - df["discount"])
    return df


# Exercise 7 - groupby + sum + nlargest, then convert to a list of tuples.
def top_products(df: "pd.DataFrame", n: int = 3) -> list[tuple[str, float]]:
    totals = df.groupby("product")["revenue"].sum().nlargest(n).round(2)
    return list(totals.items())


# Exercise 8 - named aggregation, one row per month.
def monthly_summary(df: "pd.DataFrame") -> "pd.DataFrame":
    df = df.assign(month=df["date"].dt.strftime("%Y-%m"))
    return df.groupby("month").agg(
        orders=("order_id", "count"),
        units=("units", "sum"),
        revenue=("revenue", "sum"),
    ).round(2)


# Exercise 9 - group by TWO columns, then idxmax per region.
def best_salesperson_per_region(df: "pd.DataFrame") -> dict:
    totals = df.groupby(["region", "salesperson"])["revenue"].sum()
    best = {}
    for region in sorted(df["region"].unique()):
        best[region] = totals.loc[region].idxmax()   # idxmax -> the salesperson label
    return best


# Exercise 10 - isna().sum(), then groupby().transform("mean") gives a value for EVERY row.
def fill_ratings(df: "pd.DataFrame") -> tuple[dict, float]:
    missing = df.isna().sum()
    report = {col: int(n) for col, n in missing.items() if n > 0}
    df = df.copy()
    category_mean = df.groupby("category")["rating"].transform("mean")
    df["rating"] = df["rating"].fillna(category_mean)
    return report, round(float(df["rating"].mean()), 2)


# Exercise 11 - one figure, two Axes side by side.
def save_two_charts(df: "pd.DataFrame") -> Path:
    CHARTS.mkdir(exist_ok=True)
    by_cat = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    units_month = df.groupby(df["date"].dt.strftime("%Y-%m"))["units"].sum()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    ax1.bar(by_cat.index, by_cat.values, color="tab:blue")
    ax1.set_title("Revenue by category")
    ax1.set_ylabel("Revenue")
    ax2.plot(units_month.index, units_month.values, marker="o", color="tab:orange")
    ax2.set_title("Units sold per month")
    ax2.set_xlabel("Month")
    ax2.set_ylabel("Units")
    ax2.grid(alpha=0.3)
    fig.tight_layout()
    path = CHARTS / "exercise_11.png"
    fig.savefig(path, dpi=100)
    plt.close(fig)
    return path


# Exercise 12 - combine everything into one small report.
def sales_report(df: "pd.DataFrame") -> dict:
    total = df["revenue"].sum()
    monthly = df.groupby(df["date"].dt.strftime("%Y-%m"))["revenue"].sum()
    rating_by_region = df.groupby("region")["rating"].mean()   # NaN skipped
    category_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False).round(2)

    out_dir = HERE / "output"
    out_dir.mkdir(exist_ok=True)
    category_revenue.to_csv(out_dir / "category_report.csv", header=["revenue"])

    return {
        "total_revenue": round(float(total), 2),
        "avg_order_value": round(float(total / len(df)), 2),
        "best_month": monthly.idxmax(),
        "happiest_region": rating_by_region.idxmax(),
        "pct_discounted": round(float((df["discount"] > 0).mean() * 100), 1),
        "category_revenue": category_revenue.to_dict(),
    }


def show(label, func, *args):
    try:
        result = func(*args)
        if isinstance(result, (pd.DataFrame, pd.Series)):
            print(f"{label}:\n{result}")
        else:
            print(f"{label}: {result!r}")
    except Exception as e:
        print(f"{label}: ERROR -> {type(e).__name__}: {e}")


if __name__ == "__main__":
    show("Ex1 ", to_fahrenheit, np.array([-5, 0, 12.5, 30, 37]))
    show("Ex2 ", score_stats, np.array([55, 78, 92, 61, 70, 88, 45, 99]))
    show("Ex3 ", normalize_columns, np.array([[1, 200, 10], [3, 400, 30], [5, 300, 20]]))

    df = load_sales()
    show("Ex4 shape", lambda: None if df is None else df.shape)
    show("Ex5 ", orders_per_region, df)
    df2 = add_revenue(df)
    show("Ex6 total", lambda: round(float(df2["revenue"].sum()), 2))
    show("Ex7 ", top_products, df2, 3)
    show("Ex8 ", monthly_summary, df2)
    show("Ex9 ", best_salesperson_per_region, df2)
    show("Ex10", fill_ratings, df2)
    show("Ex11", lambda: save_two_charts(df2).name)
    show("Ex12", sales_report, df2)
