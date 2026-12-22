# Blinkit: Where is the 10-minute delivery promise breaking, and what should operations fix first?

## Executive assessment

The problem is not uniform across Mumbai and Bengaluru. It is concentrated in specific micro-markets and time windows.

Based on the four-week sample, I would focus management attention on three areas:

1. **Andheri, Mumbai – Evening:** A severe fulfilment breakdown.
2. **Koramangala, Bengaluru – Evening:** A significant peak-hour capacity or execution problem.
3. **Whitefield, Bengaluru – Lunch:** A separate daytime bottleneck that should not be overlooked.

The important operational question is not simply how to get more delivery riders. It is how to reduce the total time between order placement and customer delivery.

*The dataset is synthetic, so these are assignment findings, not verified Blinkit business performance.*

## 1. Where is the problem?

| Location | Orders | Delivered within 10 min | Average delivery time |
|---|---:|---:|---:|
| Andheri – Evening | 472 | 8.26% | 13.64 min |
| Koramangala – Evening | 484 | 30.58% | 11.81 min |
| Whitefield – Lunch | 367 | 51.50% | 10.47 min |
| Powai – Evening | Not provided | 70.17% | Not provided |

The contrast is particularly striking in Andheri: fewer than 1 in 10 orders meet the promise during the evening period.

**My interpretation:** Andheri deserves a root-cause investigation rather than a generic city-wide rider deployment. Koramangala needs a peak-hour capacity and dispatch review. Whitefield requires a different intervention because its weakness occurs at lunchtime.

## 2. Three fixes I would implement first

I would not start by deploying more riders across both cities. That could increase costs without fixing the actual bottleneck.

### Fix 1: Redesign Andheri's dark-store fulfilment process

Andheri's performance is too poor to assume that rider availability alone explains the problem.

Investigate four stages:
- Order acceptance to picking start.
- Picking completion to packing completion.
- Packing completion to rider allocation.
- Rider allocation to customer delivery.

**Operational intervention:** Introduce real-time order queue monitoring, separate picking and packing responsibilities during peak periods, pre-position fast-moving inventory, and identify stores with recurring dispatch backlogs.

The objective is to identify exactly where the additional minutes are accumulating.

### Fix 2: Introduce demand-led capacity planning

Target Andheri and Koramangala during evening peaks, and Whitefield during lunch.

Use:
- Orders expected per 15-minute interval.
- Average picking and packing workload.
- Rider availability by micro-zone.
- Delivery distance and traffic conditions.

**Operational intervention:** Introduce dynamic workforce scheduling, rider staging and workload balancing across nearby fulfilment locations.

Measure rider utilisation alongside on-time delivery. More riders are not automatically better if the real constraint is picking or dispatch.

### Fix 3: Optimise inventory, picking and last-mile allocation

The Fruits & Vegetables category has an on-time rate of 62.82%, the lowest among categories in the dataset.

This deserves attention because fresh-product orders may involve additional selection and quality-check steps, although the dataset does not establish that as the cause.

**Operational intervention:** Improve inventory accuracy, shelf-location mapping, picking travel, nearest suitable fulfilment allocation, and test smaller delivery zones where customer coverage remains commercially viable.

## 3. How I would measure success

| KPI | What management should monitor |
|---|---|
| 10-minute SLA attainment | Primary customer promise |
| Order picking time | Store productivity |
| Packing-to-dispatch time | Dispatch efficiency |
| Rider waiting time | Resource utilisation |
| Average delivery distance | Last-mile efficiency |
| Cancellation rate | Customer impact |
| Cost per delivered order | Commercial sustainability |

Measure each stage separately. Otherwise, an improvement in rider speed could hide worsening store productivity.

## 4. My 30-day execution plan

1. **Days 1–7: Diagnose** — Conduct a store-level time-and-motion study in Andheri and Koramangala.
2. **Days 8–15: Pilot** — Introduce revised store staffing, picking and dispatch processes in selected locations.
3. **Days 16–23: Optimise** — Test dynamic rider deployment and nearest-store allocation. Address Whitefield lunchtime separately.
4. **Days 24–30: Validate** — Compare pilot and control locations on SLA, cost, customer experience and productivity.

## 5. What I would tell the COO

# Fix the fulfilment engine, not just the delivery fleet.

Blinkit's 10-minute promise depends on:
1. Right inventory, ready to pick.
2. Right workforce, available at the right time.
3. Right rider, dispatched through the shortest feasible route.

My first move would be to investigate Andheri, then run targeted capacity and fulfilment pilots in the affected micro-markets.

### One important analytical qualification

The cleaning code replaces impossible delivery times above 90 minutes and distances above 10 km with median values. This can suppress extreme delays and distort the picture of the worst-performing orders.

I would validate the findings against unaltered operational records before making major investment decisions.

**Bottom line:** The biggest opportunity is reducing wasted time across picking, packing, dispatch and last-mile delivery, with interventions tailored to each micro-market.
