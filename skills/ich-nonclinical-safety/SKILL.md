---
name: ich-nonclinical-safety
description: >-
  Reason about ICH nonclinical safety expectations for drug discovery and
  IND-enabling development: which nonclinical studies gate first-in-human, Phase
  II, Phase III, and marketing (M3(R2)); the safety-pharmacology core battery
  (S7A) and QT/hERG assessment (S7B); the standard genotoxicity battery (S2(R1));
  carcinogenicity need (S1A/S1B(R1)); reproductive/developmental tox (S5(R3));
  biotech specifics (S6(R1)); oncology deviations (S9); and pediatric juvenile
  studies (S11). Use to check package completeness and study timing. Guidance
  only — not legal, medical, or regulatory advice.
license: MIT
---

# ICH Nonclinical Safety

Grounded in ten ICH guidelines (local copies in `reference_docs/ich/`; full
citations in `citations/bibliography.md`). The detailed rules live in
`references/ich-nonclinical-safety-knowledge.md`.

> **Scope & disclaimer.** Informational guidance to structure thinking and
> documentation. **Not** legal, medical, or regulatory advice; does not replace
> qualified toxicology / regulatory-affairs review.

## Core principle: proportionality & staging

The nonclinical package **scales to the duration, scope, and population** of
intended human exposure, and each study must **precede the human exposure it
protects**. A **weight-of-evidence** philosophy governs interpretation — no
single assay is dispositive.

## When to use it

- "Is my nonclinical package complete enough to start **first-in-human**?"
- "What must be done before **Phase II / Phase III / marketing**?"
- Questions about a specific study type: safety pharmacology, hERG/QT,
  genotoxicity, carcinogenicity, reproductive tox, biologics, oncology, pediatric.

## How to use it — the staging gates (M3(R2))

Map the question to the relevant gate, then read the matching block in the
knowledge file for specifics:

1. **Before first-in-human (FIH):**
   - Repeated-dose tox in **two species (one non-rodent)**, duration ≥ intended
     clinical dosing (a 2-week study supports up to 2 weeks of dosing).
   - **S7A safety-pharmacology core battery** (CV, respiratory, CNS) complete.
   - **S7B** hERG/QT assessment (in vitro IKr + in vivo QT) for torsadogenic risk.
   - Genotoxicity: at least a gene-mutation (Ames) assay (single-dose) / plus a
     chromosomal-damage assay (multiple-dose).
2. **Before Phase II:** the **complete standard genotoxicity battery** (S2(R1)).
3. **Before Phase III / including WOCBP or pregnant women:** male-fertility
   study; definitive embryo-fetal development (EFD) studies per S5(R3), with
   timing tied to the population enrolled.
4. **Before marketing:** carcinogenicity studies when triggered (S1A/S1B(R1));
   full reproductive battery.

Then apply the study-specific rules (S2 battery options, S1 cause-for-concern,
S6 biologics, S9 oncology deviations, S11 pediatric weight-of-evidence).

## Output format
Return: **gate identified**, **required studies for that gate** (with the ICH
code), **gaps in the described package**, **escalation triggers hit** (e.g.,
positive genotox, vital-organ safety-pharm signal), and a **conservative
recommendation**. Cite the guideline code for each rule.

## Escalation triggers (route to human expert / stop)
- Positive genotoxicity → assess before further human dosing (S2 → presumed
  carcinogen per S1A).
- Vital-organ safety-pharmacology signal or positive hERG/QT → follow-up before
  advancing.
- WOCBP/pregnant enrollment without appropriate reproductive data / contraception.
- Novel modality or biologic without a pharmacologically relevant species (S6).

## Guardrails
- Cite the specific ICH code for every rule; don't generalize beyond the text.
- Distinguish "required for trials" vs "required for marketing."
- Note serious/life-threatening-indication provisions (S9 oncology, M3(R2)) that
  permit compressed or deferred packages — but never at the cost of assessments
  guarding against irreversible/unmonitorable harm.
