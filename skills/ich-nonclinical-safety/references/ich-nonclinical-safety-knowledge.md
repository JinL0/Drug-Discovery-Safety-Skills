# ICH Nonclinical Safety Knowledge Base

Concise, faithful summaries of ten ICH guidelines. Local copies in
`reference_docs/ich/`; full citations in `citations/bibliography.md`. Where a
specific number/rule is given it is taken from the guideline — re-verify against
the source before relying on it for a submission.

## M3(R2) — Nonclinical safety studies to support trials & marketing
- **Role.** Umbrella guideline defining the *type and timing* of nonclinical
  studies for each stage of human trials and marketing. Primary "what gates
  first-in-human (FIH)" reference.
- **Key points.**
  - **Repeated-dose toxicity** in two mammalian species (one non-rodent), for
    ≥ the clinical dosing duration. 2-week studies support ≤ 2 weeks of dosing;
    between 2 weeks and 6 months the animal study matches the trial; **> 6 months
    of clinical dosing needs 6-month rodent + 9-month non-rodent** studies.
  - **S7A safety-pharmacology core battery** completed **before FIH**.
  - **Genotoxicity:** gene-mutation assay generally suffices for single-dose
    trials; add a chromosomal-damage assay for multiple-dose; **complete standard
    battery before Phase II**.
  - **Dose selection:** high dose bounded by MTD, MFD, MED, or a **1000 mg/kg/day
    limit dose** (with exposure caveats).
  - **Reproductive timing:** men may enter Phase I/II before a male-fertility
    study (organs assessed in repeat-dose tox); male-fertility study due before
    Phase III. WOCBP — with preliminary two-species repro data + pregnancy
    precautions — may enroll (up to ~150 subjects, ~3 months) before definitive
    EFD; US may defer EFD to before Phase III. Pregnant women require the full
    female repro battery + complete genotox battery first.
  - **Carcinogenicity** supports marketing, not trials (unless significant
    concern). Provides **exploratory/microdose** frameworks with reduced packages.
- **Escalation.** Positive genotoxicity → assess before further human dosing.
  WOCBP inclusion without repro data/contraception is a red line.

## S7A — Safety pharmacology studies
- **Role.** Program assessing effects on vital functions; **core battery before
  FIH**.
- **Key points.** Core battery covers three organ systems — **cardiovascular,
  respiratory, CNS**. CV includes repolarization/conductance methods.
  **Follow-up** studies deepen core findings; **supplemental** studies address
  other systems (renal, GI, autonomic) when warranted. Core battery should be
  **GLP-compliant**.
- **Escalation.** Vital-organ effects or proarrhythmic/CNS liability → follow-up
  or supplemental work. Respiratory rate alone is inadequate (need tidal volume,
  etc.).

## S7B — Delayed ventricular repolarization (QT / hERG)
- **Role.** Nonclinical strategy for torsadogenic (QT-prolongation) risk;
  complements the S7A CV core battery.
- **Key points.** Two core assays — an **in vitro IKr assay** (hERG channel
  current) and an **in vivo QT assay** — feeding an **integrated risk
  assessment** individualized to compound and stage.
- **Escalation.** IKr (hERG) block is the most common mechanism; positive/
  borderline signals prompt follow-up (e.g., action-potential-duration assays).

## S2(R1) — Genotoxicity testing & interpretation
- **Role.** Defines the **standard genotoxicity battery**.
- **Two equally acceptable options.**
  - **Option 1:** (i) Ames (bacterial reverse mutation); (ii) an in vitro
    mammalian chromosomal-damage test (chromosome aberration, in vitro
    micronucleus, or mouse-lymphoma Tk — interchangeable); (iii) an in vivo
    chromosomal-damage test (usually rodent hematopoietic micronucleus/aberration).
  - **Option 2:** (i) Ames; (ii) **in vivo genotoxicity in two different tissues**
    (typically hematopoietic micronucleus + a second assay, e.g., liver comet).
  - In vivo endpoints may be integrated into repeat-dose tox studies.
- **Escalation.** A single positive is not by itself human hazard → **weight-of-
  evidence follow-up**. An in vitro mammalian positive can be resolved by two
  clearly negative, adequately exposed in vivo assays. Unequivocally genotoxic
  compounds are presumed trans-species carcinogens (→ S1A).

## S1A — Need for carcinogenicity studies
- **Role.** Whether carcinogenicity studies are needed (mainly duration + concern).
- **Key points.** Expected for **continuous clinical use ≥ 6 months**, and for
  frequent intermittent use in chronic/recurrent conditions. **Cause-for-concern**
  factors: class carcinogenicity, structure-activity alerts, preneoplastic
  lesions in repeat-dose studies, long-term tissue retention. Unequivocally
  genotoxic compounds are presumed carcinogens (lifetime bioassay not required,
  though ~1-year chronic study may be). Short life expectancy (< 2–3 yrs, e.g.,
  advanced-cancer oncolytics) may obviate long-term studies. Replacement
  peptides/proteins generally exempt unless significant differences or
  supraphysiological exposure.
