# Data Dictionary – Swiggy Data

| Column | Description | Data Type |
|---|---|---|
| State | Indian state associated with the record | Text |
| City | City associated with the record | Text |
| Order Date | Date associated with the record | Date |
| Day | Day-of-week label | Text |
| WEEK | Week number | Integer |
| Quarter | Quarter label such as Q1, Q2 | Text |
| Restaurant Name | Restaurant / food outlet name | Text |
| Location | Restaurant location / locality | Text |
| Category | Dish/menu category | Text |
| Dish Name | Name of the dish | Text |
| Food Type | Food classification such as Veg / Non-Veg | Text |
| Price (INR) | Price value in Indian Rupees | Numeric |
| Rating | Restaurant/dish rating | Numeric |
| Rating Count | Number of ratings associated with the record | Numeric |

## Important Interpretation

The dataset appears to be a restaurant/menu-level dataset with order-date and rating-related fields. Therefore, metrics such as total price should **not** automatically be interpreted as total customer revenue unless the source data explicitly defines each row as a completed order.

## Derived / Dashboard Metrics

- **Average Rating:** Mean of the `Rating` field.
- **Total Rating Count:** Sum of `Rating Count`.
- **Average Price / AOV:** Mean of `Price (INR)` in the supplied workbook.
- **Restaurant Count:** Number of unique restaurant names.
- **Dish Count:** Number of unique dish names.
