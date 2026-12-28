# 04 Al Hana Project

**Retail sales and promotion profitability · Power BI, Python and Excel**

Al Hana Market is a supermarket sales case study covering January–March 2026. It explores a practical pricing question. Which promotions generate sales while preserving profit?

[View the Python analysis](analysis.py) · [Input requirements](#input-files) · [Run locally](#run-locally)

## Business questions

- Which product categories lead in sales, and how do their profit margins compare?
- How much does a customer spend per transaction on average?
- How many discounted sales lines record a loss, and what is the combined profit across the entire offer?

## Analytical approach

The analysis checks that each product has a unique catalog entry and that every sales line maps to a known product. It then calculates store performance, examines beverage and staple grocery offers, and plots sales alongside profit margin for the six highest-selling categories.

| Metric | Calculation |
| --- | --- |
| Sales | Sum of line totals in EGP |
| Recorded profit | Sum of line profits in EGP |
| Profit margin | Total recorded profit divided by sales |
| Transactions | Distinct transaction IDs |
| Average basket | Sales divided by transactions |
| Loss-making lines | Count of lines with negative recorded profit |

A single basket can contain several products. Counting distinct transactions keeps the basket average accurate. For each offer, the script separates the number of loss-making lines from the total number of discounted lines.

## Input files

Place two UTF-8 CSV files in `Project Analysis/data/processed/`.

| File | Required fields |
| --- | --- |
| `sales_clean.csv` | `transaction_id`, `date`, `product_id`, `category_ar`, `discount_pct`, `line_total_egp`, `line_profit_egp` |
| `products_clean.csv` | One unique `product_id` per product |

Use day/month/year dates, decimal discount fractions and Arabic category names matching the mapping in the script.

## Run locally

With Python 3 installed, run these commands from the repository root.

~~~bash
python -m pip install pandas matplotlib
python analysis.py
~~~

The script prints the key metrics and promotion breakdowns, then saves the comparison chart to `Project Analysis/categories.png`.

## Dashboard and report

The Power BI dashboard has two views. **Executive Overview** tracks store performance, while **Products Performance** compares products and categories. An Arabic management report covers discount profitability and recommended pricing tests.

The public repository contains the analysis code and documentation. Transaction data, workbooks, dashboard, report and generated chart are kept offline.
