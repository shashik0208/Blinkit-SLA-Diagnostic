# KPI Tree — On-time delivery

## North Star
- **On-time delivery rate:** `on_time_pct` = 77.9025% of clean orders delivered in 10 minutes or less.
- **Owner:** Regional Operations Director.

## Influencing metrics
- **Evening-peak order share:** `evening_peak_orders / rows_clean` = 2757/8734 = 31.5663%. Owner: Dark-store Operations Lead. A larger evening share can increase queue pressure and reduce rider availability.
- **Fruit and vegetable order share:** `fruits_veg_orders / rows_clean` = 1891/8734 = 21.6510%. Owner: Category Operations Lead. This category has additional picking complexity in the synthetic data.
- **Mean delivery time:** `mean_delivery_min` = 8.7362 minutes. Owner: Last-mile Operations Lead. Longer average delivery time reduces the proportion completed within the 10-minute threshold.
- **Average daily order volume:** `rows_clean / distinct_order_dates` = 8734/28 = 311.9286 orders/day. Owner: City Operations Planning Lead. Higher order load can increase picking and dispatch queues.

## Guardrails
- **Strict on-time rate:** `on_time_pct_strict` = 65.0905%. Owner: Quality and SLA Lead. A focus on orders at exactly 10 minutes could mask deterioration in orders delivered under 10 minutes.
- **Median delivery time:** `median_delivery_min` = 9.0000 minutes. Owner: Last-mile Operations Lead. Improving the mean while worsening the typical order would be undesirable.
- **Blank delivery-time share:** `blank_delivery_min / rows_after_dedupe` = 266/9000 = 2.9556%. Owner: Data Quality Lead. Operational pressure must not reduce scan or timestamp completeness.
