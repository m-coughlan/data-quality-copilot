from pathlib import Path
import pandas as pd

# ==========================================
# Configuration
# ==========================================

DATA_PATH = Path("data/generated/orders_corrupted.csv")
REPORT_PATH = Path("data/generated/quality_report.csv")

VALID_STATUSES = {
    "created",
    "approved",
    "invoiced",
    "processing",
    "shipped",
    "delivered",
    "canceled",
    "unavailable"
}

# ==========================================
# Load Data
# ==========================================

print("\nLoading dataset...")

orders = pd.read_csv(DATA_PATH)

print(f"Loaded {len(orders):,} records")

# ==========================================
# Quality Checks
# ==========================================

results = []

# ------------------------------------------------------------------
# Order ID NOT NULL
# ------------------------------------------------------------------

null_order_ids = orders["order_id"].isna().sum()

results.append({
    "rule_name": "OrderID Not Null",
    "severity": "Critical",
    "failures": int(null_order_ids),
    "status": "PASS" if null_order_ids == 0 else "FAIL"
})

# ------------------------------------------------------------------
# Order ID UNIQUE
# ------------------------------------------------------------------

duplicate_order_ids = orders["order_id"].duplicated().sum()

results.append({
    "rule_name": "OrderID Unique",
    "severity": "Critical",
    "failures": int(duplicate_order_ids),
    "status": "PASS" if duplicate_order_ids == 0 else "FAIL"
})

# ------------------------------------------------------------------
# Customer ID NOT NULL
# ------------------------------------------------------------------

null_customer_ids = orders["customer_id"].isna().sum()

results.append({
    "rule_name": "CustomerID Not Null",
    "severity": "Critical",
    "failures": int(null_customer_ids),
    "status": "PASS" if null_customer_ids == 0 else "FAIL"
})

# ------------------------------------------------------------------
# Order Date NOT IN FUTURE
# ------------------------------------------------------------------

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"],
    errors="coerce"
)

future_orders = (
    orders["order_purchase_timestamp"]
    > pd.Timestamp.now()
).sum()

results.append({
    "rule_name": "Order Date Not Future",
    "severity": "High",
    "failures": int(future_orders),
    "status": "PASS" if future_orders == 0 else "FAIL"
})

# ------------------------------------------------------------------
# Valid Status
# ------------------------------------------------------------------

invalid_statuses = (
    ~orders["order_status"]
    .isin(VALID_STATUSES)
).sum()

results.append({
    "rule_name": "Order Status Valid",
    "severity": "Medium",
    "failures": int(invalid_statuses),
    "status": "PASS" if invalid_statuses == 0 else "FAIL"
})

# ==========================================
# Results
# ==========================================

report_df = pd.DataFrame(results)

REPORT_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

report_df.to_csv(
    REPORT_PATH,
    index=False
)

# ==========================================
# Console Output
# ==========================================

print("\n" + "=" * 60)
print("DATA QUALITY REPORT")
print("=" * 60)

print(
    report_df[
        [
            "rule_name",
            "severity",
            "failures",
            "status"
        ]
    ]
)

print("=" * 60)

total_failures = report_df["failures"].sum()

failed_rules = len(
    report_df[
        report_df["status"] == "FAIL"
    ]
)

print(f"Failed Rules : {failed_rules}")
print(f"Total Failures: {total_failures}")

print("=" * 60)

print(
    f"\nQuality report written to: {REPORT_PATH}"
)