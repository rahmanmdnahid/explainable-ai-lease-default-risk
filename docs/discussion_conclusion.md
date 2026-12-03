# Discussion and Conclusion

Four findings emerged: (1) CatBoost did not generalize to the 2024 test cohort; (2) state and dealer distributions shifted substantially; (3) the matched 2024 cohort showed higher post-24-month six-month charge-off odds than 2023, with adjusted OR about 4.33; and (4) competing closures formed a substantial share of outcomes and should be explicitly modeled.

The explainability analysis showed that a feature can strongly influence model predictions without improving out-of-time ranking. Dealer ID ranked highly by SHAP but had negative ROC-AUC permutation importance on test.

Practical implications include chronological validation, distribution monitoring, careful handling of unseen categories, competing-risk methods, separate assessment of calibration and discrimination, and avoiding deployment without reliable out-of-time evidence.

The principal contribution is an integrated framework combining predictive modeling, temporal validation, competing-risk estimation, dealer-adjusted association analysis, and explainability for lease-to-own financial risk. The results are observational and do not establish causality.
