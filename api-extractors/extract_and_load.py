import json
import os
from pathlib import Path

import pandas as pd
import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
MOCK_DATA_DIR = ROOT_DIR / "mock-data"
FIXTURE_DIR = MOCK_DATA_DIR / "fixtures"

MOCK_ENDPOINTS = {
    "crm": "https://example.com/mock/crm",
    "erp": "https://example.com/mock/erp",
    "marketing": "https://example.com/mock/marketing",
    "support": "https://example.com/mock/support",
    "commerce": "https://example.com/mock/commerce",
}

STANDARD_COLUMNS = [
    "event_id",
    "event_timestamp",
    "source_system",
    "customer_id",
    "product_id",
    "transaction_amount",
    "region",
    "channel",
]


def fetch_payload(source_name: str, endpoint: str) -> list[dict]:
    try:
        response = requests.get(endpoint, timeout=5)
        response.raise_for_status()
        payload = response.json()
        if isinstance(payload, dict):
            payload = payload.get("data", [])
        return payload
    except requests.RequestException:
        fixture_path = FIXTURE_DIR / f"{source_name}.json"
        if fixture_path.exists():
            with fixture_path.open("r", encoding="utf-8") as handle:
                payload = json.load(handle)
            if isinstance(payload, dict):
                payload = payload.get("data", [])
            return payload
        raise


def standardize_payload(source_name: str, records: list[dict]) -> pd.DataFrame:
    frame = pd.DataFrame(records)
    if frame.empty:
        return pd.DataFrame(columns=STANDARD_COLUMNS)

    source_mappings = {
        "crm": {
            "event_id": "event_id",
            "event_timestamp": "created_at",
            "customer_id": "customer_id",
            "product_id": "product_id",
            "transaction_amount": "amount",
            "region": "region",
            "channel": "channel",
        },
        "erp": {
            "event_id": "event_id",
            "event_timestamp": "order_ts",
            "customer_id": "customer_id",
            "product_id": "sku",
            "transaction_amount": "total",
            "region": "region",
            "channel": "sales_channel",
        },
        "marketing": {
            "event_id": "event_id",
            "event_timestamp": "activity_ts",
            "customer_id": "customer_id",
            "product_id": "campaign_product",
            "transaction_amount": "value",
            "region": "region",
            "channel": "channel",
        },
        "support": {
            "event_id": "event_id",
            "event_timestamp": "created_at",
            "customer_id": "user_id",
            "product_id": "product_id",
            "transaction_amount": "support_value",
            "region": "region",
            "channel": "channel",
        },
        "commerce": {
            "event_id": "event_id",
            "event_timestamp": "timestamp",
            "customer_id": "customer_id",
            "product_id": "product_id",
            "transaction_amount": "revenue",
            "region": "region",
            "channel": "channel",
        },
    }
    mapping = source_mappings[source_name]
    standardized = pd.DataFrame()
    for target_col in STANDARD_COLUMNS:
        source_col = mapping.get(target_col)
        if source_col in frame.columns:
            standardized[target_col] = frame[source_col]
        else:
            standardized[target_col] = pd.NA

    standardized["source_system"] = source_name
    standardized["event_timestamp"] = pd.to_datetime(standardized["event_timestamp"], errors="coerce")
    standardized["transaction_amount"] = pd.to_numeric(standardized["transaction_amount"], errors="coerce")
    standardized["event_id"] = standardized["event_id"].fillna(standardized.index.astype(str))
    standardized["customer_id"] = standardized["customer_id"].fillna("UNKNOWN")
    standardized["product_id"] = standardized["product_id"].fillna("UNKNOWN")
    standardized["region"] = standardized["region"].fillna("UNKNOWN")
    standardized["channel"] = standardized["channel"].fillna("UNKNOWN")
    return standardized


def simulate_snowflake_load(frame: pd.DataFrame) -> None:
    try:
        import snowflake.connector  # noqa: F401
    except ImportError:
        print("snowflake-connector-python is not installed; simulating Snowflake load locally.")
        return

    print("Simulated Snowflake bulk load completed for", len(frame), "records.")


def main() -> None:
    frames = []
    for source_name, endpoint in MOCK_ENDPOINTS.items():
        payload = fetch_payload(source_name, endpoint)
        standardized = standardize_payload(source_name, payload)
        frames.append(standardized)

    combined = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame(columns=STANDARD_COLUMNS)
    combined = combined[STANDARD_COLUMNS]
    output_path = MOCK_DATA_DIR / "standardized_business_events.csv"
    combined.to_csv(output_path, index=False)

    print(f"Standardized {len(combined)} records and wrote them to {output_path}")
    simulate_snowflake_load(combined)


if __name__ == "__main__":
    main()
