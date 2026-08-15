# MHRA — AI & Software as a Medical Device Knowledge Base

Local copies in `reference_docs/mhra/`; citations in `citations/bibliography.md`.

## Source A — AI Airlock Sandbox Pilot Programme Report (Oct 2025)

### What it is
The **AI Airlock is the UK's first regulatory sandbox for AI as a Medical Device
(AIaMD)**, run by MHRA with the NHS (incl. NHS AI Lab), DHSC, and Team AB (UK
Approved Bodies). A **regulatory sandbox** is a safe, controlled space for
regulators and manufacturers to explore novel products and identify **regulatory
gaps** that normal processes can't. It informs the **National AI Commission** and
the **Software and AI as a Medical Device Change Programme roadmap**, and focuses
on the **GB Medical Devices Regulations 2002** (within MHRA's remit to amend).

Delivery used four stages (Orientation → Plan → Test → Review) and three test
environments: **Simulation** (workshops), **Virtual** (test-bed with real or
synthetic data), and **Real-World** (hospital deployment alongside clinicians,
anonymised data, **outputs not used for patient decisions** — explicitly *not* a
clinical investigation). ~40 applications (mostly micro/small SMEs) → 5 selected,
4 completed. Most-cited applicant pain point: **borderline classification**.

### The four case studies
1. **Philips – AutoImpression** (radiology LLM): generating/validating
   **synthetic data** (~4,000 synthetic reports; BioBERT/ICD-10/ROUGE/GLEU/ARI +
   human review). Key risk: **LLM-judging-LLM "circularity"** reinforces rather
   than checks errors/bias → need independent validation standards.
2. **AutoMedica – SmartGuideline** (clinical-workflow LLM): mitigating
   **hallucination and non-determinism** via **Retrieval-Augmented Generation
   (RAG)** grounded in NICE guidelines — across 436 questions, **0 hallucinations
   vs 23 baseline**, with consistent/deterministic output.
3. **OncoFlow** (oncology LLM): the **explainability-vs-performance trade-off**;
   tested plain-language statements, model-rationale outputs, feature attribution;
   needs differ across stakeholders.
4. **Newton's Tree – FAMOS** (radiology, virtual): **continuous real-time post-
   market surveillance** across 180 reports/2 sites to catch **data-quality
   issues, model drift, automation bias**; found **over-reliance** at one site
   driven by fatigue/time-pressure/distraction/experience.

### Lessons / themes
- Existing frameworks (MDR 2002; ISO 14971, ISO 13485, IEC 62304, ISO/IEC 22989,
  BS/AAMI 34971, BS EN 62366-1) are a strong foundation but were **not designed
  for AI-specific traits**: continuous learning, adaptive behaviour, model drift,
  hallucinations, non-determinism.
- **Synthetic data** — no agreed definition/quality/validation guidance; MHRA
  should define best practice (generation, validation, fidelity,
  representativeness) and guidance on using LLMs in training/testing.
- **Risk management** — clarify how AI-specific risks map to existing frameworks;
  encourage safety techniques like **RAG** in guidance.
- **Explainability/transparency** — under-specified in MDR 2002; set high-level,
  **context-aware** expectations (**global** explanations for regulators;
  **local** case-specific for clinicians/patients) + model cards / confidence
  indicators.
- **Post-market surveillance** — Yellow Card / MORE underused; need AI-specific
  guidance on **continuous/real-time monitoring**, tiered socio-technical
  thresholds, and **follow-up protocols** (monitoring alone is insufficient).
- **Human factors** — automation bias, over-reliance, deskilling weaken
  human-in-the-loop; design/guidance must account for clinician context.
- Produced **40 recommendations**; continues into **Phase 2 (FY25/26)**.

## Source B — Software as a Medical Device (Chapter 10, UK consultation)

*A consultation document — proposals/questions, not settled regulation.*

### Classification & regulation
- **SaMD** (standalone software or software within hardware), with **AIaMD as a
  subset**, is regulated under **The UK Medical Devices Regulations 2002** (SI
  2002/618, as amended), which currently has **few SaMD/AIaMD-specific
  provisions**. MHRA proposes changes (mostly via **guidance** not legislation) to
  be **clear, effective, and proportionate to risk**.
- **Definition** — proposed: software as instructions processing input data to
  create output data, consistent with **MEDDEV 2.1/6**.
- **Classification** — adopt the **IMDRF "SaMD: Possible Framework for Risk
  Categorization"** (categories I–IV) mapped to UK classes (**I, IIA, IIB, III**),
  with terms like *critical/serious/non-serious* healthcare situation and *treat
  or diagnose / drive / inform clinical management*. Proposes a possible
  **temporary (high-risk) classification** for SaMD whose risk isn't yet well
  understood (early access under monitoring/restriction).
- **Placing on the market** — SaMD via websites/app stores/other jurisdictions
  accessible in the UK may count as placing on the market; **register with MHRA**.

### Core safety expectations
- **Essential requirements** — safety/quality/performance with adequate pre-market
  scrutiny; SaMD-specific essential requirements under consideration.
- **Change management** — **predetermined change control plans** for certain
  post-market software changes.
- **Cyber/information security** — minimum requirements protecting device function
  and personal data against tampering/unauthorised access.
- **AIaMD-specific** — diagnostic-AI **performance evaluation** akin to IVD
  (scientific validity, analytical & clinical performance), aligned with SaMD
  clinical-evaluation principles; possible **logging/auditability** of outputs.
- **Reporting** — link to MHRA-endorsed sites for the **Digital Yellow Card
  Scheme**.
