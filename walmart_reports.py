import pandas as pd
import matplotlib.pyplot as plt

from snowflake_connection import get_snowflake_connection

conn = get_snowflake_connection()

cursor = conn.cursor()

try:
    cursor.execute("""
    SELECT
    f.STORE_ID,
    f.DEPT_ID,
    d.STORE_DATE,
    d.ISHOLIDAY,
    s.STORE_TYPE,
    s.STORE_SIZE,
    f.STORE_WEEKLY_SALES,
    f.TEMPERATURE,
    f.FUEL_PRICE,
    f.UNEMPLOYMENT,
    f.CPI,
    f.MARKDOWN1,
    f.MARKDOWN2,
    f.MARKDOWN3,
    f.MARKDOWN4,
    f.MARKDOWN5

        FROM WALMART_DB.DBT_YALSHAIKHLI.WALMART_FACT_TABLE f

        INNER JOIN WALMART_DB.DBT_YALSHAIKHLI.WALMART_DATE_DIM d
            ON f.DATE_ID = d.DATE_ID

        INNER JOIN WALMART_DB.DBT_YALSHAIKHLI.WALMART_STORE_DIM s
            ON f.STORE_ID = s.STORE_ID
           AND f.DEPT_ID = s.DEPT_ID

        WHERE f.VRSN_END_DATE IS NULL
        
    """)
    df = cursor.fetch_pandas_all()

    print(df.head())
    print("Total records:", len(df))

finally:
    cursor.close()
    conn.close()

sales_by_store = df.groupby("STORE_ID")["STORE_WEEKLY_SALES"].sum()

print(sales_by_store)
plt.figure(figsize=(14, 6))
(sales_by_store/ 1000000).plot(kind="bar")
plt.xlabel("Store ID")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Total Sales by Store")
plt.tight_layout()
plt.savefig("01_sales_by_store.png", dpi=300)
plt.show()
# Report 2: Total Sales by Holiday Status
sales_by_holiday = df.groupby("ISHOLIDAY")["STORE_WEEKLY_SALES"].sum()
print(sales_by_holiday)
plt.figure(figsize=(8, 6))
(sales_by_holiday / 1000000).plot(kind="bar")
plt.xlabel("Holiday")
plt.ylabel("Total Sales ($ Millions)")
plt.xticks([0,1],['Not Holiday', 'Holiday'], rotation=0)
plt.title("Walmart Total Sales by Holiday")
plt.tight_layout()


# Report 3: Weekly Sales by Temperature and Year

# Extract the year from STORE_DATE
df["Year"] = pd.to_datetime(df["STORE_DATE"]).dt.year

# Create temperature groups of 10 degrees
df["TEMP_GROUP"] = (df["TEMPERATURE"] // 10) * 10

# Calculate total sales by temperature group and year
weekly_sales_by_temperature = df.groupby(
    ["TEMP_GROUP", "Year"]
)["STORE_WEEKLY_SALES"].sum().unstack()

print(weekly_sales_by_temperature)

# Create the bar chart
(weekly_sales_by_temperature / 1000000).plot(
    kind="bar",
    figsize=(14, 6)
)

plt.xlabel("Temperature Group (°F)")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by Temperature and Year")
plt.legend(title="Year")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "03_weekly_sales_by_temperature_and_year.png",
    dpi=300
)

plt.show()
# Calculate total sales by store and holiday
sales_by_store_holiday = df.groupby(
    ["STORE_ID", "ISHOLIDAY"]
)["STORE_WEEKLY_SALES"].sum().unstack()

print(sales_by_store_holiday)

# Create the bar chart
(sales_by_store_holiday / 1000000).plot(
    kind="bar",
    figsize=(14, 6)
)

plt.xlabel("Store ID")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Total Sales by Store and Holiday")
plt.legend(["Non-Holiday", "Holiday"], title="Holiday Status")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "04_sales_by_store_and_holiday.png",
    dpi=300
)

plt.show() 
# Report 5: Weekly Sales by Store Size


# Report 5: Weekly Sales by Store Size

sales_by_size = df.groupby(
    "STORE_SIZE"
)["STORE_WEEKLY_SALES"].sum()

print(sales_by_size)

(sales_by_size / 1000000).plot(
    kind="area",
    figsize=(14, 6)
)

plt.xlabel("Store Size")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by Store Size")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "05_weekly_sales_by_store_size.png",
    dpi=300
)

plt.show()

# Report 6: Weekly Sales by Store Type and Month
# Extract the month from STORE_DATE
df["Month"] = pd.to_datetime(df["STORE_DATE"]).dt.month

# Calculate total sales by store type and month
sales_by_type_month = df.groupby(
    ["Month", "STORE_TYPE"]
)["STORE_WEEKLY_SALES"].sum().unstack()
    
print(sales_by_type_month)

# Create the line chart 
(sales_by_type_month / 1000000).plot(
    kind="line",
    figsize=(14, 6)
)

plt.xlabel("Month")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by Store Type and Month")
plt.legend(title="STORE_TYPE")
plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    rotation=0
)

plt.tight_layout()

plt.savefig(
    "06_weekly_sales_by_store_type_and_month.png",
    dpi=300
)

