with staged as (
    select * from {{ ref('stg_raw_api_data') }}
)

select
    event_id,
    cast(event_timestamp as date) as event_date,
    customer_id,
    product_id,
    source_system,
    transaction_amount,
    region,
    channel
from staged
