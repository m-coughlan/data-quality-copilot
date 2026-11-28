# Data Model


## Customers Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| customer_id | STRING | Customer ID (PK)|
| customer_unique_id | STRING | Unique Customer ID of this table |
| customer_zip_code_prefix | STRING | Zip Code prefix of customer address (FK - Geolocation.geolocation_zip_code_prefix)|
| customer_city | STRING | City Name |
| customer_state | STRING | State Name |

## Geolocation Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| geolocation_zip_code_prefix | STRING | Zip Code prefix of customer address (PK) |
| geolocation_lat | DOUBLE | Location Latitude |
| geolocation_lng | DOUBLE | Location Longitude |
| geolocation_city | STRING | City Name |
| geolocation_state | STRING | State Name |


## Orders Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| order_id | STRING | Unique Order ID (PK)|
| customer_id | STRING | Customer ID (FK - Customer_dataset.customer_id) |
| order_status | STRING | Status of order |
| order_purchase_timestamp | TIMESTAMP | Timestamp when order was purchased |
| order_approved_at | TIMESTAMP | Timestamp when order was approved |
| order_delivered_carrier_date | TIMESTAMP | Timestamp when order was passed to carrier |
| order_delivered_customer_date | TIMESTAMP | Timestamp when order was delivered |
| order_estimated_delivery_date | TIMESTAMP | Estimated Timestamp of order delivery |

## Order Items Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| order_id | STRING | Unique Order ID (FK - orders_dataset.order_id)|
| order_item_id | STRING | Customer ID (PK) |
| product_id | STRING | Product ID (FK - products_dataset.product_id) |
| seller_id | STRING | Seller ID (FK - sellers_dataset.seller_id) |
| shipping_limit_date | TIMESTAMP | Timestamp of the limit of the shipping date - passing to carrier |
| price | DECIMAL(10,2) | Price of the item ordered |
| freight_value | DECIMAL(10,2) | Delivery Charge |

## Order Payments Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| order_id | STRING | Unique Order ID (FK - orders_dataset.order_id)|
| payment_sequential | INT | Sequence number of Payment |
| payment_type | STRING | How payment was made |
| payment_installments | INT | Number of Installments |
| payment_value | DECIMAL(10,2) | Value of payment made |

## Order Reviews Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| review_id | STRING | Unique Review ID |
| order_id | STRING | Unique Order ID (FK - orders_dataset.order_id)|
| review_score | INT | Sequence number of Payment |
| review_comment_title | STRING | Title of the review |
| review_comment_message | STRING | Review message |
| review_creation_date | TIMESTAMP | Timestamp of the review creation |
| review_answer_timestamp | TIMESTAMP | Timestamp of the review response creation |

## Order Reviews Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| review_id | STRING | Unique Review ID (PK) |
| order_id | STRING | Unique Order ID (FK - orders_dataset.order_id) |
| review_score | INT | Sequence number of Payment |
| review_comment_title | STRING | Title of the review |
| review_comment_message | STRING | Review message |
| review_creation_date | TIMESTAMP | Timestamp of the review creation |
| review_answer_timestamp | TIMESTAMP | Timestamp of the review response creation |

## Sellers Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| seller_id | STRING | Seller ID (PK) |
| seller_zip_code_prefix | STRING | Zip Code prefix of customer address (PK) |
| seller_city | STRING | City Name |
| seller_state | STRING | State Name |

## Product Dataset

| Column | Type | Description |
|----------|-----------|-----------|
| product_id | STRING | Unique Product ID (PK) |
| product_category_name | STRING | Product Catagory Name |
| product_name_length | INT | Length of product name |
| product_description_length | INT | Length of product description |
| product_photos_qty | INT | Quantity of photos of product |
| product_weight_g | INT | Weight of product in grams |
| product_length_cm | INT | Length of product in CM |
| product_height_cm | INT | Height of product in CM |
| product_width_cm | INT | Width of product in CM |


## Product Category Name Translation

| Column | Type | Description |
|----------|-----------|-----------|
| product_category_name | STRING | Product Catagory Name |
| product_category_name_english | STRING | Product Catagory Name in English|

