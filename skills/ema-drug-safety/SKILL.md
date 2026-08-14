---
name: ema-drug-safety
description: >-
  Reason about EMA (European Medicines Agency) expectations for two areas: (1)
  the risk-based use of AI/ML across the medicinal product lifecycle per the EMA
  AI reflection paper (patient-risk vs regulatory-impact axes, data/validation/
  overfitting/transparency/human-oversight expectations, generative-AI caution),
  and (2) first-in-human / early clinical trial risk mitigation (MABEL, PAD,
  starting dose, dose escalation, sentinel dosing, stopping rules). Use for
  EU-facing AI-in-development questions or FIH trial design. Guidance only — not
  legal, medical, or regulatory advice.
license: MIT
---

# EMA Drug Safety (AI lifecycle + First-in-Human)

Grounded in two EMA documents (local copies in `reference_docs/ema/`; full
citations in `citations/bibliography.md`):

- **AI reflection paper** — *Reflection paper on the use of AI in the medicinal
  product lifecycle* (EMA/CHMP/CVMP/83833/2023, adopted **Sep 2024**). A
  *reflection paper* = principles for regulatory evaluation, **not binding law**.
- **FIH guideline** — *Strategies to identify and mitigate risks for first-in-
  human and early clinical trials with IMPs*, Rev.1 (EMEA/CHMP/SWP/28367/07,
  effective **Feb 2018**).

> **Scope & disclaimer.** Informational guidance only. **Not** legal, medical, or
> regulatory advice; does not replace qualified regulatory-affairs / toxicology
> review or EMA scientific advice.

## When to use it

- An AI/ML model is used somewhere in EU medicines development and the user asks
  how much EMA scrutiny/evidence it needs → **Track 1**.
- The user is designing a **first-in-human / early-phase** trial and asks about
  starting dose, escalation, sentinel dosing, or stopping rules → **Track 2**.

## Track 1 — AI across the lifecycle (risk-based)

1. Place the use on **two risk axes**: **patient risk** (affects safety) and
   **regulatory impact** (affects a regulatory decision, e.g., a pivotal-trial
   endpoint). Scrutiny scales with both; if the benefit-risk balance could be
   affected, advise **early EMA interaction**.
2. Locate it in the **lifecycle stage** — drug discovery is usually *low
   regulatory impact* (unless results enter the regulatory dossier); non-clinical,
   clinical, precision medicine, product information, manufacturing, and
   pharmacovigilance carry more.
3. Check the **technical expectations** proportional to risk: representative data
   & documented provenance; disciplined train/validation/**single-use test set**;
   overfitting/data-leakage controls; class-imbalance-robust metrics; preference
   for **interpretable models** (black-box only if justified, with SHAP/LIME +
   monitoring); drift monitoring and a risk-management plan where there is **no
   human-in-the-loop**.
4. Apply the hard rules for **pivotal trials**: model + pipeline **frozen and
   documented** in the SAP before database lock; **no incremental learning**;
   test on **prospective, representative data**.
5. Flag **generative AI/LLM** caution (memorisation/hallucination → mandatory
   human review) and the **sponsor's responsibility** that all models/data/
   pipelines are fit for purpose (standards may exceed normal data-science
   practice).

See `references/ema-ai-lifecycle.md`.

## Track 2 — First-in-human dose & trial safety

1. Use **integrated nonclinical data** (PD/PK/TK/tox, exposure-effect) — expected
   **exposure** matters more than nominal dose.
2. Derive candidate starting doses from **NOAEL**, **MABEL** (from PD/receptor-
   occupancy data), and **PAD**; for healthy volunteers keep exposure **below the
   PAD** unless justified; apply **safety factors** for novelty/steepness/
   uncertainty. Use the most conservative anchor when uncertainty is high.
3. Pre-define **dose escalation** (max fold-increase, max cohorts; smaller steps
   with non-linear PK), a **maximum exposure** cap (MTD approach is inappropriate
   in healthy volunteers), **sentinel dosing** (first dose to a single subject),
   and **unambiguous stopping rules** at subject/cohort/escalation/trial levels.

See `references/ema-fih-risk-mitigation.md`.

## Output format
Return: **track**, **risk placement** (Track 1) or **dose anchors + safeguards**
(Track 2), **specific EMA expectations triggered** (with citation), **gaps**, and
a **route-to-EMA-interaction / human-expert** note where warranted.

## Guardrails
- Note that the reflection paper is non-binding principle, not law.
- Never output a FIH starting dose as a final decision — it requires integrated
  expert review; present the method and anchors.
- Prefer the conservative anchor and earlier stopping rule under uncertainty.
