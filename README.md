# India Import-Export Sales & Trade Performance Dashboard

**Tools:** SQL · Python (pandas) · Power BI (DAX)
**Data:** 12,000 simulated trade orders (2023-2025), 12 products, 12 countries, 6 Indian ports.
*Synthetic data created for portfolio practice. Swap in real data from the Ministry of Commerce
TradeStat portal (tradestat.commerce.gov.in) or Kaggle to make it stronger.*

## Business questions
1. How much do we export vs import, and what is the trade balance by year?
2. Which products, categories and countries drive revenue and profit?
3. Which ports/shipping modes are slow or costly?
4. Where are margins weak, and what are the seasonal trends?

## Workflow
| Step | File | What you do |
|---|---|---|
| 1 | 01_generate_data.py | Create raw dataset (includes duplicates, nulls, case errors on purpose) |
| 2 | 03_clean_and_eda.py | Remove duplicates, fix country names, impute shipping cost, add features |
| 3 | 02_sql_analysis.sql | Load clean CSV into MySQL/PostgreSQL and answer 8 business questions |
| 4 | 04_powerbi_dax.txt | Build model + DAX measures |
| 5 | Power BI Desktop | Build 3-page dashboard (below) |
| 6 | Insights | Write 5 findings with numbers |

## Dashboard layout
**Page 1: Executive Summary** - KPI cards (Total Value, Profit, Margin %, Orders, Trade Balance);
line chart monthly value (Export vs Import); map by country; slicers: Year, Trade Type, Region.
**Page 2: Product & Country** - bar: Top 10 products by profit; donut: category share;
matrix: country x category; treemap of partner countries.
**Page 3: Logistics** - bar: delay rate by port; column: avg delivery days by mode;
scatter: shipping cost % vs value; table of delayed orders.

Design tips: 3-colour palette, KPI cards on top, no more than 6 visuals per page, add titles that state the insight.

## Insights to write after you build it (replace with your actual numbers)
- Exports exceed imports by __%, giving a positive trade balance in each year.
- Engineering and Gems generate the largest profit share.
- Q4 shows a ~15% seasonal uplift in trade value.
- Sea freight carries __% of orders but has the longest delivery times.
- Port __ has the highest delay rate (__%), a target for process improvement.

## Resume bullets (use after completing)
**India Import-Export Trade Analysis Dashboard** | SQL, Python, Power BI
- Cleaned and analysed 12K+ trade records with pandas (removed duplicates, imputed nulls, engineered features).
- Wrote SQL queries using joins, CTEs and window functions (RANK, LAG) to compute MoM growth, trade balance and top-N products.
- Built a 3-page interactive Power BI dashboard with 12 DAX measures (YoY growth, margin %, delay rate), surfacing __% margin and __% delay hotspots.

## Interview questions to prepare
- Why impute shipping cost by mode median instead of the overall mean?
- Difference between a calculated column and a measure in DAX?
- How does RANK differ from ROW_NUMBER and DENSE_RANK?
- How would you validate your dashboard numbers against the SQL results?
