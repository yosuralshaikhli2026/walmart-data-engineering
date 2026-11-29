# Walmart Data Engineering and BI Mini Project

## Project Overview
An end-to-end data engineering and business intelligence project using Walmart sales data. The project demonstrates data ingestion, warehouse modeling, data transformation, historical tracking, and Python analytics.

## Architecture
- AWS S3 – Raw data storage
- Snowflake – Cloud data warehouse
- dbt – Data transformation and modeling
- Python – Data analysis and visualization

## Data Modeling
- SCD Type 1 Date Dimension
- SCD Type 1 Store Dimension
- SCD Type 2 Fact Table

## Python Reports
1. Weekly Sales by Store
2. Weekly Sales by Holiday
3. Weekly Sales by Temperature and Year
4. Weekly Sales by Store and Holiday
5. Weekly Sales by Store Size
6. Weekly Sales by Store Type and Month
7. Markdown Sales by Year and Store
8. Total Sales by Store Type
9. Average Fuel Price by Year
10. Weekly Sales by Year, Month and Date
11. Weekly Sales by CPI
12. Weekly Sales by Department

## Technologies
- AWS S3
- Snowflake
- dbt
- SQL
- Python
- Pandas
- Matplotlib
- GitHub
- ## Project Workflow

1. **Data Storage:** Walmart datasets stored in AWS S3.
2. **Data Warehouse:** Raw datasets loaded into Snowflake.
3. **Data Transformation:** dbt staging models prepare and clean data.
4. **Data Modeling:** SCD Type 1 dimensions and SCD Type 2 historical tracking.
5. **Analytics:** SQL models support business reporting and analysis.
6. **Visualization:** Python generates 12 analytical reports.

## Project Review

This repository includes project documentation, dbt models, Python reporting scripts, and report visualizations.

The project demonstrates an end-to-end data engineering and business intelligence workflow, from raw data ingestion to analytical reporting.
