
  
    
    

    create  table
      "local_db"."main"."sesiones_limpias__dbt_tmp"
  
    as (
      

SELECT 
    website_session_id,
    created_at,
    user_id,
    utm_source,
    utm_campaign
FROM "local_db"."main"."website_sessions"
    );
  
  