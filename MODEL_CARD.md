# Model Card — Aged Care Demand Risk Classifier

## Model Details

| | |
|---|---|
| **Model name** | XGBoost Demand Risk Classifier (v1.0) |
| **Model type** | Gradient Boosted Trees (XGBoost) |
| **Task** | Multiclass classification — Low / Medium / High demand risk |
| **Geography** | SA2 regions, Australia |
| **Companion model** | Prophet — quarterly recipient demand forecasting |
| **Date trained** | 2026 |
| **Author** | Firoz Mahmud, Department of Social Services |

---

## Training Data

| | |
|---|---|
| **Sources** | ABS SEIFA 2021, ABS Regional Population by Age, ABS Remoteness Structure (ASGS 2021), AIHW GEN Aged Care Data |
| **Geographic level** | SA2 aggregate — no individual-level records |
| **Licence** | CC BY 4.0 (all sources) |
| **Target derivation** | Rule-based label combining projected 65+ population growth, service gap score (residential beds + Home Care Packages per 1,000 elderly vs national benchmark), and IRSD socio-economic disadvantage score |

---

## Performance

Refer to `notebooks/05_modelling.ipynb` for full output, including:

- 5-fold stratified cross-validation accuracy
- Macro AUC (one-vs-rest)
- Confusion matrix
- SHAP feature importance (bar + beeswarm plots)

Performance metrics are computed at run time on real ABS/AIHW data and will
vary depending on the most recent data release used.

---

## Intended Use

✅ **Appropriate uses:**
- Regional aged care infrastructure and workforce planning
- Budget allocation prioritisation across SA2 regions
- Identifying SA2 regions for further investigation or service gap analysis

❌ **Inappropriate uses:**
- Individual aged care eligibility assessments
- Provider performance benchmarking or ratings
- Any decision that reduces services to a region based on its risk score
- Use as the sole basis for funding decisions without human review

---

## Ethical Considerations

| Consideration | Approach |
|---|---|
| **Privacy** | All data aggregated at SA2 level — no individual records used |
| **Bias** | IRSD reflects structural, systemic disadvantage — not a property of individuals or communities. Model outputs should not be used to justify reducing services in low-scoring areas |
| **Fairness** | Remote and Indigenous communities may be systematically under-served by current infrastructure; a "High risk" classification should prompt **increased** investment, not reallocation away |
| **Transparency** | SHAP values are provided for every prediction; this model card documents known limitations |
| **Equity monitoring** | Risk classifications should be reviewed alongside remoteness category and IRSD decile to ensure disadvantaged regions are not overlooked |

---

## Limitations

- **Geographic granularity:** SA2-level analysis does not capture sub-SA2 variation (e.g. specific suburbs or facilities within a large regional SA2)
- **Supply data lag:** AIHW provider and bed data may be 1–2 years behind the current financial year
- **Projection assumptions:** Population projections use ABS Series B (medium growth) state-level ratios applied to SA2 baselines; actual growth may vary with migration patterns, policy changes, and regional economic conditions
- **No workforce modelling:** This model does not account for aged care workforce supply constraints, which is a separate and significant driver of actual service capacity
- **Static benchmark:** The national benchmark for residential beds and Home Care Packages per 1,000 elderly is held constant; it does not adjust for regional cost-of-care differences
- **Policy text corpus:** The NLP analysis (Notebook 06) uses a curated selection of public policy statements; for production use, full-text extraction from Royal Commission and DSS Annual Report PDFs is recommended for more nuanced topic and sentiment trends

---

## Recommendations for Responsible Use

1. Always review High-risk classifications alongside IRSD decile and remoteness category before making funding decisions
2. Refresh underlying ABS and AIHW data annually as new releases become available
3. Treat model outputs as one input among several in a broader planning process — not a sole decision-making tool
4. Re-validate the rule-based risk labelling thresholds periodically against actual service outcomes
