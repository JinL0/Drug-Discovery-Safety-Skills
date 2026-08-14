# Bibliography

Regulatory source documents behind the skills in this repo. Local copies live in
the git-ignored `reference_docs/` folder (not distributed). "Used by" points to
the skill under `skills/` that relies on the document.

Status legend: **Final** = adopted/final guidance or regulation; **Draft** =
draft guidance for comment; **Reflection** = non-binding reflection paper;
**Consultation** = proposals for comment.

---

## U.S. FDA — `reference_docs/fda/` (+ AI guidance at repo root)

| Title | Date · Status | Official URL | Local file | Used by |
|---|---|---|---|---|
| Considerations for the Use of Artificial Intelligence to Support Regulatory Decision-Making for Drug and Biological Products (media 184830; Docket FDA-2024-D-4689) | Jan 2025 · Draft | https://www.fda.gov/media/184830/download | `reference_docs/59502407dft.pdf` | `fda-drug-safety` |
| Estimating the Maximum Safe Starting Dose in Initial Clinical Trials for Therapeutics in Adult Healthy Volunteers (MRSD/NOAEL; media 72309) | Jul 2005 · Final | https://www.fda.gov/media/72309/download | `fda/FDA_MRSD_starting-dose_2005.pdf` | `fda-nonclinical-ind` |
| Drug-Induced Liver Injury: Premarketing Clinical Evaluation (media 116737) | Jul 2009 · Final | https://www.fda.gov/media/116737/download | `fda/FDA_drug-induced-liver-injury_2009.pdf` | `fda-nonclinical-ind` |
| Content and Format of INDs for Phase 1 Studies of Drugs (media 71203) | Nov 1995 · Final | https://www.fda.gov/media/71203/download | `fda/FDA_IND-phase1-content-format_1995.pdf` | `fda-nonclinical-ind` |
| INDs — Determining Whether Human Research Studies Can Be Conducted Without an IND | Sep 2013 · Final (partial stay Oct 2015) | https://www.fda.gov/files/drugs/published/Investigational-New-Drug-Applications-(INDs)-Determining-Whether-Human-Research-Studies-Can-Be-Conducted-Without-an-IND.pdf | `fda/FDA_when-IND-not-required_2013.pdf` | `fda-nonclinical-ind` |
| Nonclinical Safety Evaluation of Drug or Biologic Combinations (media 119657) | Mar 2006 · Final | https://www.fda.gov/media/119657/download | `fda/FDA_nonclinical-combinations_2006.pdf` | `fda-nonclinical-ind` |
| M3(R2) Nonclinical Safety Studies… (FDA-hosted ICH copy; media 71542) | Jan 2010 · Final | https://www.fda.gov/media/71542/download | `fda/FDA_ICH-M3R2_nonclinical-safety_2010.pdf` | `ich-nonclinical-safety` |
| S7B Nonclinical Evaluation of QT Interval Prolongation (FDA-hosted ICH copy; media 72043) | Oct 2005 · Final | https://www.fda.gov/media/72043/download | `fda/FDA_ICH-S7B_QT-hERG_2005.pdf` | `ich-nonclinical-safety` |
| M3(R2) Questions & Answers (media 82725) | — · Final | https://www.fda.gov/media/82725/download | `fda/FDA_ICH-M3R2_QA.pdf` | `ich-nonclinical-safety` |
| Content/Format of Phase 1 INDs — Q&A (media 72284) | — · Final | https://www.fda.gov/media/72284/download | `fda/FDA_IND-phase1_QA.pdf` | `fda-nonclinical-ind` |

## U.S. Code of Federal Regulations — `reference_docs/cfr/`

