# Day 28 — Data Analysis: NumPy, Pandas, Matplotlib

**Date:** Monday 28 Dec 2026 · **Time:** ~3 hours

## 🎯 Today's goals
- Install and import the "data science trio": **NumPy**, **Pandas**, **Matplotlib**
- NumPy: create arrays, understand `shape` and `dtype`, use **vectorized** operations and **broadcasting**,
  index and filter, use aggregate functions and random numbers
- Pandas: `Series` and `DataFrame`, `read_csv`, `head` / `info` / `describe`, selecting, filtering, sorting,
  new columns, `groupby` / `agg`, missing values, `merge`, `value_counts`, `to_csv`
- Matplotlib: line, bar, scatter and histogram charts, labels and titles, subplots, `savefig`
- Analyse a real-looking dataset: `sales_data.csv` (90 orders, July–December 2026)

---

## 0. Installing the libraries

These are **third-party** libraries (not part of the standard library). In your terminal (ideally inside a virtual
environment, Day 15):

```
pip install numpy pandas matplotlib
```

Check:

```python
import numpy as np, pandas as pd, matplotlib
print(np.__version__, pd.__version__, matplotlib.__version__)
```

The short names `np`, `pd`, `plt` are a **convention** — everybody uses them, so you should too.

> **Why these libraries?** Python lists are flexible but slow for millions of numbers. NumPy stores numbers in
> compact blocks of memory and does the math in fast C code. Pandas builds **tables** on top of NumPy.
> Matplotlib draws **charts**. Together they are like Excel — but programmable, repeatable and much more powerful.

---

## Part 1 — NumPy

### 1.1 Arrays

A NumPy **array** (`ndarray`) is like a list, but **all items have the same type** and math works on the whole array.

```python
import numpy as np

a = np.array([1, 2, 3, 4])
a                    # array([1, 2, 3, 4])
a.dtype              # dtype('int64')
a.shape              # (4,)        -> 1 dimension, 4 items
a.ndim               # 1

m = np.array([[1, 2, 3],
              [4, 5, 6]])
m.shape              # (2, 3)      -> 2 rows, 3 columns
m.size               # 6           -> total items
```

**Ways to create arrays:**

```python
np.zeros(3)              # array([0., 0., 0.])
np.ones((2, 2))          # 2x2 of 1.0
np.arange(0, 10, 2)      # array([0, 2, 4, 6, 8])         like range()
np.linspace(0, 1, 5)     # array([0.  , 0.25, 0.5 , 0.75, 1.  ])  5 evenly spaced numbers
np.arange(6).reshape(2, 3)
# array([[0, 1, 2],
#        [3, 4, 5]])
```

### 1.2 Vectorized operations

"Vectorized" = the operation is applied to **every item at once** — no loop needed.

```python
prices = np.array([10.0, 20.0, 30.0])
prices * 1.2           # array([12., 24., 36.])
prices + prices        # array([20., 40., 60.])
prices ** 2            # array([100., 400., 900.])
np.sqrt(prices)        # array([3.16227766, 4.47213595, 5.47722558])
prices > 15            # array([False,  True,  True])
```

With a list you would need `[p * 1.2 for p in prices]`. And `[1, 2] * 2` on a list gives `[1, 2, 1, 2]`! — very different.

### 1.3 Broadcasting

**Broadcasting** = NumPy "stretches" a smaller array to match a bigger one.

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])
m + 10                       # the number 10 is stretched to every cell
# array([[11, 12, 13],
#        [14, 15, 16]])
m * np.array([1, 10, 100])   # the row is applied to every row
# array([[  1,  20, 300],
#        [  4,  50, 600]])
```

Rule (simple version): shapes are compared from the right; each dimension must be **equal** or **1**.

### 1.4 Indexing, slicing and boolean filtering

```python
a = np.array([10, 20, 30, 40, 50])
a[0], a[-1]          # (10, 50)
a[1:4]               # array([20, 30, 40])

m = np.arange(1, 10).reshape(3, 3)
# [[1 2 3]
#  [4 5 6]
#  [7 8 9]]
m[1, 2]              # 6          row 1, column 2
m[:, 0]              # array([1, 4, 7])   all rows, column 0
m[0, :]              # array([1, 2, 3])   row 0