plt.show()
df["year"] = pd.to_datetime(df["STORE_DATE"]).dt.year

#Markdown Sales by Year and Store.
markdown_df=df.drop_duplicates(
    subset=["STORE_ID", "STORE_DATE"]
).copy()
markdown_by_year_store = markdown_df.groupby(
    ["year", "STORE_ID"]
)[["MARKDOWN1", "MARKDOWN2", "MARKDOWN3",
   "MARKDOWN4", "MARKDOWN5"]].sum(min_count=1)

print(markdown_by_year_store) 
markdown_2012 = markdown_by_year_store.loc[2012]

(markdown_2012 / 1000000).plot(
    kind="bar",
    figsize=(16, 6)
)

plt.xlabel("Store ID")
plt.ylabel("Total Markdowns ($ Millions)")
plt.title("Walmart Markdown Sales by Store - 2012")
plt.legend(title="Markdown Type")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("07_markdown_sales_2012.png", dpi=300)

plt.show()
sales_by_type = df.groupby(
    "STORE_TYPE"
)["STORE_WEEKLY_SALES"].sum()

print(sales_by_type)

(sales_by_type / 1000000).plot(
    kind="pie",
    figsize=(8, 8),
    autopct="%1.1f%%" 
)

plt.ylabel("")
plt.title("Walmart Total Sales by Store Type")
plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    "08_total_sales_by_store_type.png",
    dpi=300
)

plt.show()

fuel_price_by_year = markdown_df.groupby(
    "year"
)["FUEL_PRICE"].mean() 
print(fuel_price_by_year)

fuel_price_by_year.plot(
    kind="pie",
    figsize=(8, 8),
    autopct="%1.1f%%",
    wedgeprops={"width": 0.4}
)

plt.ylabel("")
plt.title("Walmart Average Fuel Price by Year")
plt.tight_layout()

plt.savefig("09_fuel_price_by_year.png", dpi=300)

plt.show()

#Weekly Sales by Year, Month and Date
df["Day"] = pd.to_datetime(df["STORE_DATE"]).dt.day
sales_by_date = df.groupby(
    ["Day"]
)["STORE_WEEKLY_SALES"].sum()

sales_by_month = df.groupby(
    ["Month"]
)["STORE_WEEKLY_SALES"].sum()

sales_by_year = df.groupby(
    ["year"]
)["STORE_WEEKLY_SALES"].sum()
plt.figure(figsize=(16, 10))
plt.subplot(2, 2, 1)

(sales_by_year/1000000).plot(kind="bar")
plt.xlabel("Year")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by Year")
plt.xticks(rotation=0)

plt.subplot(2, 2, 2)
(sales_by_month/1000000).plot(kind="bar")
plt.xlabel("Month")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by Month")
plt.xticks(rotation=0)

plt.subplot(2, 2, (3,4))
(sales_by_date/1000000).plot(kind="bar")
plt.xlabel("Day")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by Date")
plt.xticks(rotation=0)

plt.suptitle("Walmart Weekly Sales by Year, Month and Date")
plt.tight_layout()
plt.savefig("10_weekly_sales_by_year_month_date.png", dpi=300)
plt.show()

# Weekly Sales by CPI

sales_by_cpi = df.groupby(
    "CPI"
)["STORE_WEEKLY_SALES"].sum()

(sales_by_cpi / 1000000).plot(
    kind="line",
    figsize=(10, 6)
)

plt.xlabel("CPI")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Walmart Weekly Sales by CPI")
plt.tight_layout()

plt.savefig("11_weekly_sales_by_cpi.png", dpi=300)

plt.show()
# Weekly Sales by Department
sales_by_dept = df.groupby(
    "DEPT_ID"
)["STORE_WEEKLY_SALES"].sum()

total_sales = sales_by_dept.sum()

top_5_dept = sales_by_dept.nlargest(5)

print(sales_by_dept)
print(total_sales)
print(top_5_dept)
plt.figure(figsize=(16, 10))

plt.subplot(2, 3, 1)

plt.axis("off")

plt.table(
    cellText=sales_by_dept.head(10).values.reshape(-1, 1),
    rowLabels=sales_by_dept.head(10).index,
    colLabels=["Total Sales ($)"],
    loc="center"
)

plt.title("Department Sales Table")

plt.subplot(2, 3, 2)
plt.text(
    0.5,
    0.5,
    f"${total_sales / 1000000000:.2f}B",
    ha="center",
    va="center",
    fontsize=30
)

plt.title("Total Sales")

plt.subplot(2, 3, 3)
top_5_dept.plot(kind="bar")
plt.xlabel("Department ID")
plt.ylabel("Total Sales ($ Millions)")
plt.title("Top 5 Departments by Sales")
plt.xticks(rotation=0)

plt.subplot(2, 3, (4, 6))
(sales_by_dept/1000000).plot(kind="bar")
plt.xlabel("Department ID")
plt.ylabel("Total Sales ($ Millions)")
plt.title("All Departments by Sales")
plt.xticks(rotation=0)

plt.suptitle("Walmart Weekly Sales by Department", fontsize=16)
plt.tight_layout()
plt.savefig("12_weekly_sales_by_department.png", dpi=300)
plt.show()