| Title | Date · Status | Official URL | Local file | Used by |
|---|---|---|---|---|
| 21 CFR Part 58 — Good Laboratory Practice for Nonclinical Laboratory Studies (GPO annual ed.) | 2024 ed. · Final | https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol1/pdf/CFR-2024-title21-vol1-part58.pdf | `cfr/CFR-2024-21CFR58_GLP.pdf` | `fda-nonclinical-ind`, `ich-nonclinical-safety` |
| 21 CFR Part 312 — Investigational New Drug Application (GPO annual ed.) | 2024 ed. · Final | https://www.govinfo.gov/content/pkg/CFR-2024-title21-vol5/pdf/CFR-2024-title21-vol5-part312.pdf | `cfr/CFR-2024-21CFR312_IND.pdf` | `fda-nonclinical-ind` |

## ICH — `reference_docs/ich/`

| Guideline | Date · Status | Official URL | Local file | Used by |
|---|---|---|---|---|
| M3(R2) — Nonclinical Safety Studies for the Conduct of Human Clinical Trials & Marketing Authorization | Step 4, Jun 2009 | https://database.ich.org/sites/default/files/M3_R2__Guideline.pdf | `ich/ICH_M3R2_nonclinical-safety.pdf` | `ich-nonclinical-safety` |
| S7A — Safety Pharmacology Studies for Human Pharmaceuticals | Step 4, Nov 2000 | https://database.ich.org/sites/default/files/S7A_Guideline.pdf | `ich/ICH_S7A_safety-pharmacology.pdf` | `ich-nonclinical-safety` |
| S7B — Nonclinical Evaluation of QT Interval Prolongation (hERG) | Step 4, 2005 | https://database.ich.org/sites/default/files/S7B_Guideline.pdf | `ich/ICH_S7B_QT-hERG.pdf` | `ich-nonclinical-safety` |
| S2(R1) — Genotoxicity Testing and Data Interpretation | Step 4, Nov 2011 | https://database.ich.org/sites/default/files/S2(R1)%20Guideline.pdf | `ich/ICH_S2R1_genotoxicity.pdf` | `ich-nonclinical-safety` |
| S1A — Need for Carcinogenicity Studies of Pharmaceuticals | Step 4, Nov 1995 | https://database.ich.org/sites/default/files/S1A%20Guideline.pdf | `ich/ICH_S1A_carcinogenicity-need.pdf` | `ich-nonclinical-safety` |
| S1B(R1) — Testing for Carcinogenicity (WoE addendum) | Step 4, Aug 2022 | https://database.ich.org/sites/default/files/S1B-R1_FinalGuideline_2022_0719.pdf | `ich/ICH_S1BR1_carcinogenicity.pdf` | `ich-nonclinical-safety` |
| S5(R3) — Detection of Reproductive and Developmental Toxicity | Step 4, Feb 2020 | https://database.ich.org/sites/default/files/S5-R3_Step4_Guideline_2020_0218.pdf | `ich/ICH_S5R3_repro-tox.pdf` | `ich-nonclinical-safety` |
| S6(R1) — Preclinical Safety of Biotechnology-Derived Pharmaceuticals | Step 4, Jun 2011 | https://database.ich.org/sites/default/files/S6_R1_Guideline_0.pdf | `ich/ICH_S6R1_biotech-safety.pdf` | `ich-nonclinical-safety` |
| S9 — Nonclinical Evaluation for Anticancer Pharmaceuticals | Step 4, Oct 2009 | https://database.ich.org/sites/default/files/S9_Guideline.pdf | `ich/ICH_S9_anticancer.pdf` | `ich-nonclinical-safety` |
| S11 — Nonclinical Safety Testing for Pediatric Pharmaceuticals | Step 4, Apr 2020 | https://database.ich.org/sites/default/files/S11_Step4_FinalGuideline_2020_0310.pdf | `ich/ICH_S11_pediatric-safety.pdf` | `ich-nonclinical-safety` |
| E6(R3) — Guideline for Good Clinical Practice (GCP) | Step 4, Jan 2025 | https://database.ich.org/sites/default/files/ICH_E6(R3)_Step4_FinalGuideline_2025_0106.pdf | `ich/ICH_E6R3_GCP.pdf` | `ich-nonclinical-safety`, `ema-drug-safety` |

