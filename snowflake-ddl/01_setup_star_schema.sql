CREATE OR REPLACE TABLE analytics.raw_business_events (
    event_id STRING,
    event_timestamp TIMESTAMP,
    source_system STRING,
    customer_id STRING,
    product_id STRING,
    transaction_amount NUMBER(12, 2),
    region STRING,
    channel STRING
);

CREATE OR REPLACE TABLE analytics.dim_customer (
    customer_id STRING PRIMARY KEY,
    customer_name STRING,
    customer_segment STRING,
    region STRING
);

CREATE OR REPLACE TABLE analytics.dim_product (
    product_id STRING PRIMARY KEY,
    product_name STRING,
    category STRING,
    price NUMBER(12, 2)
);

CREATE OR REPLACE TABLE analytics.dim_time (
    event_date DATE PRIMARY KEY,
    day_of_week STRING,
    month_name STRING,
    quarter STRING,
    year NUMBER
);

CREATE OR REPLACE TABLE analytics.fact_business_events (
    event_id STRING PRIMARY KEY,
    event_date DATE,
    customer_id STRING,
    product_id STRING,
    source_system STRING,
    transaction_amount NUMBER(12, 2),
    region STRING,
    channel STRING,
    CONSTRAINT fk_customer FOREIGN KEY (customer_id) REFERENCES analytics.dim_customer(customer_id),
    CONSTRAINT fk_product FOREIGN KEY (product_id) REFERENCES analytics.dim_product(product_id)
);
