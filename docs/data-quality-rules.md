# Data Quality Rules

## Customers Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| customer_id | Not Null | Critical |
| customer_id | Unique | Critical |
| customer_unique_id | Not Null | Critical |
| customer_unique_id | Unique | Critical |
| customer_zip_code_prefix | Not Null | Critical |
| customer_zip_code_prefix | Exists in Geolocation_dataset.geolocation_zip_code_prefix | Critical |
| customer_city | Not Null | Medium |
| customer_state | Not Null | Medium |


## Geolocation Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| geolocation_zip_code_prefix | Not Null | Critical |
| geolocation_zip_code_prefix | Unique | Critical |
| geolocation_lat | Not Null | Medium |
| geolocation_lng | Not Null | Medium |
| geolocation_city | Not Null | Medium |
| geolocation_state | Not Null | Medium |


## Orders Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| order_id | Not Null | Critical |
| order_id | Unique | Critical |
| customer_id | Not Null | Critical |
| customer_id | Exists in customers_dataset.customer_id | Critical |
| order_purchase_timestamp | Not Null | Critical |


## Order Items Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| order_id | Not Null | Critical |
| order_id | Exists in orders_dataset.order_id | Critical |
| order_item_id | Not Null | Critical |
| order_item_id | Unique | Critical |
| product_id | Not Null | Critical |
| product_id | Exists in products_dataset.product_id | Critical |
| seller_id | Not Null | Critical |
| seller_id | Exists in sellers_dataset.seller_id | Critical |
| price | Not Null | Critical |
| freight_value | Not Null | Medium |


## Order Payments Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| order_id | Not Null | Critical |
| order_id | Exists in orders_dataset.order_id | Critical |
| payment_sequential | Greater Than 0 | High |
| payment_type | Not Null | High |
| payment_value | Greater Than 0 | High |


## Order Reviews Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| review_id | Not Null | Critical |
| review_id | Unique | Critical |
| order_id | Not Null | Critical |
| order_id | Exists in orders_dataset.order_id | Critical |
| review_score | Not Null | High |
| review_creation_date | Not Null | High |

## Sellers Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| seller_id | Not Null | Critical |
| seller_id | Unique | Critical |
| seller_zip_code_prefix | Exists in Geolocation_dataset.geolocation_zip_code_prefix | Critical |


## Product Dataset

| Column | Rule | Severity |
|----------|-----------|-----------|
| product_id | Not Null | Critical |
| product_id | Unique | Critical |
| product_name_length | Greater Than 0 | Critical |
| product_description_length | Greater Than 0 | Critical |


## Product Category Name Translation

| Column | Type | Description |
|----------|-----------|-----------|
| product_category_name | Not Null | Medium |
| product_category_name_english | Not Null | Medium |

