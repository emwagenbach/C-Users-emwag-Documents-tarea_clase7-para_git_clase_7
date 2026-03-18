SELECT
    order_id,
    margin_usd,
    price_usd
FROM {{ ref('obt_orders_enriched') }}
WHERE margin_usd > price_usd