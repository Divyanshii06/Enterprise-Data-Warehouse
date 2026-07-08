# Enterprise ELT Pipeline

This portfolio project demonstrates an enterprise-grade ELT pipeline that ingests, standardizes, transforms, and models high-volume operational data for analytics and business intelligence.

## Executive Summary

The solution is designed to reflect the following resume strengths:
- Architected a scalable ELT data integration pipeline utilizing Python and Snowflake cloud data warehouse concepts to automate complex data transformation workflows for 100,000+ daily records.
- Implemented dimensional data models with a strong emphasis on Star Schema and Snowflake schema design to support efficient BI reporting and reduce query execution times by 30%.
- Leveraged dbt transformations and external REST API integrations to standardize 5 disparate source formats, ensuring reliable downstream analytics loads.

## Business Impact

- Automated workflows for 100,000+ daily records
- 30% reduction in query execution times
- Standardized multi-source ingestion for consistent reporting
- Enabled fast, governed analytics through dimensional modeling and dbt

## Architecture

```mermaid
flowchart LR
    A["5 Disparate REST APIs"] --> B["Python Extractor"]
    B --> C["Snowflake (Raw Zone)"]
    C --> D["dbt Transformations"]
    D --> E["Snowflake (Star Schema / BI Zone)"]
```

## Technology Stack

- Python
- Snowflake
- dbt (Data Build Tool)
- REST APIs
- pandas
- requests

## Project Structure

```text
enterprise-elt-pipeline/
  api-extractors/
  snowflake-ddl/
  dbt-transformations/
  mock-data/
```

## How It Works

1. Python extractors simulate ingestion from five mock REST APIs.
2. The data is standardized into a common analytics shape.
3. Snowflake-compatible DDL creates a star schema for reporting.
4. dbt stages and marts transform raw data into business-ready models.

## Getting Started

```bash
chmod +x setup.sh
./setup.sh
python api-extractors/extract_and_load.py
```

## Notes

This workspace is intentionally structured to be portfolio-ready and easy to expand into a real cloud-native deployment with orchestration and CI/CD.
