# Part B — Diagnose and Test

## B.1 Where the promise breaks

The three lowest-performing cluster-by-band cells (each with at least 150 orders) are:

| Rank | Cell | Orders | On-time rate | Mean delivery time |
|---:|---|---:|---:|---:|
| 1 | Andheri | Evening | 472 | 8.2627% | 13.6377 min |
| 2 | Koramangala | Evening | 484 | 30.5785% | 11.8079 min |
| 3 | Whitefield | Lunch | 367 | 51.4986% | 10.4741 min |

The fourth-lowest cell is Powai | Evening at 70.1717%. The gap between the third and fourth cells is 70.1717 − 51.4986 = **18.6731 percentage points**. The three bottleneck cells contain 1,323 clean orders.

The weakest overall band is Evening (54.2256%), the weakest category is Fruits & Vegetables (62.8239%), and the weakest cluster is Andheri (64.9351%). The cluster average hides the much more severe Andheri evening result: 64.9351% overall versus 8.2627% in the evening. A cluster-level average combines different time periods and can conceal a concentrated cluster-by-time failure.

## B.2 Are the patterns real?

### Test 1 — Bottleneck orders versus all other orders

- **H0:** The mean delivery time for orders outside the three bottleneck cells is greater than or equal to the mean for orders inside those cells.
- **H1:** The mean delivery time for orders outside the three bottleneck cells is lower than the mean for orders inside those cells.
- **Alpha:** 0.05.
- Mean outside bottlenecks (a): 8.1374 minutes.
- Mean inside bottlenecks (b): 12.0907 minutes.
- Welch t-statistic: −52.8482; degrees of freedom: 1,676.2445.
- One-tailed p-value: 0.0000 as printed to four decimals (the underlying value is extremely small, not literally zero).
- **Decision:** Reject H0 because p < 0.05.

The sample provides strong evidence that orders outside the selected bottleneck cells have a lower mean delivery time. A Type I error would mean concluding that the other orders are faster in the population when they are not. The p-value overstates the strength of independent confirmation because the three cells were selected as the worst-performing cells using this same dataset; the comparison is therefore subject to post-selection bias and is not an independent coin-toss test.

### Test 2 — Thane versus Powai

- **H0:** The mean delivery time for Thane orders is greater than or equal to the mean for Powai orders.
- **H1:** The mean delivery time for Thane orders is lower than the mean for Powai orders.
- **Alpha:** 0.05.
- Mean Thane delivery time (a): 8.2602 minutes.
- Mean Powai delivery time (b): 8.3104 minutes.
- Welch t-statistic: −0.6139; degrees of freedom: 2,882.7790.
- One-tailed p-value: 0.2697.
- **Decision:** Do not reject H0 because p is greater than 0.05.

Thane's observed mean is slightly lower, but the test does not provide sufficient evidence at the 5% significance level that Thane is faster than Powai. Failing to reject H0 does not prove the clusters are equal. A Type II error would mean failing to detect a real population advantage for Thane when that advantage exists.

## B.3 Interpretation and limitations

The standard SLA measure is `on_time_pct`, where an order delivered in **10 minutes or less** is on time (`delivery_min <= 10`). The stricter measure `on_time_pct_strict` counts only orders delivered in **less than 10 minutes** (`delivery_min < 10`). The distinction matters because orders taking exactly 10 minutes count as on time under the stated SLA but not under the strict measure. Part A reports 77.9025% for the standard definition and 65.0905% for the strict definition.

The cell-level analysis identifies **where** the promise breaks, but it does not establish **why**. These are observational associations, not causal effects. A possible lurking variable is order size (`items`), which may vary across cluster-and-time cells and influence picking time. Rider availability and delivery distance are other plausible factors to examine in Part C.

**Data context:** The assignment dataset is synthetic and does not describe actual Blinkit store or delivery performance.
