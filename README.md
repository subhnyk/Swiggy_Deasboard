# Swiggy Food Delivery Dashboard – Excel Analytics Project

An interactive **Swiggy food-delivery analytics dashboard** built in Microsoft Excel using a dataset of restaurant, dish, pricing, rating, location, and order-date information.

## Project Overview

The goal of this project is to analyze Swiggy food-delivery data and turn raw transactional/menu-level data into actionable business insights.

### Business Questions

- Which states and cities contribute the most business?
- Which restaurants and dishes have the highest prices / demand-related indicators?
- How does pricing vary by category and food type?
- How do ratings and rating counts vary across restaurants and dishes?
- How does the business perform across months, weeks, days, and quarters?
- What is the average order value (AOV)?
- Which locations and food categories should receive more attention?

## Key Dataset Information

| Metric | Value |
|---|---:|
| Records | 197,430 |
| Columns | 14 |
| States | 28 |
| Cities | 28 |
| Restaurants | 993 |
| Dishes | 59,064 |
| Average Rating | 4.34 |
| Total Rating Count | 5,591,574 |
| Total Price (INR) | ₹53,012,505.77 |
| Average Price / AOV (INR) | ₹268.51 |
| Date Range | 2025-01-01 to 2025-08-31 |

> **Note:** `Price (INR)` represents the price field available in the supplied dataset. It should not automatically be interpreted as actual Swiggy GMV or customer order revenue unless the dataset definition confirms that interpretation.

## Dashboard

The main dashboard is available in:

**`Swiggy_Dashboard.xlsx`**

The workbook contains:
- `Swiggy Data` – source dataset
- `analysis` – KPI / analytical calculations
- `Sheet3` – monthly analysis
- `Deshboard` – dashboard worksheet area

Open the Excel file in Microsoft Excel to interact with the dashboard, pivot tables, slicers, and charts included in the workbook.

## Dataset Columns

See [`docs/data_dictionary.md`](docs/data_dictionary.md) for the complete data dictionary.

## Repository Structure

```text
Swiggy_Food_Delivery_Dashboard_GitHub/
│
├── Swiggy_Dashboard.xlsx
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── data/
│   └── swiggy_data_clean.csv
│
├── scripts/
│   └── analysis.py
│
└── docs/
    └── data_dictionary.md
```

## Tools & Technologies

- **Microsoft Excel**
- Pivot Tables
- Pivot Charts
- Slicers / Interactive Filters
- Excel formulas
- Python (optional validation / exploratory analysis)
- Git & GitHub

## Python Validation

The optional Python script in `scripts/analysis.py` performs basic validation and KPI calculations on the clean CSV.

Run:

```bash
pip install -r requirements.txt
python scripts/analysis.py
```

## Important Data Notes

- The workbook includes Excel-specific dashboard functionality that may not render identically in non-Microsoft spreadsheet applications.
- The clean CSV is provided for reproducibility and programmatic analysis.
- The dashboard's metrics should be interpreted according to the meaning of the original dataset fields.
- No claim is made that the supplied `Price (INR)` field equals actual order revenue.

## Suggested GitHub Project Title

**Swiggy Food Delivery Analytics Dashboard | Excel**

## Future Enhancements

- Build the same dashboard in Power BI.
- Add SQL-based business analysis.
- Add restaurant-level ranking and segmentation.
- Add time-series trend analysis.
- Add customer/order-level data if available.
- Add predictive modeling for demand or order value.
