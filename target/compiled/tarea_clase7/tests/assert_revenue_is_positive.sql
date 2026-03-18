SELECT
    order_id,
    price_usd
FROM "local_db"."main_marts"."obt_orders_enriched"
WHERE price_usd < 0