
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  SELECT
    order_id,
    price_usd
FROM "local_db"."main_marts"."obt_orders_enriched"
WHERE price_usd < 0
  
  
      
    ) dbt_internal_test