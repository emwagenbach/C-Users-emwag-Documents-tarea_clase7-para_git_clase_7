{{ config(materialized='table') }}

SELECT 
    website_session_id,
    created_at,
    user_id,
    utm_source,
    utm_campaign
FROM {{ source('airbyte_source', 'website_sessions') }}