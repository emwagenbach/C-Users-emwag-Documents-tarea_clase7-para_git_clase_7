SELECT
    order_id,
    price_usd
FROM {{ ref('obt_orders_enriched') }}
WHERE price_usd < 0