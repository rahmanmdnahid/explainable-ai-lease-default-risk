# Data Dictionary and Feature Governance

| Field | Meaning / treatment |
|---|---|
| Account #, Agreement # | Identifiers; exclude from public repository and model predictors. |
| First Name, Last Name, Email Address | Direct identifiers; exclude. |
| Agreement Date | Origination date; used for cohort and follow-up. |
| Open?, Closed Date, Closed Reason | Post-origination status/outcome fields; not origination-time predictors. |
| Payment Terms | Categorical; B/W/M/S/D meanings were not verified. |
| Agreement Total Payment Amt | Scheduled periodic payment amount, not actual collected payments. |
| Agreement Amount | Agreement financial amount. |
| City, State | Geographic fields; State used categorically. |
| Dealer Name, Dealer ID | Dealer descriptors; raw IDs/names should not be public. |
| Original Cost | Cost/deployment measure; described in business context as money deployed to dealers. |
| Factor | Source field; meaning requires verification. |

Engineered fields included Origination_Year, Month_Sin, Month_Cos, Default_24M_Target, Event_Type/Event_Label, Followup_Days, and Followup_Months.

Candidate predictors: Agreement Amount, Agreement Total Payment Amt, Original Cost, State, Payment Terms, Dealer ID, Origination Year, Month Sin, Month Cos.

Agreement Amount and Original Cost were highly correlated (approximately 0.971 in the 24-month cohort; exact ratio 2.2 in a matched dealer sample). Avoid indiscriminately including both in one regularized specification.

Do not silently delete zero financial values or unverified state codes. Verify source meanings with authorized data owners.
