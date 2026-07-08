import json
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
FIXTURE_DIR = Path(__file__).resolve().parent / "fixtures"
FIXTURE_DIR.mkdir(parents=True, exist_ok=True)

SOURCES = {
    "crm": {
        "columns": ["event_id", "created_at", "customer_id", "product_id", "amount", "region", "channel"],
        "rows": 20000,
    },
    "erp": {
        "columns": ["event_id", "order_ts", "customer_id", "sku", "total", "region", "sales_channel"],
        "rows": 20000,
    },
    "marketing": {
        "columns": ["event_id", "activity_ts", "customer_id", "campaign_product", "value", "region", "channel"],
        "rows": 20000,
    },
    "support": {
        "columns": ["event_id", "created_at", "user_id", "product_id", "support_value", "region", "channel"],
        "rows": 20000,
    },
    "commerce": {
        "columns": ["event_id", "timestamp", "customer_id", "product_id", "revenue", "region", "channel"],
        "rows": 20000,
    },
}


def generate_source_frame(source_name: str, config: dict) -> pd.DataFrame:
    rows = []
    for i in range(config["rows"]):
        event_id = f"{source_name}-{i:06d}"
        if source_name == "crm":
            rows.append(
                {
                    "event_id": event_id,
                    "created_at": f"2026-07-08T{(i % 24):02d}:00:00Z",
                    "customer_id": f"CUST-{(i % 1000):03d}",
                    "product_id": f"SKU-{(i % 200):03d}",
                    "amount": round(10 + (i % 97) * 1.25, 2),
                    "region": ["NA", "EMEA", "APAC"][i % 3],
                    "channel": ["web", "retail", "partner"][i % 3],
                }
            )
        elif source_name == "erp":
            rows.append(
                {
                    "event_id": event_id,
                    "order_ts": f"2026-07-08T{(i % 24):02d}:30:00Z",
                    "customer_id": f"CUST-{(i % 1000):03d}",
                    "sku": f"SKU-{(i % 200):03d}",
                    "total": round(20 + (i % 87) * 1.5, 2),
                    "region": ["NA", "EMEA", "APAC"][i % 3],
                    "sales_channel": ["direct", "reseller", "marketplace"][i % 3],
                }
            )
        elif source_name == "marketing":
            rows.append(
                {
                    "event_id": event_id,
                    "activity_ts": f"2026-07-08T{(i % 24):02d}:45:00Z",
                    "customer_id": f"CUST-{(i % 1000):03d}",
                    "campaign_product": f"SKU-{(i % 200):03d}",
                    "value": round(5 + (i % 53) * 1.1, 2),
                    "region": ["NA", "EMEA", "APAC"][i % 3],
                    "channel": ["email", "social", "paid"][i % 3],
                }
            )
        elif source_name == "support":
            rows.append(
                {
                    "event_id": event_id,
                    "created_at": f"2026-07-08T{(i % 24):02d}:15:00Z",
                    "user_id": f"CUST-{(i % 1000):03d}",
                    "product_id": f"SKU-{(i % 200):03d}",
                    "support_value": round(2 + (i % 31) * 0.75, 2),
                    "region": ["NA", "EMEA", "APAC"][i % 3],
                    "channel": ["chat", "phone", "portal"][i % 3],
                }
            )
        else:
            rows.append(
                {
                    "event_id": event_id,
                    "timestamp": f"2026-07-08T{(i % 24):02d}:20:00Z",
                    "customer_id": f"CUST-{(i % 1000):03d}",
                    "product_id": f"SKU-{(i % 200):03d}",
                    "revenue": round(12 + (i % 71) * 1.2, 2),
                    "region": ["NA", "EMEA", "APAC"][i % 3],
                    "channel": ["web", "mobile", "store"][i % 3],
                }
            )

    return pd.DataFrame(rows)


if __name__ == "__main__":
    for source_name, config in SOURCES.items():
        frame = generate_source_frame(source_name, config)
        fixture_path = FIXTURE_DIR / f"{source_name}.json"
        frame.to_json(fixture_path, orient="records", indent=2)
        print(f"Wrote {len(frame)} records to {fixture_path}")
