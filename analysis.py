import pandas as pd

DATA_PATH = "data/swiggy_data_clean.csv"

df = pd.read_csv(DATA_PATH, parse_dates=["order_date"])

print("\n=== SWIGGY DATASET OVERVIEW ===")
print(f"Rows: {len(df):,}")
print(f"Columns: {df.shape[1]:,}")
print(f"Date range: {df['order_date'].min().date()} to {df['order_date'].max().date()}")

print("\n=== MISSING VALUES ===")
print(df.isna().sum().sort_values(ascending=False))

print("\n=== KEY KPIs ===")
print(f"Average Rating: {df['rating'].mean():.2f}")
print(f"Total Rating Count: {df['rating_count'].sum():,.0f}")
print(f"Total Price (INR): ₹{df['price_inr'].sum():,.2f}")
print(f"Average Price / AOV (INR): ₹{df['price_inr'].mean():,.2f}")
print(f"Unique States: {df['state'].nunique():,}")
print(f"Unique Cities: {df['city'].nunique():,}")
print(f"Unique Restaurants: {df['restaurant_name'].nunique():,}")
print(f"Unique Dishes: {df['dish_name'].nunique():,}")

print("\n=== TOP STATES BY TOTAL PRICE ===")
print(
    df.groupby("state", dropna=False)["price_inr"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\n=== TOP CITIES BY TOTAL PRICE ===")
print(
    df.groupby("city", dropna=False)["price_inr"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

print("\n=== TOP DISHES BY AVERAGE PRICE ===")
print(
    df.groupby("dish_name")["price_inr"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

print("\n=== FOOD TYPE SUMMARY ===")
print(
    df.groupby("food_type")
      .agg(
          records=("dish_name", "size"),
          avg_price_inr=("price_inr", "mean"),
          avg_rating=("rating", "mean")
      )
      .sort_values("records", ascending=False)
)
