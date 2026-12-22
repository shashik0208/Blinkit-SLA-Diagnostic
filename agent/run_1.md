# Blinkit 10-minute SLA: Where is it breaking and what should operations fix first?

## Executive answer

The synthetic four-week dataset shows that Blinkit's 10-minute delivery SLA problem is concentrated in evening operations, particularly Andheri in Mumbai and Koramangala in Bengaluru.

The most critical finding is Andheri during the evening, where only **8.26%** of orders meet the 10-minute SLA. Koramangala evening is the second major bottleneck, with only **30.58%** on-time delivery.

Across the dataset, the overall on-time rate is **77.90%**, meaning approximately 22.10% of orders miss the SLA.

My recommendation is to prioritise evening capacity first, investigate Andheri-specific operational issues, and then test picking improvements for Fruits & Vegetables.

These are synthetic project results, not actual Blinkit operating metrics.

## 1. Where exactly is the SLA breaking?

| Cluster/time cell | Orders | On-time delivery | Average delivery |
|---|---:|---:|---:|
| Andheri – Evening | 472 | 8.26% | 13.64 min |
| Koramangala – Evening | 484 | 30.58% | 11.81 min |
| Whitefield – Lunch | 367 | 51.50% | 10.47 min |
| Powai – Evening | Fourth-worst cell | 70.17% | Not quoted |

Evening is the dominant problem period, with 54.23% on-time delivery. Andheri's overall cluster on-time rate is 64.94%; its evening performance falls to 8.26%. Koramangala is another major evening bottleneck. Fruits & Vegetables has the lowest category on-time rate at 62.82%.

## 2. Statistical evidence

| Test | Result | Interpretation |
|---|---|---|
| Other orders vs bottleneck orders | 8.14 vs 12.09 min | Significant difference |
| Thane vs Powai | 8.26 vs 8.31 min | Not statistically significant |

For the first Welch test, the one-tailed p-value rounds to 0.0000, so the null hypothesis is rejected at the 5% level. However, bottleneck cells were selected using the same dataset, creating post-selection bias; this is not independent confirmation.

For the second test, p = 0.2697. We do not reject the null hypothesis; this does not prove the two groups are identical.

## 3. Regression findings

The final model has **R-squared = 0.6790** across **8,734** clean orders.

| Predictor | Associated delivery-time increase |
|---|---:|
| Evening peak | +2.5454 min |
| Distance (per km) | +2.0674 min |
| Fruits & Vegetables | +1.5656 min |
| Each additional item | +0.3472 min |

Rider availability and evening peak have a correlation of **-0.9607**. This is a strong negative association, not proof that rider shortages cause delays. Regression coefficients are associations, not causal effects.

## 4. Three interventions

### Modelled savings ranking

| Rank | Intervention | Estimated minutes saved |
|---:|---|---:|
| 1 | Shorter delivery radius (0.5 km) | 9,028.50 |
| 2 | Evening peak capacity | 7,017.75 |
| 3 | Fruits & Vegetables picking | 2,960.51 |

These are formula-based estimates across the four-week sample, not guaranteed savings or financial forecasts.

### Recommended operational pilot order

1. **Evening capacity optimisation — Andheri and Koramangala.** Test targeted peak-hour capacity deployment, monitor backlog and utilisation, and measure each cluster separately. Both worst-performing cells occur during evening operations.
2. **Delivery radius optimisation — worst-performing clusters.** Test a 0.5 km shorter-radius scenario while measuring customer coverage, eligibility, geographic equity and order volume.
3. **Fruits & Vegetables picking optimisation — relevant high-volume clusters.** Analyse picking and packing time, test dedicated processes and review availability/substitution workflows.

The recommended pilot order differs from the model's pure savings ranking. The radius intervention has the highest estimated savings but a customer-coverage trade-off.

## 5. Andheri residual

Andheri's average residual is **+0.9345 minutes**, the only cluster above +0.5 minutes. A positive residual means the model underpredicts actual delivery time. Store processing, local operating constraints and dispatch are possible investigation hypotheses, not established causes.

## 6. Next steps

Validate the Andheri and Koramangala baselines, design a controlled evening-capacity pilot, compare treatment and control shifts, then assess radius and picking experiments separately. Monitor 10-minute SLA attainment, mean/median delivery time, backlog, order volume, rider utilisation, picking time, cancellations and customer coverage.

**Leadership message:** Treat this as a cluster-and-time-specific operational problem, not a uniform city-wide issue. Andheri evening is the most urgent hotspot, followed by Koramangala evening. The analysis gives a direction for action, not proof of intervention effectiveness. The underlying dataset is synthetic and observational; a controlled experiment is essential before operational rollout.
