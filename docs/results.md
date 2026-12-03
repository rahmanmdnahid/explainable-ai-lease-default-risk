# Results

## Dataset audit
- Original records: 68,655
- Survival records: 68,617
- Invalid date records excluded: 38
- Same-day closures retained: 898
- Fixed 24-month cohort: 39,076

## Survival event distribution
| Event | Count | Percentage |
|---|---:|---:|
| Charge-off | 13,377 | 19.495% |
| Competing closure | 32,057 | 46.719% |
| Right-censored | 23,183 | 33.786% |

## 24-month target
9,255 charge-offs (23.68%) and 29,821 no observed charge-offs (76.32%) among 39,076 eligible agreements. The latter category includes competing closures.

## Predictive model
Validation CatBoost: ROC-AUC 0.6005; PR-AUC 0.3134; Brier 0.2458; precision 0.2873 and recall 0.6794 at threshold 0.50. Training ROC-AUC was 0.7476, indicating overfit.

2024 test CatBoost: ROC-AUC 0.5174; PR-AUC 0.0900; Brier 0.2146; log loss 0.6135; mean predicted risk 0.4219 versus observed prevalence 0.0788. No-skill baselines: ROC-AUC 0.50, PR-AUC 0.0788, Brier 0.0726, log loss 0.2758. The model did not demonstrate useful out-of-time discrimination.

Sigmoid calibration improved Brier to 0.0953 and log loss to 0.3495, but mean predicted risk remained 0.2136 versus observed prevalence 0.0788; ROC-AUC and PR-AUC did not change.

## Distribution shift
Train-to-test total variation distance: State 0.3271; Dealer ID 0.7159. Five unseen state categories and 113 unseen dealer categories appeared in test. Agreement Amount and Original Cost SMD were -0.3464; scheduled payment SMD -0.2442. These are observed differences, not proof of cause.

## Matched post-24-month cohort
| Cohort | N | Charge-offs | Rate |
|---|---:|---:|---:|
| 2023 | 1,051 | 50 | 4.76% |
| 2024 | 1,356 | 257 | 18.95% |

Unadjusted OR approximately 4.68; dealer-stratified MH OR approximately 4.49; adjusted regularized logistic OR approximately 4.33. Bootstrap 95% CI approximately 3.23–6.09. These are observational associations in a selected matched cohort, not causal effects.

## Aalen–Johansen cumulative incidence
| Follow-up | Charge-off CIF | Competing closure CIF |
|---|---:|---:|
| 3 months | 0.094% | 15.842% |
| 6 months | 0.968% | 20.781% |
| 12 months | 4.312% | 44.213% |
| 18 months | 12.036% | 58.347% |
| 24 months | 21.651% | 59.252% |
| 36 months | 37.871% | 59.672% |

Longer horizons have small risk sets and require caution.

## Explainability
SHAP ranked Dealer ID and State as highly influential in the fitted model. Permutation importance ranked State highest on test, while Dealer ID had negative ROC-AUC permutation importance (-0.0131). Model influence is not equivalent to out-of-time predictive usefulness.
