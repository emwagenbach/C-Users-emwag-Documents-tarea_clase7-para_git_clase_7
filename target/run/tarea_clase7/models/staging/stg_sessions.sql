
  
  create view "local_db"."main_staging"."stg_sessions__dbt_tmp" as (
    with source as (
    select * from "local_db"."main"."website_sessions"
)
select
    website_session_id,
    created_at,
    user_id,
    is_repeat_session = 1 as is_repeat_session,
    coalesce(utm_source, 'direct') as utm_source,
    coalesce(utm_campaign, 'none') as utm_campaign,
    utm_content,
    device_type,
    http_referer,
    date_trunc('day', created_at) as session_date,
    date_trunc('month', created_at) as session_month
from source
  );
