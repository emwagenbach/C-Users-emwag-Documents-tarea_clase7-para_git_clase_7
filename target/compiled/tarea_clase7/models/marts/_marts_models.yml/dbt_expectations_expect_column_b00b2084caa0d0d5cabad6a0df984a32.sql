






    with grouped_expression as (
    select
        
        
    
  
( 1=1 and price_usd >= 0
)
 as expression


    from "local_db"."main_marts"."obt_orders_enriched"
    

),
validation_errors as (

    select
        *
    from
        grouped_expression
    where
        not(expression = true)

)

select *
from validation_errors







