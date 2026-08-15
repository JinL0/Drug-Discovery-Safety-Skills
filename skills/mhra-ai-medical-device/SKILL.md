---
name: mhra-ai-medical-device
description: >-
  Reason about UK MHRA expectations for AI as a Medical Device (AIaMD) and
  Software as a Medical Device (SaMD): what the AI Airlock regulatory sandbox
  found about AI-specific risks (synthetic data, hallucination/non-determinism,
  explainability-vs-performance, model drift, automation bias), and how software/
  AI is classified and regulated under the UK Medical Devices Regulations 2002.
  Use for UK-facing AIaMD/SaMD questions, AI risk-mitigation design (e.g. RAG),
  or post-market surveillance planning. Guidance only — not legal or regulatory
  advice.
license: MIT
---

# MHRA — AI & Software as a Medical Device (UK)

Grounded in two MHRA documents (local copies in `reference_docs/mhra/`; full
citations in `citations/bibliography.md`):

- **AI Airlock** — *AI Airlock Sandbox Pilot Programme Report* (published **Oct
  2025**; pilot May 2024–Mar 2025).
- **SaMD** — *Software and AI as a Medical Device*, "Chapter 10: Software as a
  Medical Device" (UK **consultation** — proposals, not settled regulation).

> **Scope & disclaimer.** Informational guidance only. **Not** legal or
> regulatory advice; does not replace qualified regulatory/notified-body review.
> The SaMD chapter is a consultation (proposals/questions), and the AI Airlock
> report describes findings from a sandbox pilot.

## When to use it

- A product is **AI as a Medical Device (AIaMD)** or standalone **software (SaMD)**
  being considered for the UK market → classification & safety expectations.
- The user wants **AI-specific risk mitigation** ideas grounded in real cases
  (synthetic-data validation, hallucination control, explainability, drift/PMS).
- The user asks how UK regulation treats adaptive/continuous-learning AI.

## How to use it

### Track A — AIaMD risk mitigation (AI Airlock lessons)
Match the user's concern to a sandbox lesson and recommend the mitigation:
- **Synthetic data** → no agreed quality/validation standard yet; validate
  fidelity/representativeness; beware **LLM-judging-LLM circularity** (independent
  validation needed).
- **Hallucination / non-determinism** → **Retrieval-Augmented Generation (RAG)**
  grounded in trusted sources sharply reduced hallucinations and gave
  deterministic output in the pilot.
- **Explainability vs performance** → make explainability **context-aware**:
  global explanations for regulators, local case-specific explanations for
  clinicians/patients; use model cards + confidence indicators.
- **Model drift / automation bias** → **continuous, real-time post-market
  surveillance** with tiered thresholds and defined follow-up; design against
  over-reliance/deskilling (human-in-the-loop can be weakened by fatigue/time
  pressure).

### Track B — SaMD/AIaMD classification & safety (UK MDR 2002)
1. Confirm it meets the **software / medical-device definition** (cf. MEDDEV 2.1/6).
2. **Classify** using the proposed **IMDRF risk categorisation** (I–IV) mapped to
   UK classes (I, IIA, IIB, III); high-risk-but-not-well-understood SaMD may face
   a proposed **temporary classification** with monitoring/restriction.
3. Check **placing-on-the-market / MHRA registration** (websites/app stores count).
4. Apply **safety expectations**: essential requirements (safety/quality/
   performance) with adequate pre-market scrutiny; **predetermined change control
   plans**; **cyber/information security** minimums; diagnostic-AI **performance
   evaluation** (scientific validity, analytical & clinical performance);
   **logging/auditability**; reporting via the **Digital Yellow Card Scheme**.

See `references/mhra-ai-samd-knowledge.md`.

## Output format
Return: **track**, **classification / lesson applied** (with citation), **AI-
specific risks identified**, **recommended mitigations**, **PMS plan note**, and
whether the point rests on **settled regulation vs a consultation proposal**.

## Guardrails
- Distinguish **AI Airlock findings** and **consultation proposals** from binding
  law; say which is which.
- Existing standards (ISO 14971, ISO 13485, IEC 62304, ISO/IEC 22989, BS/AAMI
  34971, BS EN 62366-1) are a foundation but were **not designed** for continuous
  learning, drift, hallucination, or non-determinism — flag the gap.
- Monitoring alone is insufficient; always pair PMS thresholds with follow-up.
