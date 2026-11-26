# Sample output: first 4 cells

This file shows the first 4 cells that `lab-notebook-builder` produces for this request:

> "Build a 60-minute Colab lab on linear regression with scikit-learn for freshers. Use a synthetic house-price dataset."

Output file: `lab-linear-regression.ipynb`. The full notebook continues with Steps 1-4, "Try it yourself" and the wrap-up. They are not shown here.

---

## Cell 1 [Markdown]

```markdown
# Lab: Predicting House Prices with Linear Regression

**Level:** Freshers · **Duration:** 60 minutes · **Environment:** Google Colab

In this lab you build a model that predicts the price of a house (in ₹) from its size, number of bedrooms, age and distance from the city centre. All data is synthetic and is generated inside this notebook.

## Objectives

By the end of this lab you can:

1. Generate a synthetic dataset and confirm it has the expected shape and value ranges.
2. Split data into training and test sets with `train_test_split`.
3. Train a `LinearRegression` model and read its coefficients in ₹.
4. Evaluate the model with MAE and R², and explain what each number means.
5. Change one input setting and describe how it affects model accuracy.

## Time plan

| Section | Time |
|---|---|
| Setup | 5 min |
| Create the dataset | 5 min |
| Step 1: Explore the data | 10 min |
| Step 2: Split into train and test | 5 min |
| Step 3: Train the model | 10 min |
| Step 4: Evaluate the model | 10 min |
| Try it yourself | 10 min |
| Wrap-up | 5 min |
| **Total** | **60 min** |

**How to run a cell:** click inside it and press `Shift + Enter`. Run the cells in order from top to bottom.
```

---

## Cell 2 [Code] — Setup

```python
# Install pinned versions so everyone gets the same results.
# If Colab shows a "Restart session" button after this cell, click it,
# then run this cell again.
%pip install -q numpy==2.0.2 pandas==2.2.2 scikit-learn==1.6.1 matplotlib==3.10.0

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Fixed seed: the same "random" data is generated every time you run the notebook.
SEED = 42  # CHANGE ME: random seed; try any whole number from 0 to 9999 to get a different dataset
np.random.seed(SEED)
rng = np.random.default_rng(SEED)

print("numpy       ", np.__version__)
print("pandas      ", pd.__version__)
print("scikit-learn", sklearn.__version__)
print("✅ Setup complete")
```

---

## Cell 3 [Code] — Create the dataset

```python
# ---- Settings you can change ----
N_HOUSES = 500             # CHANGE ME: number of houses to generate; try 100 to 5000
PRICE_PER_SQFT = 6_000     # CHANGE ME: ₹ added per square foot; try 3,000 to 15,000
NOISE_INR = 5_00_000       # CHANGE ME: random variation in price (₹); try 0 to 15,00,000
MIN_PRICE_INR = 10_00_000  # lowest allowed price (₹10 lakh); keeps every price realistic

# ---- Features (inputs) ----
area_sqft = rng.integers(500, 2_501, size=N_HOUSES)         # 500 to 2,500 sq ft
bedrooms = rng.integers(1, 5, size=N_HOUSES)                # 1 to 4 bedrooms
age_years = rng.integers(0, 31, size=N_HOUSES)              # 0 to 30 years old
distance_km = rng.uniform(1, 25, size=N_HOUSES).round(1)    # 1 to 25 km from city centre

# ---- Target (what we predict): price in ₹ ----
price_inr = (
    20_00_000                      # base price: ₹20 lakh
    + PRICE_PER_SQFT * area_sqft   # bigger house, higher price
    + 5_00_000 * bedrooms          # each bedroom adds ₹5 lakh
    - 50_000 * age_years           # each year of age removes ₹50,000
    - 1_00_000 * distance_km       # each km from the centre removes ₹1 lakh
    + rng.normal(0, NOISE_INR, size=N_HOUSES)  # real prices are never exact
)
price_inr = np.maximum(price_inr, MIN_PRICE_INR).round(-3).astype(int)  # whole ₹, nearest ₹1,000

houses = pd.DataFrame({
    "area_sqft": area_sqft,
    "bedrooms": bedrooms,
    "age_years": age_years,
    "distance_km": distance_km,
    "price_inr": price_inr,
})

print("Rows, columns:", houses.shape)
houses.head()
```

---

## Cell 4 [Code] — Check the dataset

```python
# These checks confirm the dataset was created correctly.
# If an assert fails, re-run the setup cell and the dataset cell, then run this cell again.

expected_columns = ["area_sqft", "bedrooms", "age_years", "distance_km", "price_inr"]

assert list(houses.columns) == expected_columns, f"Columns should be {expected_columns}"
assert len(houses) == N_HOUSES, f"Expected {N_HOUSES} rows, found {len(houses)}"
assert houses.isna().sum().sum() == 0, "The dataset should have no missing values"
assert houses["area_sqft"].between(500, 2_500).all(), "area_sqft should be 500 to 2,500"
assert houses["bedrooms"].between(1, 4).all(), "bedrooms should be 1 to 4"
assert (houses["price_inr"] >= MIN_PRICE_INR).all(), "Every price should be at least ₹10 lakh"

lakh = 1_00_000
print(f"Cheapest house:  ₹{houses['price_inr'].min() / lakh:,.1f} lakh")
print(f"Average house:   ₹{houses['price_inr'].mean() / lakh:,.1f} lakh")
print(f"Most expensive:  ₹{houses['price_inr'].max() / lakh:,.1f} lakh")
print("✅ Data check passed")
```
