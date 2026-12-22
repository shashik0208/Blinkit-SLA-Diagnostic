# Executive Memo

**To:** Regional Operations Director  
**From:** Operations Analytics  
**Date:** 5 January 2027  
**Subject:** Prioritising action on the 10-minute delivery SLA

**Problem.** The synthetic four-week dataset shows a 77.9025% on-time rate (delivery in <= 10 minutes) across 8,734 clean orders. Performance is not uniform: Andheri Evening is just 8.2627% on time, while Koramangala Evening is 30.5785%. A single overall average conceals these concentrated failures.

**Challenge.** The extract required deduplication, correction of implausible values and removal of blank delivery times. The bottleneck-versus-rest Welch test is statistically significant, but the three weakest cells were selected from the same data, so its p-value overstates independent confirmation. Regression explains 67.90% of delivery-time variation, not causation; Andheri still has a +0.9345-minute mean residual, so a cluster-specific cause remains unknown.

**Resolution.** The pure modelled ranking is: reduce average distance by 0.5 km (9,028.5037 estimated minutes saved), add evening capacity (7,017.7456), then improve fruits-and-vegetables picking (2,960.5123). I recommend an evening-capacity pilot first because the two worst cells are evening cells; assess coverage and customer eligibility before any radius reduction. The estimates are formula-based, not guaranteed savings. **Next step:** the Regional Operations Director should appoint the City Operations Leads to design a randomised evening-capacity pilot and pre-register its success metric by 5 January 2027. Cause unknown pending the test and Andheri investigation.

*All figures describe the assignment's synthetic dataset, not actual Blinkit operations.*
