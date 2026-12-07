-- Query 1
SELECT *
FROM customers
LIMIT 10;

--Query 2
SELECT customer_unique_id,
COUNT(DISTINCT customer_id) AS order_count
FROM customers
Group BY customer_unique_id 
HAVING COUNT(DISTINCT customer_id) > 1
ORDER BY order_count DESC;

-- Query 3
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
GROUP BY customer_segment
ORDER BY customers DESC;

-- Query 4
SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS customers
FROM customers
GROUP BY customer_state
ORDER BY customers DESC;

-- Query 5
SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS customers,
    ROUND(
        100.0 * COUNT(DISTINCT customer_unique_id)
        / SUM(COUNT(DISTINCT customer_unique_id)) OVER (),
        2
    ) AS market_share_percent
FROM customers
GROUP BY customer_state
ORDER BY customers DESC;

-- Query 6
SELECT
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS customers,
    ROUND(
        100.0 * COUNT(DISTINCT customer_unique_id)
        / SUM(COUNT(DISTINCT customer_unique_id)) OVER (),
        2
    ) AS market_share_percent
FROM customers
GROUP BY customer_state
ORDER BY customers DESC;

--Query 7
SELECT
    customer_zip_code_prefix,
    COUNT(*) AS customer_records
FROM customers
GROUP BY customer_zip_code_prefix
ORDER BY customer_records DESC
LIMIT 20;

-- Query 8
SELECT
    customer_city,
    customer_state,
    COUNT(DISTINCT customer_unique_id) AS customers
FROM customers
GROUP BY customer_city, customer_state
ORDER BY customers DESC
LIMIT 15;

-- Query 9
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

--Query 10