## EMA — `reference_docs/ema/`

| Title | Date · Status | Official URL | Local file | Used by |
|---|---|---|---|---|
| Reflection paper on the use of Artificial Intelligence (AI) in the medicinal product lifecycle (EMA/CHMP/CVMP/83833/2023) | Sep 2024 · Reflection | https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf | `ema/EMA_AI-reflection-paper_2024.pdf` | `ema-drug-safety` |
| Guideline on strategies to identify and mitigate risks for first-in-human and early clinical trials with IMPs — Rev.1 (EMEA/CHMP/SWP/28367/07) | Feb 2018 · Final | https://www.ema.europa.eu/en/documents/scientific-guideline/guideline-strategies-identify-and-mitigate-risks-first-human-and-early-clinical-trials-investigational-medicinal-products-revision-1_en.pdf | `ema/EMA_FIH-risk-mitigation_2018.pdf` | `ema-drug-safety` |

## MHRA (UK) — `reference_docs/mhra/`

| Title | Date · Status | Official URL | Local file | Used by |
|---|---|---|---|---|
| AI Airlock — Sandbox Pilot Programme Report | Oct 2025 · Report | https://assets.publishing.service.gov.uk/media/68ee1fb88427701993d5e02c/AI_Airlock_Sandbox_Programme_Report_Final.pdf | `mhra/MHRA_AI-Airlock-report_2025.pdf` | `mhra-ai-medical-device` |
| Software and AI as a Medical Device — Chapter 10: Software as a Medical Device | 2021 (page upd. 2025) · Consultation | https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1018199/Chapter_10_Software_as_a_Medical_Device_PDF.pdf | `mhra/MHRA_software-AI-medical-device_ch10.pdf` | `mhra-ai-medical-device` |

## International harmonisation / GLP — `reference_docs/intl/`

| Title | Date · Status | Official URL | Local file | Used by |
|---|---|---|---|---|
| OECD Principles of Good Laboratory Practice (Series on Principles of GLP No. 1) | 2005 ed. · Final | https://www.oecd.org/content/dam/oecd/en/publications/reports/2005/12/good-laboratory-practice_g1gh5db5/9789264012837-en.pdf | `intl/OECD_GLP-principles_2005.pdf` | `ich-nonclinical-safety` (GLP context) |
| WHO Handbook: Good Laboratory Practice (GLP) (TDR/PRD/GLP/01.2) | 2001 · Final | https://iris.who.int/handle/10665/66894 (PDF requires browser UA) | `intl/WHO_GLP-handbook_2001.pdf` | `ich-nonclinical-safety` (GLP context) |
| PMDA (Japan) — English-language overview covering the GLP / nonclinical-safety inspection role | n/a | https://www.pmda.go.jp/files/000271450.pdf | `intl/PMDA_english-profile.pdf` | reference / cross-jurisdiction |

## Cited by URL only — not mirrored locally (host blocks automated download)

| Authority | Title | Official URL |
|---|---|---|
| TGA (Australia) | ICH M3(R2) — Non-clinical safety studies (TGA-adopted) | https://www.tga.gov.au/resources/resources/international-scientific-guidelines-adopted-australia/ich-guideline-m3r2-non-clinical-safety-studies-conduct-human-clinical-trials-and-marketing-authorisation-pharmaceuticals |
| Health Canada | Guidance for Clinical Trial Sponsors: Clinical Trial Applications | https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/applications-submissions/guidance-documents/clinical-trials/clinical-trial-sponsors-applications.html |
| Health Canada | Non-Clinical Laboratory Study Data… Adherence to GLP | https://www.canada.ca/en/health-canada/services/drugs-health-products/drug-products/applications-submissions/guidance-documents/non-clinical-laboratory-study-data-supporting-drug-product-applications-submissions-adherence-good-laboratory-practice.html |

See also `skills/*/references/international-regulatory-agencies.md` for the
broader cross-jurisdiction map (NMPA, ANVISA, MFDS, Swissmedic, WHO, etc.).
