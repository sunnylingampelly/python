"""
Day 28 - Exercises: NumPy, Pandas, Matplotlib
Write your code inside each function (replace `pass`).
Run:  python exercises.py
Needs:  pip install numpy pandas matplotlib
The file runs without errors even before you solve anything (results show None).
Data: sales_data.csv in this folder. Solutions: solutions.py

Columns of sales_data.csv:
    order_id, date, region, product, category, units, unit_price, discount, salesperson, rating
    (units has 2 missing values, rating has 23 missing values)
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
    matplotlib.use("Agg")           # save charts to files, no windows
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


# ---------------------------------------------------------------------------
# Exercise 1 (Easy, NumPy) - Celsius to Fahrenheit without a loop
# F = C * 9/5 + 32, rounded to 1 decimal.
#   to_fahrenheit(np.array([-5, 0, 12.5, 30, 37]))
#   Expected: [23.  32.  54.5 86.  98.6]
# ---------------------------------------------------------------------------
def to_fahrenheit(celsius):
    pass


# ---------------------------------------------------------------------------
# Exercise 2 (Easy, NumPy) - Score statistics
# Return {"mean": float, "max": int, "min": int, "passed": int}
# where passed = how many scores are >= 70. Use a boolean mask.
#   score_stats(np.array([55, 78, 92, 61, 70, 88, 45, 99]))
#   Expected: {'mean': 73.5, 'max': 99, 'min': 45, 'passed': 5}
# ---------------------------------------------------------------------------
def score_stats(scores) -> dict:
    pass


# ---------------------------------------------------------------------------
# Exercise 3 (Medium, NumPy) - Min-max normalise every column
# For each column: (value - column_min) / (column_max - column_min)
# Use axis=0 and broadcasting, no loops.
#   normalize_columns(np.array([[1, 200, 10], [3, 400, 30], [5, 300, 20]]))
#   Expected:
#   [[0.  0.  0. ]
#    [0.5 1.  1. ]
#    [1.  0.5 0.5]]
# ---------------------------------------------------------------------------
def normalize_columns(m):
    pass


# ---------------------------------------------------------------------------
# Exercise 4 (Easy, Pandas) - Load the data
# Read sales_data.csv (DATA_FILE) with the "date" column parsed as dates.
#   load_sales().shape -> (90, 10)
# ---------------------------------------------------------------------------
def load_sales():
    pass


# ---------------------------------------------------------------------------
# Exercise 5 (Easy, Pandas) - Orders per region
# Return a dict {region: number_of_orders} sorted by region name.
#   Expected: {'East': 24, 'North': 28, 'South': 19, 'West': 19}
# ---------------------------------------------------------------------------
def orders_per_region(df) -> dict:
    pass


# ---------------------------------------------------------------------------
# Exercise 6 (Medium, Pandas) - Clean and add revenue
# Return a NEW DataFrame (use df.copy()) where:
#   - missing units are filled with 0 and the column is int
#   - a new column revenue = units * unit_price * (1 - discount)
#   Total revenue (rounded): 67274.27
# ---------------------------------------------------------------------------
def add_revenue(df):
    pass


# ---------------------------------------------------------------------------
# Exercise 7 (Medium, Pandas) - Top products
# Return the n products with the highest total revenue as a list of
# (product, revenue rounded to 2) tuples, biggest first.
#   top_products(df, 3)
#   Expected: [('Laptop', 21992.5), ('Backpack', 15526.5), ('Monitor', 11349.0)]
# ---------------------------------------------------------------------------
def top_products(df, n: int = 3) -> list:
    pass


# ---------------------------------------------------------------------------
# Exercise 8 (Medium, Pandas) - Monthly summary
# Return a DataFrame with index "month" ("YYYY-MM") and columns
# orders (count), units (sum), revenue (sum, rounded to 2).
#   Expected:
#            orders  units   revenue
#   month
#   2026-07      15    230   9249.30
#   2026-08      16    133  12823.42
#   2026-09      12     72  10335.24
#   2026-10      21    187  13168.04
#   2026-11      13    258   9916.86
#   2026-12      13    203  11781.40
# ---------------------------------------------------------------------------
def monthly_summary(df):
    pass


# ---------------------------------------------------------------------------
# Exercise 9 (Medium, Pandas) - Best salesperson in each region
# Return {region: salesperson_with_highest_revenue}, regions sorted A-Z.
#   Expected: {'East': 'Chen', 'North': 'Alice', 'South': 'Lena', 'West': 'Sara'}
# Hint: groupby(["region", "salesperson"]) and idxmax.
# ---------------------------------------------------------------------------
def best_salesperson_per_region(df) -> dict:
    pass


# ---------------------------------------------------------------------------
# Exercise 10 (Medium, Pandas) - Missing ratings
# a) Make a dict {column: number_of_missing_values} for columns that have any.
# b) Fill each missing rating with the MEAN rating of its CATEGORY
#    (hint: groupby("category")["rating"].transform("mean")).
# Return (report_dict, overall mean rating after filling, rounded to 2).
# Use the DataFrame from exercise 6 (units already filled):
#   Expected: ({'rating': 23}, 3.88)
# ---------------------------------------------------------------------------
def fill_ratings(df) -> tuple:
    pass


# ---------------------------------------------------------------------------
# Exercise 11 (Hard, Matplotlib) - Two charts in one figure
# Create a figure with 2 subplots side by side:
#   left:  bar chart of revenue per category (biggest first), with a title
#   right: line chart of units sold per month, with title and axis labels
# Save it as charts/exercise_11.png (create the folder) and return the Path.
#   Expected: 'exercise_11.png'   (and the file exists)
# ---------------------------------------------------------------------------
def save_two_charts(df):
    pass


# ---------------------------------------------------------------------------
# Exercise 12 (Hard, mini-challenge) - Management report
# Return a dict with:
#   "total_revenue":    total revenue (rounded 2)
#   "avg_order_value":  total revenue / number of orders (rounded 2)
#   "best_month":       "YYYY-MM" with the highest revenue
#   "happiest_region":  region with the highest average rating
#   "pct_discounted":   % of orders with discount > 0 (rounded 1)
#   "category_revenue": {category: revenue rounded 2}, biggest first
# Also save the category revenue to output/category_report.csv.
#   Expected:
#   {'total_revenue': 67274.27, 'avg_order_value': 747.49, 'best_month': '2026-10',
#    'happiest_region': 'East', 'pct_discounted': 41.1,
#    'category_revenue': {'Electronics': 35645.5, 'Accessories': 15526.5,
#                         'Furniture': 12410.0, 'Office': 3692.27}}
# ---------------------------------------------------------------------------
def sales_report(df) -> dict:
    pass


# ---------------------------------------------------------------------------
# Test runner - do not change.
# ---------------------------------------------------------------------------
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
    if df is None:   # not solved yet -> use a simple version so the other exercises can run
        df = pd.read_csv(DATA_FILE, parse_dates=["date"])
    show("Ex4 shape", lambda: None if load_sales() is None else load_sales().shape)
    show("Ex5 ", orders_per_region, df)
    df2 = add_revenue(df)
    if df2 is None or "revenue" not in df2:
        print("Ex6 total: None   (later exercises need exercise 6 - they will show None or an error)")
        df2 = df.copy()
    else:
        show("Ex6 total", lambda: round(float(df2["revenue"].sum()), 2))
    show("Ex7 ", top_products, df2, 3)
    show("Ex8 ", monthly_summary, df2)
    show("Ex9 ", best_salesperson_per_region, df2)
    show("Ex10", fill_ratings, df2)
    show("Ex11", lambda: (lambda p: p.name if p else None)(save_two_charts(df2)))
    show("Ex12", sales_report, df2)
