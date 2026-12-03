# Research Methodology

## Design and data
Retrospective observational study of lease-to-own agreements originating June 22, 2018–October 31, 2026. Observation cutoff: November 2, 2026, derived from the latest recorded closure date; the export timestamp was not independently verified.

Original records: 68,655. Thirty-eight invalid closure-date sequences were excluded from survival analysis, leaving 68,617. Legitimate same-day closures were retained (898: 2 charge-offs and 896 competing closures).

## Closure mapping
2 Returned; 3 Went full paid term; 5 Request pick up; 6 Repossess; 8 Stolen; 9 Charged off; 10 Early buyout; blank Still open.

## Survival events
- Charge-off: reason code 9.
- Competing closure: any other specified closure reason.
- Right-censored: no observed closure by the observation cutoff.

| Event | Count | Percentage |
|---|---:|---:|
| Charge-off | 13,377 | 19.495% |
| Competing closure | 32,057 | 46.719% |
| Right-censored | 23,183 | 33.786% |

## Primary predictive outcome
Charge-off within 24 exact calendar months of origination: 1 for charge-off on or before the anniversary; 0 for no observed charge-off within 24 months. The negative class includes competing closures and is not equivalent to successful repayment.

Eligible cohort: 39,076; positives 9,255 (23.68%); negatives 29,821 (76.32%).

## Chronological evaluation
| Cohort | Period | Rows | Positives | Prevalence |
|---|---|---:|---:|---:|
| Training | 2018–2022 | 18,873 | 5,986 | 31.72% |
| Validation | 2023 | 10,225 | 2,483 | 24.28% |
| Test | Jan 1–Nov 2, 2024 | 9,978 | 786 | 7.88% |

Candidate origination-time predictors included agreement amount, scheduled payment amount, original cost, state, payment terms, dealer category, origination year, and cyclic month encodings. Direct identifiers and post-origination outcomes were excluded.

## Competing-risk method
Aalen–Johansen cumulative incidence estimation treated charge-off and other closures as distinct event types. Tail estimates with small risk sets were interpreted cautiously. Follow-up month horizons used an approximate 30.4375-day month; the primary 24-month target used exact calendar anniversaries.

## Matched post-24-month comparison
January–April 2023 and 2024 agreements with common dealers and sufficient follow-up were compared for charge-off during the six months after the first 24 months. Matched sample: 2,407 agreements across 13 dealers. 2023: 50/1,051 (4.76%); 2024: 257/1,356 (18.95%). Methods included dealer-stratified CMH and regularized logistic regression, with bootstrap and leave-one-group-out sensitivity analyses.

## Explainability
SHAP described feature contributions to fitted predictions; permutation importance assessed the effect of feature disruption on 2024 test performance. Neither establishes causality.
