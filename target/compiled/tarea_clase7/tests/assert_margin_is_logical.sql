SELECT
    order_id,
    margin_usd,
    price_usd
FROM "local_db"."main_marts"."obt_orders_enriched"
WHERE margin_usd > price_usd