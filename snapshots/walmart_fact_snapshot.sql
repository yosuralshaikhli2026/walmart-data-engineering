
{% snapshot walmart_fact_snapshot %}

{{
    config(
        target_database='WALMART_DB',
        target_schema='DBT_YALSHAIKHLI',
        unique_key="STORE_ID || '-' || DEPT_ID || '-' || DATE_ID",
        strategy='check',
        check_cols=[
            'STORE_SIZE',
            'STORE_WEEKLY_SALES',
            'FUEL_PRICE',
            'TEMPERATURE',
            'UNEMPLOYMENT',
            'CPI',
            'MARKDOWN1',
            'MARKDOWN2',
            'MARKDOWN3',
            'MARKDOWN4',
            'MARKDOWN5'
        ]
    )
}}

SELECT *
FROM {{ ref('stg_walmart_sales') }}

{% endsnapshot %}