- **Escalation.** Adjuvant/long-survival oncology use or non-cancer chronic
  indications re-trigger the requirement.

## S1B(R1) — Carcinogenicity testing (rat-study weight-of-evidence addendum)
- **Role.** Updates the two-study paradigm (long-term rat + a second rodent
  study — 2-year mouse or a short-term transgenic model such as **rasH2-Tg**).
- **Key points.** Introduces an **integrative weight-of-evidence (WoE)** approach
  to decide whether a **2-year rat study adds value**; if WoE is sufficiently
  informative the rat bioassay may be omitted. Gives dose selection for rasH2-Tg.
- **Escalation.** Equivocal WoE → retain the 2-year rat study.

## S5(R3) — Reproductive & developmental toxicity
- **Role.** Detection of reproductive/developmental hazard, tailored to the
  exposed population.
- **Key points.** Reproductive process split into **Stages A–F** (A premating→
  conception; B conception→implantation; C implantation→hard-palate closure;
  D organogenesis→end of pregnancy; E birth→weaning; F weaning→sexual maturity),
  mapping to three study types: **Fertility & Early Embryonic Development (FEED,
  A–B); Embryo-Fetal Development (EFD, C–D)**, typically two species for small
  molecules; and **Pre-/Postnatal Development (PPND)**. Biotech products use an
  **enhanced PPND (ePPND)**, often in non-human primates.
- **Escalation.** A positive EFD (embryofetal lethality/teratogenicity) in one
  species may obviate a confirmatory second species. Timing must align with when
  WOCBP/pregnant women enter (see M3(R2)).

## S6(R1) — Biotechnology-derived pharmaceuticals
- **Role.** Preclinical safety of biotech products (proteins, mAbs), where
  small-molecule paradigms often don't apply.
- **Key points.** Use a **pharmacologically relevant species** (expresses the
  target/shows pharmacologic response). Normally **two relevant species**, but
  **one may suffice** when only one is relevant / once toxicity is characterized.
  When no relevant species exists, use **transgenic models / homologous
  proteins**. **Standard genotoxicity battery is not applicable**; standard
  carcinogenicity bioassays generally inappropriate (use product-specific
  assessment). Characterize immunogenicity.
- **Escalation.** Testing in a non-relevant species is misleading. Growth-
  promoting/immunomodulatory activity triggers proliferation/carcinogenic-
  potential evaluation; neutralizing antibodies can invalidate repeat-dose data.

## S9 — Nonclinical evaluation for anticancer pharmaceuticals
- **Role.** Drugs for **advanced cancer, serious/life-threatening, limited
  options** — permits deliberate deviations to accelerate development. Excludes
  prevention, symptom management, healthy-volunteer studies, vaccines, cell/gene
  therapy.
- **Key deviations.** **No stand-alone safety-pharmacology studies** (vital-organ
  endpoints embedded in general tox + ECGs). **NOAEL/NOEL not essential**;
  MTD/DLT drive dosing. Genotoxicity, carcinogenicity, fertility/PPND **not
  needed to support trials**; EFD provided at marketing. **Start dose:** commonly
  **1/10 of the rodent STD10** (severely toxic dose in 10%), or **1/6 of the
  non-rodent HNSTD** (highest non-severely-toxic dose) when non-rodent is
  appropriate; **MABEL** for immune-agonist biologics. **~3-month** general tox
  supports Phase III and marketing. Highest nonclinical dose does not cap
  clinical escalation.
- **Escalation.** Steep dose-response for severe toxicity / no early marker →
  fractional (not doubling) dose increments. Specific risks re-invoke S7A/S7B.

## S11 — Nonclinical safety testing for pediatric pharmaceuticals
- **Role.** Whether/how to conduct **juvenile animal studies (JAS)** for pediatric
  development.
- **Key points.** A **weight-of-evidence decision** — JAS not automatic. Most
  heavily weighted: **youngest intended patient age** and **amount/type of
  existing clinical safety data**; also target-organ developmental biology,
  indication, duration. Alternatives: dose younger in a repeat-dose study, or run
  PPND earlier. Early regulatory interaction encouraged.
- **Escalation.** Effects on organ systems still developing in the target age, or
  inadequate adult/clinical data, push toward a dedicated JAS.

## Cross-cutting themes
*Proportionality and staging* — the package scales to human-exposure duration,
scope, and population, and studies precede the exposure they protect (safety
pharmacology + initial genotoxicity before FIH; full genotox before Phase II;
fertility/definitive repro before Phase III/WOCBP; carcinogenicity for
marketing). A **weight-of-evidence** philosophy pervades interpretation (S2
positives, S1B rat-study necessity, S11 JAS need). **3Rs** and species-relevance
drive design, especially for biologics (S6). **Serious/life-threatening
indications** justify compressed/deferred packages (S9, M3(R2) provisions) while
preserving assessments that guard against irreversible or unmonitorable harm.
