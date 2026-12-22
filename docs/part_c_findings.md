# Part C — Explain and Decide

## Recommendation to the Regional Operations Director

### 1. Three fixes and recommended priority

The model-based minutes-saved ranking over the four-week sample is:

| Model rank | Candidate fix | Estimated minutes saved | Evidence addressed |
|---:|---|---:|---|
| 1 | `shorter_radius_0_5km` — reduce average delivery distance by 0.5 km | 9,028.5037 | Distance has a final-model coefficient of +2.0674 minutes per km. |
| 2 | `evening_peak_capacity` — add rider capacity so peak orders are no slower than non-peak orders | 7,017.7456 | Evening has a coefficient of +2.5454 minutes; Andheri and Koramangala evening are the two weakest cells in Part B. |
| 3 | `fruits_veg_picking` — improve the fruits-and-vegetables picking process | 2,960.5123 | Fruits & Vegetables has a coefficient of +1.5656 minutes and the lowest category on-time rate in Part B (62.8239%). |

**Recommended first pilot: evening-peak capacity.** This differs from the pure minutes-saved ranking, which puts the radius intervention first. The evening intervention is the more targeted first operational pilot because the two worst cells are Andheri | Evening (8.2627% on time) and Koramangala | Evening (30.5785%); Evening is also the weakest overall band (54.2256%). A radius reduction has the largest modelled aggregate saving, but it may reduce customer coverage or make some addresses ineligible. It therefore needs a separate service-coverage and customer-impact assessment before a broad change. The three savings figures are model-based estimates from the brief's formulas, not guaranteed realised savings; they should not be added together as a forecast without testing interactions and feasibility.

### 2. Full model versus final model

The five-predictor model has R² = 0.6792. In it, the coefficient for `riders_per_open_order` is +0.2662, a counter-intuitive positive sign if read as though more riders cause longer delivery times. However, `riders_per_open_order` and `evening_peak` have correlation −0.9607, exceeding the brief's 0.70 multicollinearity threshold. Rider availability therefore carries nearly the same information as the evening indicator, making the separate coefficients difficult to interpret and potentially unstable. The brief also identifies this ratio as a demand-following measure rather than a directly set operational lever. Dropping it gives the four-predictor final model, with R² = 0.6790 — a reduction of only 0.0002 — and clearer coefficients. In the final model, items (+0.3472), distance (+2.0674), evening peak (+2.5454) and Fruits & Vegetables (+1.5656) are all positively associated with delivery minutes; their printed p-values are 0.0000 to four decimals, not literally zero.

### 3. What the model misses

Andheri is the only cluster flagged by the required residual rule: its mean residual is +0.9345 minutes, above the +0.5-minute threshold. A positive residual means actual delivery time is higher than the model predicted, on average. The model's four predictors do not explain all of Andheri's slowness; a cluster-specific factor is missing. Store-level picking or dispatch processes, local congestion or staffing patterns are possible hypotheses to investigate, not established causes.

### 4. Randomised A/B test for the first fix

Run a controlled pilot of additional evening rider capacity in eligible dark-store clusters. Randomise comparable store-evening shifts (rather than individual orders within the same shift, to reduce rider-pool spillover) to:

- **Control:** current evening rider capacity and operating process.
- **Test:** the same process with the planned additional evening rider capacity.

Keep the eligibility rules, service area and measurement window consistent across arms. Use the on-time delivery rate (`delivery_min <= 10`) as the primary metric; also monitor mean delivery minutes, order volume and customer coverage as guardrails. Pre-specify the sample size and test duration before launch.

- **H0:** The test group's on-time rate is less than or equal to the control group's rate (no improvement).
- **H1:** The test group's on-time rate is greater than the control group's rate.
- **Alpha:** 0.05, one-tailed.

Compare the arms using the pre-specified statistical test and report the effect size and confidence interval as well as the p-value. Do not roll out solely because the historical regression coefficient is positive: the analysis is observational, and correlation does not establish that adding riders will cause the predicted improvement. The randomised pilot is needed to estimate the causal effect in operations.

**Data context:** The assignment dataset is synthetic and does not represent actual Blinkit operations.