a[a > 25]            # array([30, 40, 50])   boolean mask = filter!
a[(a > 15) & (a < 45)]   # array([20, 30, 40])  use & | ~ with brackets, not and/or
```

### 1.5 Aggregate functions

```python
a = np.array([4, 8, 15, 16, 23, 42])
a.sum(), a.mean(), a.min(), a.max()   # (108, 18.0, 4, 42)
a.std()                                # 12.315...  standard deviation
np.median(a)                           # 15.5
a.argmax()                             # 5   -> index of the max value
np.cumsum(a)                           # array([  4,  12,  27,  43,  66, 108])

m = np.array([[1, 2], [3, 4]])
m.sum(axis=0)     # array([4, 6])   down the columns
m.sum(axis=1)     # array([3, 7])   across the rows
```

> **axis=0** = "go down" (one result per column). **axis=1** = "go across" (one result per row).

### 1.6 Random numbers

```python
rng = np.random.default_rng(seed=42)    # seed -> same numbers every run (reproducible)
rng.integers(1, 7, size=5)              # 5 dice rolls, e.g. array([1, 5, 4, 3, 3])
rng.random(3)                           # 3 floats between 0 and 1
rng.normal(loc=170, scale=10, size=4)   # 4 heights from a normal distribution
rng.choice(["a", "b", "c"], size=2)     # random picks
```

---

## Part 2 — Pandas

### 2.1 Series and DataFrame

- A **Series** = one column with an **index** (labels).
- A **DataFrame** = a table: many Series sharing the same index. Think "Excel sheet in Python".

```python
import pandas as pd

s = pd.Series([3, 5, 2], index=["apples", "pears", "kiwis"])
s["pears"]            # 5
s.sum()               # 10

df = pd.DataFrame({
    "name": ["Ana", "Ben", "Chen", "Dina"],
    "city": ["Paris", "Berlin", "Paris", "Rome"],
    "age":  [21, 35, 28, 42],
})
print(df)
#    name    city  age
# 0   Ana   Paris   21
# 1   Ben  Berlin   35
# 2  Chen   Paris   28
# 3  Dina    Rome   42
```

The numbers on the left (0, 1, 2, 3) are the **index**.

### 2.2 Reading data and first look

```python
from pathlib import Path
df = pd.read_csv(Path(__file__).parent / "sales_data.csv", parse_dates=["date"])

df.head()          # first 5 rows   (df.head(10) for 10)
df.tail(3)         # last 3 rows
df.shape           # (90, 10)       rows, columns
df.columns         # the column names
df.dtypes          # type of each column
df.info()          # columns, types, non-null counts, memory
df.describe()      # count, mean, std, min, quartiles, max for number columns
```

**Always** start an analysis with `head()`, `info()` and `describe()`. They show you problems early
(wrong types, missing values, strange min/max).

Other readers: `pd.read_excel` (needs `openpyxl`), `pd.read_json`, `pd.read_sql` (with a sqlite3 connection — Day 27!).

### 2.3 Selecting

```python
df["region"]                        # one column -> Series
df[["product", "units"]]            # several columns -> DataFrame (note the double brackets)

