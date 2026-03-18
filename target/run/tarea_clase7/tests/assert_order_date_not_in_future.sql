
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  -- Las órdenes no pueden tener una fecha en el futuro.
-- Este test filtra registros cuya fecha sea mayor a la fecha actual.
SELECT
    order_id,
    order_date
FROM "local_db"."main_marts"."obt_orders_enriched"
WHERE order_date > CURRENT_DATE
  
  
      
    ) dbt_internal_test