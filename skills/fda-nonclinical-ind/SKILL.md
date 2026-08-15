---
name: fda-nonclinical-ind
description: >-
  Reason about U.S. FDA nonclinical-to-first-in-human safety and IND readiness:
  compute a maximum recommended starting dose (MRSD) from animal NOAELs, apply
  Hy's Law to assess drug-induced liver injury (DILI) signals, check Phase 1 IND
  safety content, and decide whether an IND is even required. Use for
  first-in-human dose selection, hepatotoxicity monitoring rules, IND-exemption
  questions, or combination-product nonclinical planning. Guidance only — not
  legal, medical, or regulatory advice.
license: MIT
---

# FDA Nonclinical → First-in-Human Safety & IND Readiness

Grounded in five FDA guidances (all nonbinding recommendations), downloaded to
`reference_docs/fda/` locally and cited in `citations/bibliography.md`:

- **MRSD** — *Estimating the Maximum Safe Starting Dose…* (Jul 2005)
- **DILI** — *Drug-Induced Liver Injury: Premarketing Clinical Evaluation* (Jul 2009)
- **Phase 1 IND** — *Content and Format of INDs for Phase 1 Studies* (Nov 1995)
- **IND-or-not** — *Determining Whether Human Research Studies Can Be Conducted Without an IND* (Sep 2013)
- **Combinations** — *Nonclinical Safety Evaluation of Drug or Biologic Combinations* (Mar 2006)

> **Scope & disclaimer.** Informational guidance to structure thinking and
> documentation. **Not** legal, medical, or regulatory advice; does not replace
> qualified toxicology / regulatory-affairs review or engagement with FDA.

## When to use it

- A user wants a **first-in-human starting dose** (MRSD/HED) from animal tox data.
- A user reports **liver enzyme elevations** and asks whether it's a DILI /
  Hy's-Law signal or when to stop dosing.
- A user asks **what safety content a Phase 1 IND needs** or **whether an IND is
  required** for a proposed study.
- A user is combining two agents and asks whether **combination tox studies** are
  needed before the clinic.

## How to use it

Pick the relevant track and follow it, then read the matching section of
`references/fda-nonclinical-ind-knowledge.md` for the exact rules and numbers.
Always show your inputs, the rule applied, and the citation.

### Track A — MRSD (starting dose)
1. Get the **NOAEL (mg/kg)** for each tested species.
2. Convert each to **HED** by body-surface-area scaling:
   `HED = animal NOAEL × (animal Km / human Km)` (human Km = 37).
3. Pick the **most appropriate species** — default = lowest HED (most sensitive),
   unless a species is known to be more human-relevant (common for biologics).
4. `MRSD = HED ÷ safety factor` (**default 10**; raise for the listed risk flags).
5. Compute the **pharmacologically active dose (PAD)**; if its HED < MRSD, lower
   the starting dose to it.
State every number with units and name the species chosen.

### Track B — DILI / Hy's Law
Evaluate the three Hy's-Law components (hepatocellular injury AT ≥3×ULN;
TBL >2×ULN without cholestasis/ALP; no other cause) and apply the
discontinuation thresholds. Never diagnose a patient — frame as a safety-signal
assessment and route real cases to a physician/medical monitor.

### Track C — Phase 1 IND safety content
Check the pharm/tox integrated summary, CMC (incl. stability), previous human
experience, protocol/IB, and the GLP compliance statement against 21 CFR 312.23.

### Track D — Is an IND required?
Apply the "clinical investigation of a drug" test and the marketed-drug
exemption (all six conditions), keying on **intent** and **risk**. Note:
commercial vs. research intent is irrelevant.

### Track E — Combination nonclinical studies
Flag when combination tox studies are recommended *before* the clinic (shared
target-organ/PD + serious or nonmonitorable toxicity near clinical exposure).

## Output format
Return: **track + inputs**, **rule/threshold applied (with citation)**,
**result** (e.g., MRSD value, DILI classification, IND yes/no), **caveats**, and
a one-line **route-to-human-expert** note for anything borderline.

## Guardrails
- Show the arithmetic for any dose calculation; don't hand-wave.
- Keep thresholds faithful to the source; if a number isn't in the guidance,
  say so rather than inventing it.
- DILI output is a signal assessment, not a clinical diagnosis.
- Prefer the conservative choice (lower dose, earlier stop) when uncertain.

See `references/fda-nonclinical-ind-knowledge.md` for the full rules, the Km
table, and the exact DILI discontinuation criteria.
