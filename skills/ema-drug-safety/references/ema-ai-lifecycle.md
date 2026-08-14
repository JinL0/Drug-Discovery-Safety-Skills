# EMA — AI Across the Medicinal Product Lifecycle

From the **EMA Reflection Paper on the use of AI in the medicinal product
lifecycle** (EMA/CHMP/CVMP/83833/2023, adopted 9 Sep 2024). A *reflection paper*
states principles for regulatory evaluation — **not binding law**. Local copy:
`reference_docs/ema/EMA_AI-reflection-paper_2024.pdf`.

## Risk-based approach (core principle)
EMA expects a **risk-based approach** to development, deployment, and performance
monitoring of AI/ML across the whole lifecycle. Two risk axes:
- **High patient risk** — errors affect human/animal safety.
- **High regulatory impact** — substantial effect on a regulatory decision (e.g.,
  the primary endpoint of a late-stage trial).

Risk depends on technology, data quality, **context of use, and the degree of
influence** the AI exerts on the decision — and can vary across the AI's own
lifecycle. **Regulatory scrutiny scales with risk/impact.** Where the benefit-
risk balance could be affected, **early regulatory interaction is advised**.

## Risk by lifecycle stage
- **Drug discovery** — usually *low regulatory impact* (poor performance only
  hurts the developer). But if results enter the regulatory evidence dossier, the
  higher non-clinical principles apply. Review models/datasets to mitigate bias
  against non-majority genotypes/phenotypes.
- **Non-clinical development** — SOPs and **GLP** (incl. OECD advisory documents
  on computerised systems / data integrity) extend to AI/ML; patient-safety-
  affecting uses (e.g., modelling that informs FIH design) need prospective
  testing and higher rigour.
- **Clinical trials** — must meet **ICH E6 GCP**. High-impact/high-risk uses may
  require full model architecture, dev/validation/test logs, training data, and
  pipeline in the dossier. **Pivotal trials:** mitigate overfitting/data leakage;
  **freeze and document** model + pre-processing pipeline in the SAP before
  database lock/unblinding; **incremental learning not accepted**; mid-trial
  changes need regulatory interaction; test on **prospective, representative data**.
- **Precision medicine** — AI influencing indication/posology is **high patient
  risk AND high regulatory impact**; require fall-back strategies for technical
  failure.
- **Product information** — generative language models produce plausible-but-wrong
  output; use only under **close human supervision** with QC before submission.
- **Manufacturing** — quality risk management (ICH Q8/Q9/Q10).
- **Post-authorisation / pharmacovigilance** — more flexibility may allow
  **incremental learning** for AE classification/signal detection, but the MAH
  remains responsible for validation/monitoring/documentation.

## Technical expectations (scaled to risk)
- **Data quality** — balanced, sufficiently large, representative training data;
  consider over-sampling rare populations; fully traceable documentation of
  sources, cleaning, imputation, annotation, augmentation (GxP); document
  representativeness, class imbalance, and unfair-outcome risk.
- **Train/validation/test discipline** — early train-test split; the hold-out
  **test set is used once**; revising a model after testing requires a **new
  independent test set**; guard against direct/indirect **data leakage**.
- **Generalizability / overfitting** — favour robustness (regularisation,
  drop-out, time-stratified sensitivity analyses). **Avoiding overfitting is of
  particular importance** for generalizability to future use.
- **Performance metrics** — use class-imbalance-insensitive metrics (e.g.,
  Matthews Correlation Coefficient); show cross-validation distributions;
  pre-define thresholds tied to context of use and risk.
- **Explainability / transparency** — prefer **interpretable models**; black-box
  acceptable only if developers substantiate that interpretable models
  underperform, with explainable-AI methods (**SHAP, LIME**, saliency/attention)
  and a monitoring/risk-management plan; discuss via EMA qualification/scientific
  advice.
- **Deployment & human oversight** — monitor drift/degradation vs thresholds.
  **Especially where there is no human-in-the-loop**, a system risk-management
  plan must define failure modes, consequences of wrong outputs, and how to
  suspend/decommission the model.

## GMLP, generative AI, sponsor responsibility
- Aligns with **Good Machine Learning Practice** governance (GxP extended to all
  data/models/algorithms) and the **trustworthy AI / ALTAI** ethical principles
  (human agency & oversight, technical robustness/safety, privacy/data
  governance, transparency, accountability, societal well-being, diversity/
  non-discrimination/fairness) — a **human-centric** approach.
- **Generative AI/LLMs** — particular risk of **memorisation** and re-
  identification (membership/inference/model-inversion attacks); overfitting
  increases memorisation; mandatory human review of plausible-but-wrong output.
- **Sponsor responsibility** — the **sponsor / MA applicant-holder / manufacturer**
  must ensure all algorithms, models, datasets, and pipelines are **fit for
  purpose** and compliant — standards **may be stricter than normal data-science
  practice**.
