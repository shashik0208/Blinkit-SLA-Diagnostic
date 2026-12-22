# Data Dictionary

| Field | Meaning | Type / unit | Treatment |
|---|---|---|---|
| order_id | Unique order identifier | Integer | Exact duplicate rows removed |
| store_id | Dark-store identifier | Integer | Retained |
| cluster | Dark-store cluster | Text | Standardised to six canonical names |
| city | City | Text | Retained |
| category | Product category | Text | Standardised to five canonical names |
| order_ts | Order placement timestamp | Datetime text | Parsed to derive date and hour |
| items | Number of items in order | Integer, count | Retained |
| distance_km | Store-to-customer distance | Kilometres | Values above 10 replaced with valid median |
| riders_per_open_order | Rider availability proxy | Ratio | Retained |
| delivery_min | Order-to-delivery time | Minutes | Values above 90 replaced with valid median; blanks dropped |
| order_date | Calendar date of order | Date | Derived from order_ts |
| order_hour | Hour of order | Integer, 0–23 | Derived from timestamp text |
| band | Time-of-day band | Category | Morning, Lunch, Afternoon, Evening |
| on_time | Delivery within 10 minutes | Binary 0/1 | 1 when delivery_min <= 10 |
| on_time_strict | Delivery under 10 minutes | Binary 0/1 | 1 when delivery_min < 10 |
| fruits_veg | Fruit and vegetable order flag | Binary 0/1 | 1 for Fruits & Vegetables |
| evening_peak | Evening order flag | Binary 0/1 | 1 for Evening band |
