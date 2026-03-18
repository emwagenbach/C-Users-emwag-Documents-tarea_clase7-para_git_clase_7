
  
  create view "local_db"."main_staging"."stg_order_items__dbt_tmp" as (
    with source as (
    select * from "local_db"."main"."order_items"
),
products as (
    select * from "local_db"."main"."products"
)
select
    oi.order_item_id,
    oi.order_id,
    oi.product_id,
    p.product_name,
    oi.is_primary_item = 1 as is_primary_item,
    oi.price_usd,
    oi.cogs_usd,
    oi.price_usd - oi.cogs_usd as margin_usd
from source oi
left join products p on oi.product_id = p.product_id
  );
