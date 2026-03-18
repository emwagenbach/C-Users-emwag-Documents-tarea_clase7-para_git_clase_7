
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select date
from "local_db"."main_marts"."fct_daily_sales"
where date is null



  
  
      
    ) dbt_internal_test