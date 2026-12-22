# Part D — Baseline vs guided AI evaluation and claim verification

## 1. Experiment setup

**Prompt used in both runs:** “Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and what should operations fix first?”

- **Baseline run:** Prompt asked in a fresh conversation without the agent specification or grounding pack.
- **Guided run:** Agent specification and grounding pack supplied before asking the same prompt.
- **Evaluation basis:** Project outputs and the supplied grounding pack. The dataset is synthetic; results are not verified Blinkit operating metrics.

## 2. Comparison

| Evaluation dimension | Baseline run | Guided run |
|---|---|---|
| Hotspot identification | Correctly identifies Andheri evening, Koramangala evening and Whitefield lunch | Same three cells, with more supporting context |
| Numeric evidence | Gives the three hotspot figures and F&V category rate | Adds overall SLA, band and cluster rates, test statistics, regression coefficients, savings and residual |
| Statistical interpretation | Does not discuss Welch tests | Explains both tests and the post-selection caveat |
| Regression | Omits regression model and coefficients | Reports R², coefficients and rider/evening correlation |
| Intervention ranking | Proposes operational ideas, but no formula-based ranking | Reports modelled savings ranking separately from recommended pilot order |
| Operational creativity | Detailed process-stage investigation and a 30-day plan | More directly tied to the supplied model and evidence |
| Unsupported specificity | Adds process changes and a fixed 30-day sequence not tested by the dataset | Some prioritisation still involves managerial judgement rather than causal proof |
| Data limitations | Flags median imputation of extreme values | Flags synthetic/observational limitations and post-selection bias |

## 3. Claim verification log

| # | Claim | Expected project evidence | Assessment |
|---:|---|---|---|
| 1 | Andheri evening has 472 orders, 8.2627% on-time and 13.6377 min mean delivery | `outputs/part_b_cell_table.csv`; `outputs/part_b_results.txt` | Verified against supplied Part B results |
| 2 | Koramangala evening has 484 orders, 30.5785% on-time and 11.8079 min mean delivery | `outputs/part_b_cell_table.csv`; `outputs/part_b_results.txt` | Verified against supplied Part B results |
| 3 | Whitefield lunch has 367 orders, 51.4986% on-time and 10.4741 min mean delivery | `outputs/part_b_cell_table.csv`; `outputs/part_b_results.txt` | Verified against supplied Part B results |
| 4 | Overall on-time rate is 77.9025% | `outputs/part_a_results.txt` | Verified; SLA definition is delivery time <= 10 minutes |
| 5 | Evening on-time rate is 54.2256%; F&V is 62.8239% | `outputs/part_b_results.txt` | Verified against supplied Part B results |
| 6 | First Welch test: means 8.1374 vs 12.0907, one-tailed p rounds to 0.0000 | `outputs/part_b_results.txt` | Verified; reject H0 at 5%, with post-selection caveat |
| 7 | Thane vs Powai test p = 0.2697 | `outputs/part_b_results.txt` | Verified; fail to reject H0, not proof of equality |
| 8 | Rider availability/evening peak correlation is -0.9607 | `outputs/part_c_results.txt` | Verified; association only |
| 9 | Final model R² = 0.6790, n = 8,734 | `outputs/part_c_results.txt` | Verified against supplied Part C results |
| 10 | Modelled savings: radius 9,028.5037; evening capacity 7,017.7456; F&V picking 2,960.5123 minutes | `outputs/part_c_results.txt` | Verified as formula-based sample estimates, not guaranteed savings |
| 11 | Andheri residual is +0.9345 and is the only cluster above +0.5 | `outputs/part_c_results.txt`; `outputs/part_c_residual_by_cluster.csv` | Verified against supplied Part C results |

## 4. AI defects and limitations observed

### Baseline run

1. **Evidence omission:** It does not surface the Welch tests, regression model, coefficient estimates, R² or formula-based savings ranking. This makes its intervention priorities harder to audit.
2. **Unsupported operational diagnosis:** It suggests dark-store fulfilment breakdowns, picking/packing delays, dispatch backlogs and fresh-product quality checks. These are plausible hypotheses, but the supplied dataset does not contain stage-level timestamps to establish them.
3. **Unvalidated execution plan:** Its 30-day schedule is an AI-generated proposal, not a timeline derived from the analysis or an approved operating plan.
4. **Data-quality warning needs context:** It correctly notes median replacement of impossible delivery times above 90 minutes and distances above 10 km, but the size and impact of this treatment should be quantified before claiming how much it changes the result.

### Guided run

1. **Recommendation is not causal proof:** Evening capacity is recommended first because the worst cells are evening cells, but the observational regression does not prove that adding riders or capacity will improve SLA.
2. **Savings estimates can be misread:** The modelled minutes-saved figures are formula-based estimates over the sample. They should not be presented as guaranteed operational savings or financial benefits.
3. **Missing uncertainty in coefficient presentation:** The executive answer gives point estimates but does not show confidence intervals or a discussion of model diagnostics.
4. **Post-selection issue remains:** The first Welch comparison selects bottleneck cells and tests them in the same dataset; the result is descriptive, not independent confirmation.

### Shared limitations

- Both runs rely on synthetic data and cannot validate real Blinkit performance.
- Neither can identify actual root causes without stage-level operational data.
- Neither should recommend a live rollout without a controlled pilot and customer/cost guardrails.

## 5. Overall evaluation

The guided run is more reliable for an evidence-based executive decision because it uses the supplied statistical and regression results, distinguishes estimated savings from management prioritisation, and states important limitations. The baseline run is useful for generating operational hypotheses and a possible diagnostic plan, but those ideas require validation. The best workflow combines the guided run's numerical discipline with the baseline run's process-oriented questions, while clearly labelling hypotheses and obtaining human approval before action.

## 6. Reproducibility note

The baseline and guided responses are recorded in `agent/baseline_run.md` and `agent/run_1.md`. This evaluation uses the outputs and values supplied in the project conversation. Re-check the listed CSV/text files in the repository before final submission, and update any claim if the actual committed outputs differ.