df.loc[0]                           # row with index LABEL 0
df.loc[0:4, ["product", "units"]]   # rows 0..4 (inclusive!) and two columns
df.iloc[0]                          # row at POSITION 0
df.iloc[:3, :2]                     # first 3 rows, first 2 columns (end exclusive)
```

| | uses | end of slice |
|---|---|---|
| `.loc[...]` | **labels** (index names, column names) | **included** |
| `.iloc[...]` | **integer positions** | excluded (like Python) |

### 2.4 Filtering

Same idea as NumPy boolean masks:

```python
df[df["units"] > 30]                                   # rows where units > 30
df[(df["region"] == "North") & (df["units"] > 10)]     # AND -> &, with brackets!
df[(df["region"] == "North") | (df["region"] == "South")]   # OR  -> |
df[df["region"].isin(["North", "South"])]              # same, shorter
df[~df["category"].eq("Office")]                       # NOT -> ~
df[df["product"].str.contains("Pen")]                  # text search
df.query("units > 30 and region == 'East'")            # SQL-like string
```

### 2.5 Sorting

```python
df.sort_values("units")                                   # small -> big
df.sort_values("units", ascending=False).head(5)          # top 5
df.sort_values(["region", "units"], ascending=[True, False])
df.nlargest(3, "units")                                   # quick top 3
```

### 2.6 New columns

```python
df["revenue"] = df["units"] * df["unit_price"] * (1 - df["discount"])   # vectorized!
df["month"] = df["date"].dt.strftime("%Y-%m")       # .dt gives date tools
df["weekday"] = df["date"].dt.day_name()
df["size"] = df["units"].apply(lambda u: "big" if u >= 20 else "small")
df["product_upper"] = df["product"].str.upper()     # .str gives string tools
df = df.rename(columns={"unit_price": "price"})
df = df.drop(columns=["product_upper"])
```

Use **vectorized** math whenever possible. `apply` with a Python function is slower (it loops in Python).

### 2.7 groupby and agg — the most important tool

"**Split** the table into groups → **apply** a calculation to each group → **combine** the results."
It is the same as SQL `GROUP BY` (Day 27).

```python
df.groupby("region")["revenue"].sum()
# region
# East     ...
# North    ...
# ...
df.groupby("region")["revenue"].sum().sort_values(ascending=False)

df.groupby("category").agg(
    orders=("order_id", "count"),
    units=("units", "sum"),
    revenue=("revenue", "sum"),
    avg_rating=("rating", "mean"),
)                                       # "named aggregation": new_name=(column, function)

df.groupby(["region", "category"])["revenue"].sum().unstack()   # 2-D table (pivot)
df.pivot_table(index="region", columns="category", values="revenue", aggfunc="sum", fill_value=0)
```

Toy example you can check by hand:

```python
toy = pd.DataFrame({"team": ["A", "B", "A", "B", "A"], "points": [3, 1, 2, 5, 4]})
toy.groupby("team")["points"].sum()
# team
# A    9
# B    6
# Name: points, dtype: int64
toy.groupby("team")["points"].agg(["count", "mean", "max"])
#       count  mean  max
# team
# A         3   3.0    4
# B         2   3.0    5
```

### 2.8 Missing values

Missing data shows as `NaN` ("Not a Number") or `NaT` for dates.

```python
df.isna().sum()                    # number of missing values per column
df["rating"].mean()                # NaN values are SKIPPED by default
df.dropna()                        # remove rows with ANY missing value
df.dropna(subset=["units"])        # remove rows where units is missing
df["rating"] = df["rating"].fillna(df["rating"].mean())    # fill with the average
df["units"] = df["units"].fillna(0).astype(int)            # fill and change type
```

⚠️ Do **not** use `df["col"].fillna(..., inplace=True)` — in modern pandas it may not change `df`.
Always **assign back**: `df["col"] = df["col"].fillna(...)`.

### 2.9 merge (join two tables)

```python
targets = pd.DataFrame({"region": ["North", "South", "East", "West"],
                        "target": [40000, 35000, 45000, 30000]})
