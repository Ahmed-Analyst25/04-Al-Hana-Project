<div align="center">

<img src="alhana-hero.gif" width="100%" alt="Al Hana retail profitability: animated grocery basket, EGP 7.14M sales, EGP 1.20M recorded profit and 16.81% recorded margin from the published training-data summary."/>

![Python](https://img.shields.io/badge/Python-Pandas%20%26%20Matplotlib-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-Data%20Preparation-217346?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power%20BI-Retail%20Analytics-F2C811?style=for-the-badge&logo=powerbi&logoColor=171717)

**Beyond sales. Understand the margin.**

Supermarket sales, category economics and promotion profitability · Q1 2026.

[Insights](#01--retail-insight-tour) · [Category and promotion analysis](#02--where-sales-and-profit-diverge) · [Report experience](#03--report-experience) · [Reproduce](#04--reproduce-the-numbers)

[**Power BI dashboard**](Project%20Analysis/power%20bi/Al%20Hana%20Final%20Report.pbix) &nbsp; | &nbsp; [**Arabic management report**](Project%20Analysis/reports/al_hana_market_report.pdf) &nbsp; | &nbsp; [**Python analysis**](analysis.py)

</div>

---

## 01 / Retail insight tour

Which categories drive sales, and which promotions leave the store with a profit? This case study is documented as training data covering 71,116 sales lines across 80 products at Al Hana Market in Egypt from January through March 2026.

<img src="alhana-insight-tour.gif" width="100%" alt="Animated summary of the existing published training-data figures: transactions and average basket, recorded profit of two categories, and promotional profitability."/>

The animation illustrates the aggregate figures already documented in the project. It is not a dashboard screenshot, a new audit of the underlying dataset, or a verified outcome from a live retailer.

| Sales | Recorded profit | Profit margin | Transactions | Average basket |
| ---: | ---: | ---: | ---: | ---: |
| EGP 7,140,538.95 | EGP 1,200,231.89 | 16.81% | 13,363 | EGP 534.35 |

## 02 / Where sales and profit diverge

![Sales and profit margins for the six highest-selling categories](Project%20Analysis/categories.png)

Staples generated the most revenue, yet dairy earned nearly three times as much profit (EGP 193,177 versus EGP 64,867). Two promotions deserve a closer look.

| Promotion | Sales lines | Lines with a loss | Total recorded profit |
| --- | ---: | ---: | ---: |
| Beverages at 25% off | 2,189 | 2,189 | −EGP 5,168.55 |
| Staples at 10% off | 7,104 | 1,128 | EGP 0.43 |

The Arabic report lists 1,128 lines for the staples offer. In the cleaned CSV, that count matches the lines with **negative** profit. The EGP 0.43 total covers all 7,104 qualifying lines.

### Decision to test

Verify product costs and discount calculations, then trial a smaller beverage discount on comparable products. Track **total basket profit alongside units sold** to see whether additional purchases offset the loss on discounted items. This is an analytical recommendation, not evidence that a promotion change was implemented or delivered results.

## 03 / Report experience

| Report resource | What to explore |
| :--- | :--- |
| **Executive Overview** | Store sales, recorded profit, margin and basket performance |
| **Products Performance** | Compare products and categories to see where revenue and profitability diverge |
| **Arabic management report** | Summarizes findings, promotion analysis and proposed next steps |

Open the [PBIX](Project%20Analysis/power%20bi/Al%20Hana%20Final%20Report.pbix) in Power BI Desktop and the [management report](Project%20Analysis/reports/al_hana_market_report.pdf) for its Arabic narrative. Before refreshing, check the source paths in Power Query and map them to the corresponding local files. This README update does not independently validate Power BI rendering or refresh.

## 04 / Reproduce the numbers

From a local copy of the repository, run the following commands with Python 3 installed. The script regenerates the chart, so use a working copy if you want to keep the existing graphic untouched.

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

### Data and reproducibility notes

- The Python analysis script checks unique product keys and sales-to-product references, then groups sales and recorded profit by category.
- Transaction and sales-line grain are distinct. Count distinct transaction IDs for basket metrics, not sales lines.
- The promotion analysis compares all qualifying lines with the subset of negative-profit lines. The aggregate profit includes every qualifying line.
- The original project is described as training data. The new documentation adds no transaction-level records, product-level commercial details or private client information beyond the existing aggregate summary. Confirm permission before publishing or sharing real operational data.

## 05 / Project structure

| Resource | Open |
| :--- | :--- |
| Python analysis | [analysis.py](analysis.py) |
| Data understanding | [Notebook](Project%20Analysis/notebooks/01_Data_Understanding.ipynb) |
| Original/processed data | [Data folder](Project%20Analysis/data/) |
| Power BI | [Al Hana Final Report](Project%20Analysis/power%20bi/Al%20Hana%20Final%20Report.pbix) |
| Management report | [Arabic PDF](Project%20Analysis/reports/al_hana_market_report.pdf) |
| Category comparison | [Original chart](Project%20Analysis/categories.png) |
| Animated documentation | [Hero](alhana-hero.gif) · [Retail insight tour](alhana-insight-tour.gif) |

---

<div align="center">

**Ahmed Saleh** · Data Analytics Portfolio

Python · Power BI · Retail Analytics

[GitHub profile](https://github.com/Ahmed-Analyst25)

</div>
