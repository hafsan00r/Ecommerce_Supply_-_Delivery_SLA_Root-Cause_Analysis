import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

conn = sqlite3.connect(BASE_DIR / "Database.db")

# State Customer Analysis

query = """
SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS customers
FROM customers
GROUP BY customer_state
ORDER BY customers DESC;
"""

state_df = pd.read_sql_query(query, conn)

state_df["customer_state"] = (
    state_df["customer_state"]
    .str.strip()
    .str.upper()
)

state_names = {
    "SP": "São Paulo",
    "RJ": "Rio de Janeiro",
    "MG": "Minas Gerais",
    "BA": "Bahia",
    "PR": "Paraná",
    "RS": "Rio Grande do Sul",
    "SC": "Santa Catarina",
    "PE": "Pernambuco",
    "CE": "Ceará",
    "PA": "Pará",
    "GO": "Goiás",
    "MA": "Maranhão",
    "ES": "Espírito Santo",
    "PB": "Paraíba",
    "RN": "Rio Grande do Norte",
    "AL": "Alagoas",
    "MT": "Mato Grosso",
    "PI": "Piauí",
    "DF": "Distrito Federal",
    "MS": "Mato Grosso do Sul",
    "SE": "Sergipe",
    "AM": "Amazonas",
    "RO": "Rondônia",
    "TO": "Tocantins",
    "AC": "Acre",
    "AP": "Amapá",
    "RR": "Roraima"
}

state_df["state_name"] = state_df["customer_state"].map(state_names)

state_df.to_csv(BASE_DIR / "state_analysis.csv", index=False)

# Repeat Customer Analysis

repeat_query = """
WITH customer_orders AS (
    SELECT
        customer_unique_id,
        COUNT(DISTINCT customer_id) AS order_count
    FROM customers
    GROUP BY customer_unique_id
)

SELECT
    c.customer_state,

    COUNT(DISTINCT c.customer_unique_id) AS total_customers,

    COUNT(
        DISTINCT CASE
            WHEN co.order_count > 1
            THEN c.customer_unique_id
        END
    ) AS repeat_customers,

    ROUND(
        100.0 *
        COUNT(
            DISTINCT CASE
                WHEN co.order_count > 1
                THEN c.customer_unique_id
            END
        )
        / COUNT(DISTINCT c.customer_unique_id),
        2
    ) AS repeat_rate_percent

FROM customers c

JOIN customer_orders co
    ON c.customer_unique_id = co.customer_unique_id

GROUP BY c.customer_state

ORDER BY repeat_rate_percent DESC;
"""

repeat_df = pd.read_sql_query(repeat_query, conn)

repeat_df["state_name"] = repeat_df["customer_state"].map(state_names)

repeat_df.to_csv(BASE_DIR / "repeat_analysis.csv", index=False)

# Customer Order Segments

segment_query = """
SELECT
    CASE
        WHEN order_count = 1 THEN '1 Order'
        WHEN order_count = 2 THEN '2 Orders'
        ELSE '3+ Orders'
    END AS customer_segment,
    COUNT(*) AS customers
FROM (
    SELECT
        customer_unique_id,
        COUNT(DISTINCT customer_id) AS order_count
    FROM customers
    GROUP BY customer_unique_id
)
GROUP BY customer_segment;
"""

segment_df = pd.read_sql_query(segment_query, conn)

segment_df.to_csv(BASE_DIR / "segment_analysis.csv", index=False)

# Zip Code Analysis

zip_query = """
SELECT
    customer_zip_code_prefix,
    COUNT(*) AS customer_records
FROM customers
GROUP BY customer_zip_code_prefix
ORDER BY customer_records DESC
LIMIT 20;
"""

zip_df = pd.read_sql_query(zip_query, conn)

zip_df["customer_zip_code_prefix"] = (
    zip_df["customer_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

zip_df.to_csv(BASE_DIR / "zip_analysis.csv", index=False)


conn.close()

print("Analysis completed successfully.")