by_region = df.groupby("region", as_index=False)["revenue"].sum()
result = by_region.merge(targets, on="region", how="left")   # like SQL LEFT JOIN
result["hit_target"] = result["revenue"] >= result["target"]
```

`how=` can be `"inner"`, `"left"`, `"right"`, `"outer"` — exactly the JOIN types from Day 27.
`pd.concat([df1, df2])` stacks tables on top of each other.

### 2.10 value_counts, unique, nunique

```python
df["region"].value_counts()             # how many rows per region, biggest first
df["region"].value_counts(normalize=True)   # as fractions
df["product"].unique()                  # array of distinct values
df["product"].nunique()                 # how many distinct values
```

### 2.11 Saving

```python
df.to_csv(Path(__file__).parent / "clean_sales.csv", index=False)   # index=False: don't write 0,1,2...
summary.to_csv("summary.csv")                                       # keep the index if it has meaning
df.to_json("sales.json", orient="records", indent=2)
```

---

## Part 3 — Matplotlib

### 3.1 The basic pattern

```python
import matplotlib
matplotlib.use("Agg")            # "Agg" = draw into files, no window (works everywhere, even servers)
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 4))      # a Figure (the page) with one Axes (the chart)
ax.plot([1, 2, 3, 4], [10, 30, 20, 40], marker="o", label="sales")
ax.set_title("Sales per week")
ax.set_xlabel("Week")
ax.set_ylabel("Sales (€)")
ax.legend()
ax.grid(alpha=0.3)
fig.tight_layout()                          # avoid labels being cut off
fig.savefig("charts/sales.png", dpi=120)    # save as an image
plt.close(fig)                              # free memory
```

> In a normal script on your computer you can use `plt.show()` to open a window instead of saving.
> In our files we use `savefig` into a `charts/` folder so the scripts never block.

**Figure vs Axes:** the **Figure** is the whole picture; an **Axes** is one chart inside it (with its x and y axis).

### 3.2 Chart types — which one when?

| Chart | Code | Use it for |
|---|---|---|
| Line | `ax.plot(x, y)` | change over **time** |
| Bar | `ax.bar(names, values)` / `ax.barh(...)` | **compare categories** |
| Scatter | `ax.scatter(x, y)` | **relationship** between two numbers |
| Histogram | `ax.hist(values, bins=10)` | **distribution** of one number |
| Pie | `ax.pie(values, labels=names)` | parts of a whole (use rarely!) |

### 3.3 Subplots

```python
fig, axes = plt.subplots(2, 2, figsize=(10, 8))   # 2 rows x 2 columns of charts
axes[0, 0].plot(x, y)
axes[0, 1].bar(names, values)
axes[1, 0].scatter(a, b)
axes[1, 1].hist(data, bins=15)
fig.suptitle("Sales dashboard")
fig.tight_layout()
fig.savefig("charts/dashboard.png")
```

### 3.4 Plotting straight from pandas

Pandas has a `.plot()` shortcut that uses Matplotlib:

```python
monthly = df.groupby("month")["revenue"].sum()
ax = monthly.plot(kind="bar", title="Revenue per month")   # kind: line, bar, barh, hist, scatter, pie
ax.figure.savefig("charts/monthly.png")
```

---

## ⚠️ Common mistakes

**1. Using `and` / `or` with arrays or columns**
```python
# ❌ ValueError: The truth value of a Series is ambiguous
df[df["units"] > 10 and df["region"] == "North"]
# ✅ use & | ~ and put each condition in brackets
df[(df["units"] > 10) & (df["region"] == "North")]
```

**2. Single brackets for several columns**
```python
# ❌ KeyError
df["product", "units"]
# ✅
df[["product", "units"]]
```

**3. Forgetting to assign back**
```python
# ❌ the result is computed and thrown away
df.sort_values("units")
df.dropna()
# ✅
df = df.sort_values("units")
df = df.dropna()
```

**4. Chained assignment**
```python
# ❌ may not change df (SettingWithCopy / copy-on-write)
df[df["units"] > 50]["discount"] = 0.2
# ✅ use .loc with row condition and column in one step
df.loc[df["units"] > 50, "discount"] = 0.2
```

**5. Looping over rows**
```python
# ❌ slow and long
total = 0
for _, row in df.iterrows():
    total += row["units"] * row["unit_price"]
# ✅ vectorized
total = (df["units"] * df["unit_price"]).sum()
```

**6. Dates read as text** → use `parse_dates=["date"]` in `read_csv` or `pd.to_datetime(df["date"])`,
otherwise `.dt` does not work.

**7. `plt.show()` in a script that should not block** → use `matplotlib.use("Agg")` + `savefig`.

**8. Saving the index by accident** → `df.to_csv("x.csv", index=False)`.

---

## 📋 Cheat sheet

```python
import numpy as np
a = np.array([...]); np.zeros(n); np.ones((r, c)); np.arange(a, b, step); np.linspace(a, b, n)
a.shape a.dtype a.ndim a.reshape(r, c)
a * 2   a + b   a[a > 5]   a[(a > 1) & (a < 9)]   m[row, col]   m[:, 0]
a.sum() a.mean() a.min() a.max() a.std() np.median(a) a.argmax() m.sum(axis=0)
rng = np.random.default_rng(42); rng.integers(1, 7, 5); rng.normal(0, 1, 100)

