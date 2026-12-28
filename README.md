# 04 Al Hana Project

**Al Hana Market · Retail sales and profitability · Q1 2026**

[Power BI dashboard](Project%20Analysis/power%20bi/Al%20Hana%20Final%20Report.pbix) · [Arabic management report](Project%20Analysis/reports/al_hana_market_report.pdf) · [Cleaned data](Project%20Analysis/data/processed)

Which categories drive sales, and which promotions leave the store with a profit? This case study uses training data covering 71,116 sales lines across 80 products at Al Hana Market in Egypt from January through March 2026.

| Sales | Recorded profit | Profit margin | Transactions | Average basket |
| ---: | ---: | ---: | ---: | ---: |
| EGP 7,140,538.95 | EGP 1,200,231.89 | 16.81% | 13,363 | EGP 534.35 |

## Where sales and profit diverge

![Sales and profit margins for the six highest-selling categories](Project%20Analysis/categories.png)

Staples generated the most revenue, yet dairy earned nearly three times as much profit (EGP 193,177 versus EGP 64,867). Two promotions deserve a closer look.

| Promotion | Sales lines | Lines with a loss | Total recorded profit |
| --- | ---: | ---: | ---: |
| Beverages at 25% off | 2,189 | 2,189 | −EGP 5,168.55 |
| Staples at 10% off | 7,104 | 1,128 | EGP 0.43 |

The Arabic report lists 1,128 lines for the staples offer. In the cleaned CSV, that count matches the lines with **negative** profit. The EGP 0.43 total covers all 7,104 qualifying lines.

**Recommended test** — Verify product costs and discount calculations, then trial a smaller beverage discount on comparable products. Track total basket profit alongside units sold to see whether additional purchases offset the loss on discounted items.

## Explore the dashboard

Open the PBIX in Power BI Desktop. Start with **Executive Overview** for store performance and use **Products Performance** to compare products and categories. The PDF summarizes the findings and recommendations in Arabic. Before refreshing, check the source paths in Power Query and point them to the corresponding local files.

## Reproduce the numbers

From the repository root, run the following commands with Python 3 installed.

~~~bash
python -m pip install pandas matplotlib
python analysis.py
~~~

[analysis.py](analysis.py) checks product keys, prints the headline metrics and promotion counts, and regenerates the chart.

- [Sales](Project%20Analysis/data/processed/sales_clean.csv) contains one row per sales line. Count distinct `transaction_id` values for transactions.
- [Products](Project%20Analysis/data/processed/products_clean.csv) contains one row per `product_id`, with Arabic product names, brands, placement, pricing and base cost.
- [Excel workbook](Project%20Analysis/data/processed/alhana_cleaned_data.xlsx) contains the cleaned sales and product sheets.
- [Original training workbook](Project%20Analysis/data/raw/El%20Hana%20Data%20Set.xlsx) includes the source sales and product tables plus a data dictionary.

Margin equals total recorded line profit divided by total sales. Average basket equals total sales divided by distinct transactions. Profit uses the supplied `line_profit_egp` field.
