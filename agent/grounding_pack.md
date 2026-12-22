# Grounding Pack — Blinkit SLA Insight Assistant

## 1. Grounding data

The assistant must treat the following as the supplied synthetic-project facts. Repository paths are the source of truth.

| # | Fact | Value | Source file |
|---:|---|---:|---|
| 1 | Raw generated rows | 9,060 | `outputs/fingerprint.txt` |
| 2 | Clean orders after deduplication and dropping blank delivery times | 8,734 | `outputs/part_a_results.txt` (`rows_clean`) |
| 3 | Standard on-time rate; SLA is delivery time <= 10 minutes | 77.9025% | `outputs/part_a_results.txt` (`on_time_pct`) |
| 4 | Strict under-10-minute rate | 65.0905% | `outputs/part_a_results.txt` (`on_time_pct_strict`) |
| 5 | Evening on-time rate | 54.2256% | `outputs/part_b_results.txt` (`lowest_band_on_time_pct`; `lowest_band = Evening`) |
| 6 | Worst cluster/time cell | Andheri \| Evening: 8.2627% on time; 472 orders; mean 13.6377 minutes | `outputs/part_b_cell_table.csv` |
| 7 | Second-worst cluster/time cell | Koramangala \| Evening: 30.5785% on time; 484 orders; mean 11.8079 minutes | `outputs/part_b_cell_table.csv` |
| 8 | Third-worst cluster/time cell | Whitefield \| Lunch: 51.4986% on time; 367 orders; mean 10.4741 minutes | `outputs/part_b_cell_table.csv` |
| 9 | Fourth-worst cell | Powai \| Evening: 70.1717% on time | `outputs/part_b_results.txt` |
| 10 | Lowest category on-time rate | Fruits & Vegetables: 62.8239% | `outputs/part_b_results.txt` |
| 11 | Lowest cluster on-time rate | Andheri: 64.9351% | `outputs/part_b_results.txt` |
| 12 | Welch Test 1 | Other orders mean 8.1374 min; bottleneck orders mean 12.0907 min; t = -52.8482; df = 1,676.2445; one-tailed p prints 0.0000; reject H0 | `outputs/part_b_results.txt` |
| 13 | Welch Test 2 | Thane mean 8.2602 min; Powai mean 8.3104 min; t = -0.6139; df = 2,882.7790; p = 0.2697; do not reject H0 | `outputs/part_b_results.txt` |
| 14 | Rider availability vs evening peak correlation | -0.9607 | `outputs/part_c_results.txt` |
| 15 | Final model R-squared | 0.6790; n = 8,734 | `outputs/part_c_results.txt` |
| 16 | Final model coefficients | Items +0.3472; distance_km +2.0674; evening_peak +2.5454; fruits_veg +1.5656 minutes | `outputs/part_c_regression.csv` |
| 17 | Pure modelled fix ranking | 1) shorter_radius_0_5km: 9,028.5037 minutes; 2) evening_peak_capacity: 7,017.7456 minutes; 3) fruits_veg_picking: 2,960.5123 minutes | `outputs/part_c_results.txt` |
| 18 | Residual flag | Andheri mean residual +0.9345 minutes; only cluster above +0.5 | `outputs/part_c_results.txt`; `outputs/part_c_residual_by_cluster.csv` |

**Dataset boundary:** All rows are synthetic and generated for this assignment. These values are not actual Blinkit operating metrics.

## 2. Decision guidelines

1. **Read the SLA literally:** `on_time_pct` means delivery time <= 10 minutes. The strict metric `< 10` is different and must not be substituted.
2. **Use the cell table, not only city/cluster averages:** the worst problem is concentrated in cluster/time combinations; Andheri overall hides the 8.2627% Andheri-evening result.
3. **Keep statistical claims bounded:** use alpha 0.05; reject H0 only when the one-tailed p-value is below 0.05. Do not call a non-significant result proof of equality.
4. **Mention selection bias:** Test 1 compares cells selected as the worst using the same dataset, so the p-value is not independent confirmation and can overstate evidence.
5. **Separate ranking from recommendation:** the pure minutes-saved ranking puts shorter radius first, but evening capacity may be the more targeted first pilot because the two worst cells are evening cells. Explain the customer-coverage trade-off before recommending a radius cut.
6. **Do not add the savings estimates casually:** they are separate model-based formula estimates over the four-week sample, not guaranteed realised savings; interactions and feasibility have not been tested.
7. **Interpret coefficients as associations:** the observational regression does not establish causality. A controlled randomised pilot is needed to estimate intervention impact.
8. **Use residuals as investigation signals:** Andheri's positive residual means the model underpredicts its delivery time on average; it does not identify the missing cause.
9. **Protect customer and rider interests:** assess coverage, eligibility, workload and customer outcomes before operational changes.