import pandas as pd
df = pd.read_csv(path, parse_dates=["date"])
df.head() df.info() df.describe() df.shape df.columns df.dtypes
df["c"]  df[["a", "b"]]  df.loc[rows, cols]  df.iloc[i, j]
df[(df.a > 1) & (df.b == "x")]   df[df.c.isin([...])]   df.query("a > 1")
df.sort_values("c", ascending=False)  df.nlargest(5, "c")
df["new"] = df.a * df.b      df.c.dt.month   df.c.str.lower()
df.groupby("k")["v"].sum()   df.groupby("k").agg(total=("v", "sum"), n=("v", "count"))
df.pivot_table(index=, columns=, values=, aggfunc="sum")
df.isna().sum()  df.dropna()  df.c = df.c.fillna(0)
a.merge(b, on="key", how="left")   pd.concat([a, b])
df.c.value_counts()  df.c.unique()  df.c.nunique()
df.to_csv(path, index=False)

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(8, 4))      # or plt.subplots(2, 2)
ax.plot / ax.bar / ax.barh / ax.scatter / ax.hist
ax.set_title() ax.set_xlabel() ax.set_ylabel() ax.legend() ax.grid()
fig.tight_layout(); fig.savefig("charts/x.png", dpi=120); plt.close(fig)
```

---

## 💼 Interview questions

**Q1. Why is NumPy faster than Python lists?**
Arrays store items of one type in a continuous block of memory, and operations run in optimized C code
on the whole array (vectorization) instead of a Python loop over objects.

**Q2. What is broadcasting?**
NumPy's rule for doing math on arrays of different shapes: dimensions of size 1 (or missing) are
"stretched" to match, e.g. adding a row vector to every row of a matrix.

**Q3. What is the difference between `loc` and `iloc`?**
`loc` selects by labels (index and column names, end included); `iloc` selects by integer positions
(end excluded).

**Q4. Series vs DataFrame?**
A Series is one-dimensional (one column with an index). A DataFrame is two-dimensional: a table of
columns (Series) that share the same index.

**Q5. How do you handle missing values in pandas?**
Find them with `isna().sum()`; then drop (`dropna`), fill (`fillna` with 0, mean, median, previous
value…), or keep them, depending on what the missing value means for the analysis.

**Q6. Explain `groupby`.**
Split-apply-combine: split rows into groups by key(s), apply an aggregation (sum, mean, count…) to
each group, and combine the results into a new Series/DataFrame. Like SQL `GROUP BY`.

**Q7. `merge` vs `concat`?**
`merge` joins tables side by side on key columns (like SQL JOIN). `concat` stacks tables along an axis
(usually one under another).

**Q8. Which chart would you use to show a distribution? A trend? A comparison?**
Distribution → histogram (or box plot). Trend over time → line chart. Comparison of categories →
bar chart. Relationship of two variables → scatter plot.

---

## ✅ Checklist before moving on

- [ ] I installed numpy, pandas, matplotlib and can import them as `np`, `pd`, `plt`
- [ ] I can create arrays and explain `shape`, `dtype`, `axis=0` vs `axis=1`
- [ ] I can use vectorized math, broadcasting and boolean masks
- [ ] I can load a CSV and inspect it with `head`, `info`, `describe`
- [ ] I can select with `[]`, `loc`, `iloc` and filter with `&`, `|`, `isin`
- [ ] I can sort, add computed columns and use `.dt` / `.str`
- [ ] I can summarise with `groupby().agg()` and `pivot_table`
- [ ] I can find and handle missing values
- [ ] I can `merge` two DataFrames and save results with `to_csv`
- [ ] I can draw line, bar, scatter and histogram charts with titles and labels
- [ ] I can put several charts in one figure with `subplots` and save it with `savefig`
