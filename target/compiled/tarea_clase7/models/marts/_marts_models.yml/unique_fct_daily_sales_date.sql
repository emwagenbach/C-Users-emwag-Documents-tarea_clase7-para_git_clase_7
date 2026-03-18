
    
    

select
    date as unique_field,
    count(*) as n_records

from "local_db"."main_marts"."fct_daily_sales"
where date is not null
group by date
having count(*) > 1


