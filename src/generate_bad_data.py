from pathlib import Path
import pandas  as pd

RAW_PATH = Path('data/raw')
GENERATED_PATH = Path('data/generated')

GENERATED_PATH.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(RAW_PATH / 'orders_dataset.csv')

print(f"Loaded {len(orders)} orders from {RAW_PATH / 'orders_dataset.csv'}")

#create duplicate order
duplicate_order = orders.head(5).copy()

orders = pd.concat([orders, duplicate_order], ignore_index=True)

# Missing customer IDs
orders.loc[
    orders.sample(50, random_state=42).index,
    "customer_id"
] = None

# Future order dates
orders.loc[
    orders.sample(20, random_state=42).index,
    "order_purchase_timestamp"
] = "2050-01-01 00:00:00"

# Invalid status
orders.loc[
    orders.sample(20, random_state=42).index,
    "order_status"
] = "intergalactic_shipping"

orders.to_csv(
    GENERATED_PATH / "orders_corrupted.csv",
    index=False
)

print("Generated corrupted order dataset")