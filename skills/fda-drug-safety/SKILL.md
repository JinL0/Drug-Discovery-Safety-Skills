---
name: fda-drug-safety
description: >-
  Assess drug-discovery and early-development safety questions against U.S. FDA
  expectations, with special attention to AI/ML models used to support
  regulatory decisions. Use when a user asks how a compound, assay, dataset, or
  AI model would be viewed for safety/nonclinical/IND readiness, needs a
  risk-based credibility assessment, or wants a drug-safety decision flowchart.
  Guidance only — not legal or regulatory advice.
license: MIT
---

# FDA Drug-Discovery Safety

## What this skill does

This skill helps you reason about **drug-discovery and early-development safety**
the way a U.S. FDA reviewer would frame it, and — when an AI/ML model informs a
safety or regulatory conclusion — how to establish that model's **credibility**
using a risk-based framework.

It is grounded primarily in:

- **FDA draft guidance — "Considerations for the Use of Artificial Intelligence
  to Support Regulatory Decision-Making for Drug and Biological Products"**
  (CDER/CBER/CDRH/CVM, January 2025). This is the local source document stored
  in `reference_docs/` (not distributed with this repo — see the README).
- General FDA nonclinical / IND-enabling safety expectations that draw on the
  ICH safety guideline family (S-series, M3).

> **Scope & disclaimer.** This skill produces *informational guidance* to help
> teams organize their thinking and documentation. It is **not** legal, medical,
> or regulatory advice, and it does not substitute for review by qualified
> regulatory-affairs and toxicology professionals or for direct engagement with
> a health authority.

## When to use it

Trigger this skill when a user:

- Asks whether a compound / assay / dataset / study design looks **safe enough**
  or **IND-ready** from an FDA perspective.
- Uses an **AI or ML model** (tox prediction, ADMET, target-safety, image
  classification, generative design, PK/PD surrogate) to support a safety or
  regulatory claim and wants to know how much evidence the model needs.
- Wants a **drug-safety decision flowchart** or a structured triage of a safety
  concern.
- Needs to compare U.S. FDA expectations against **other countries'** regulators
  (see `references/international-regulatory-agencies.md`).

## How to use it

Work through the four steps below. Read the linked reference files as needed —
don't paste their full contents unless the user asks.

### Step 1 — Classify the question
Decide which lane the question is in:
1. **Compound / molecule safety** (structural alerts, off-target, reactive
   metabolites, hERG/cardio, genotox, hepatotox signals).
2. **Study / data safety** (nonclinical package completeness, dose selection,
   safety margins, IND-enabling readiness).
3. **AI/ML model credibility** (a model is being used to *support a decision*).

If the question touches an AI/ML model, Step 3 is mandatory.

### Step 2 — Run the drug-safety triage flowchart
Walk the flowchart in `references/drug-safety-flowchart.md`. It routes any
safety question to one of: **Proceed / document**, **Mitigate & re-test**,
**Escalate to human expert**, or **Stop / do not advance**. Always state which
terminal node you reached and *why*.

### Step 3 — Apply the FDA AI credibility framework (if AI/ML is involved)
Use the 7-step, risk-based credibility-assessment framework in
`references/fda-ai-credibility-framework.md`:
1. Define the **question of interest**.
2. Define the **context of use (COU)** — exactly what the model output is used
   for and how much it drives the decision.
3. Assess **model risk** = *model influence* × *decision consequence*.
4. Develop a **credibility-assessment plan** proportional to that risk.
5. Execute the plan (data quality, training/tuning, evaluation, generalizability).
6. Document **results & deviations**.
7. Determine **adequacy** for the COU and plan **lifecycle maintenance**
   (monitoring, drift, retraining, change control).

Higher model risk → more rigorous, more independent evidence. Say so explicitly.

### Step 4 — Produce the output
Return, in this order:
- **Classification** (which lane, which COU if applicable).
- **Flowchart terminal node** reached, with the reasoning path.
- **Model-risk tier** (low / medium / high) when AI/ML is involved.
- **Recommended evidence / next actions**, proportional to risk.
- **Open questions for a human expert** and the **disclaimer**.

## Reference material

- `references/drug-safety-flowchart.md` — the drug-safety triage flowchart
  (Mermaid) plus node definitions.
- `references/fda-ai-credibility-framework.md` — the 7-step risk-based
  credibility framework and the model-risk matrix.
- `references/international-regulatory-agencies.md` — how other countries'
  regulators frame the same questions, for cross-jurisdiction work.
- `reference_docs/` (local only, git-ignored) — the FDA source PDF(s). Cite by
  title + URL; do not reproduce copyrighted text verbatim at length.

## Guardrails

- Never present output as a regulatory clearance, approval, or legal opinion.
- Always surface uncertainty and route genuinely high-risk / ambiguous cases to
  **Escalate to human expert**.
- Do not fabricate study data, regulatory precedents, or docket numbers. If a
  fact isn't in the reference material or the user's input, say it's unknown.
- Keep patient-safety framing first: when in doubt, prefer the more conservative
  terminal node.
