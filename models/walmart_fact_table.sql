
{{
    config(
        materialized='table'
    )
}}

SELECT
    STORE_ID,
    DEPT_ID,
    DATE_ID,
    STORE_SIZE,
    STORE_WEEKLY_SALES,
    FUEL_PRICE,
    TEMPERATURE,
    UNEMPLOYMENT,
    CPI,
    MARKDOWN1,
    MARKDOWN2,
    MARKDOWN3,
    MARKDOWN4,
    MARKDOWN5,

    DBT_VALID_FROM AS VRSN_START_DATE,
    DBT_VALID_TO AS VRSN_END_DATE,

    DBT_VALID_FROM AS INSERT_DATE,
    DBT_UPDATED_AT AS UPDATE_DATE

FROM {{ ref('walmart_fact_snapshot') }}
