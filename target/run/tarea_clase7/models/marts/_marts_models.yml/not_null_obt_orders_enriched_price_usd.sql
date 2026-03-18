
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select price_usd
from "local_db"."main_marts"."obt_orders_enriched"
where price_usd is null



  
  
      
    ) dbt_internal_test