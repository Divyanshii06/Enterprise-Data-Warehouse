#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$ROOT_DIR/api-extractors" \
         "$ROOT_DIR/snowflake-ddl" \
         "$ROOT_DIR/dbt-transformations/models/staging" \
         "$ROOT_DIR/dbt-transformations/models/marts" \
         "$ROOT_DIR/mock-data"

touch "$ROOT_DIR/api-extractors/__init__.py" \
      "$ROOT_DIR/snowflake-ddl/README.md" \
      "$ROOT_DIR/dbt-transformations/README.md" \
      "$ROOT_DIR/mock-data/README.md"

echo "Scaffolded enterprise-elt-pipeline workspace at $ROOT_DIR"
