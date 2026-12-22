# Chart Specification

All chart values below come from the synthetic assignment outputs. Charts are specifications only; no image is submitted.

## Chart 1 — On-time delivery by cluster and time band

- **Question:** Which cluster/time combinations have the weakest 10-minute SLA performance?
- **Type and rule:** Horizontal bar chart; comparison is the purpose.
- **Axes:** Y-axis = cluster and time-band cell (category); X-axis = on-time delivery rate (percent).
- **Baseline:** Zero baseline on the percentage axis (0–100%). A truncated baseline would exaggerate differences; zero preserves honest bar-length comparisons.
- **Colour:** Use a colour-blind-friendly single-hue sequential palette, with saturation increasing as on-time performance worsens or improves consistently; label each bar. Avoid rainbow colours. Use hue only if separating cities, and do not imply a causal category.
- **Values (worst four cells):**

| Cell | Orders | On-time rate (%) | Mean delivery (minutes) |
|---|---:|---:|---:|
| Andheri | Evening | 472 | 8.2627 | 13.6377 |
| Koramangala | Evening | 484 | 30.5785 | 11.8079 |
| Whitefield | Lunch | 367 | 51.4986 | 10.4741 |
| Powai | Evening | 0 | 70.1717 | Not included in supplied result summary |

*The fourth cell's order count and mean are not reproduced here because the supplied conversation results did not include those fields. Use the full row from `outputs/part_b_cell_table.csv` in the final chart table.*

## Chart 2 — Delivery time drivers from the final regression

- **Question:** Which measured order characteristics have the largest positive association with delivery time?
- **Type and rule:** Horizontal coefficient dot plot with a zero reference line; relationship is the purpose.
- **Axes:** Y-axis = predictor (items, distance_km, evening_peak, fruits_veg); X-axis = estimated coefficient (additional delivery minutes per one-unit increase or presence of the indicator).
- **Baseline:** Zero reference line is essential because coefficient sign indicates direction; the horizontal axis should include zero and should not be truncated to exaggerate effect size.
- **Colour:** Use one colour for continuous predictors and a second colour for binary indicators, with a colour-blind-friendly palette. No rainbow. Show numeric labels.
- **Values:**

| Predictor | Coefficient (minutes) |
|---|---:|
| items | 0.3472 |
| distance_km | 2.0674 |
| evening_peak | 2.5454 |
| fruits_veg | 1.5656 |

## Chart 3 — Modelled minutes saved by candidate fix

- **Question:** Which candidate fix has the largest model-based estimated minutes saved across the four-week sample?
- **Type and rule:** Horizontal bar chart; comparison/ranking is the purpose.
- **Axes:** Y-axis = candidate intervention; X-axis = estimated minutes saved (minutes).
- **Baseline:** Zero baseline; bar lengths encode totals and a non-zero baseline would exaggerate differences.
- **Colour:** Use a colour-blind-friendly sequential palette ordered by savings, with the same hue and increasing saturation for larger values. No rainbow. Add labels and explicitly mark values as model estimates, not realised savings.
- **Values:**

| Rank | Candidate fix | Estimated minutes saved |
|---:|---|---:|
| 1 | shorter_radius_0_5km | 9,028.5037 |
| 2 | evening_peak_capacity | 7,017.7456 |
| 3 | fruits_veg_picking | 2,960.5123 |

## Dashboard layout and interaction

Use a tiled, aligned dashboard rather than floating charts: place the cluster/time bar chart across the top as the primary diagnostic, with the regression coefficient plot and intervention ranking side by side below. The cluster/time chart should act as the filter for the lower charts; give the reader a cluster selector and a time-band selector, with an option to show all clusters/bands. The filter changes the diagnostic context but must not silently recalculate or relabel the full-sample regression and four-week intervention estimates as subgroup estimates. Display the synthetic-data notice and the `<= 10` SLA definition visibly.
