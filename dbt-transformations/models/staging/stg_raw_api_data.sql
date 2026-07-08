with source as (
    select
        event_id,
        event_timestamp,
        source_system,
        customer_id,
        product_id,
        transaction_amount,
        region,
        channel
    from {{ source('raw', 'raw_business_events') }}
)

select
    event_id,
    coalesce(event_timestamp, current_timestamp()) as event_timestamp,
    lower(trim(source_system)) as source_system,
    upper(trim(customer_id)) as customer_id,
    upper(trim(product_id)) as product_id,
    coalesce(transaction_amount, 0) as transaction_amount,
    upper(trim(region)) as region,
    lower(trim(channel)) as channel
from source
