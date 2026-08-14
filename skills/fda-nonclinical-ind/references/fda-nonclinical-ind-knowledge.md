# FDA Nonclinical → First-in-Human Knowledge Base

Distilled from five FDA guidances (all **nonbinding recommendations**). Local
copies live in `reference_docs/fda/`; full citations in
`citations/bibliography.md`. Where a specific number is given it is taken from
the source; re-verify against the original before using for a real submission.

## 1. Maximum Recommended Starting Dose (MRSD)

Highest recommended initial dose for a Phase 1 trial in **adult healthy
volunteers**, predicted to cause no adverse reactions. Applies to
**systemically administered** therapeutics. Run only **after** toxicity data are
analyzed. Only the **NOAEL** feeds the algorithm directly.

**Step 1 — NOAEL per species (mg/kg).** The *highest dose that does not produce
a significant increase in adverse effects vs. control*. Not the NOEL or LOAEL.

**Step 2 — Convert each NOAEL to a Human Equivalent Dose (HED) by body-surface-
area (mg/m²) scaling** (BSA scaling is the conservative default):

```
HED (mg/kg) = animal NOAEL (mg/kg) × (animal Km / human Km)     [human Km = 37]
```

Standard Km values (human = 60 kg): human **37**, mouse **3**, hamster **5**,
rat **6**, ferret **7**, guinea pig **8**, rabbit **12**, dog **20**, monkey
**12**, marmoset **6**, squirrel monkey **7**, baboon **20**, micro-pig **27**,
mini-pig **35**.

*Example:* rat NOAEL 75 mg/kg → HED = 75 × (6/37) ≈ **12 mg/kg**.
For species/weights not tabulated: `HED = animal dose × (animal wt / human wt)^0.33`.

**Step 3 — Select the most appropriate species.** Default = the species giving
the **lowest HED (most sensitive)**. Use a different species only when data show
it is more human-relevant (common for biologics with human-selective targets;
support with in vitro binding/functional data, cf. ICH S6).

**Step 4 — Apply a safety factor.** `MRSD = HED ÷ safety factor`. **Default
safety factor = 10.** Justify any deviation (especially < 10).
- **Raise (>10)** for: steep dose-response; severe/irreversible or vital-organ
  (e.g., CNS) toxicity; nonmonitorable toxicity or no premonitory signs;
  variable bioavailability; unexplained mortality; large PK/response variability;
  nonlinear PK; novel target; limited animal-model utility. Stack for multiple
  concerns.
- **Lower (<10)** only with top-caliber testing of a well-characterized class
  (shared route/schedule/duration/metabolism) with consistent, monitorable,
  reversible, predictable toxicity and shallow dose-response across species.

**Step 5 — Pharmacologically Active Dose (PAD).** Convert the in-vivo PAD to an
HED and compare. **If the pharmacologic HED < MRSD, lower the starting dose.**
For exaggerated-pharmacology classes (vasodilators, anticoagulants, mAbs, growth
factors) the PAD is often the more sensitive driver.

## 2. Drug-Induced Liver Injury (DILI) — Hy's Law

The most specific predictor of severe DILI is **altered liver function
accompanying hepatocellular injury** — aminotransferase (AT) elevation alone is
*necessary but not sufficient*.

**Hy's Law — all three required:**
1. Drug causes hepatocellular injury — higher incidence of **ALT or AST ≥ 3×ULN**
   than a non-hepatotoxic control/placebo.
2. Among those subjects, one or more also show **total bilirubin (TBL) > 2×ULN**
   **without** initial cholestasis (ALP not substantially elevated).
3. **No other cause** (viral hepatitis A/B/C, pre-existing/acute liver disease,
   another hepatotoxic drug).

ALT is somewhat more liver-specific than AST. **One Hy's-Law case is worrisome;
two is highly predictive** of potential for severe DILI at population scale.
INR/PT is a useful additional liver-function marker.

**Monitoring / discontinuation.** An AT rise **> 3×ULN** → **repeat within 48–72 h**
and start close observation. Adaptation is possible, so automatic stopping at
first > 3×ULN isn't always required. **Consider discontinuing** when:
- ALT or AST **> 8×ULN**; or
- **> 5×ULN for > 2 weeks**; or
- **> 3×ULN with (TBL > 2×ULN or INR > 1.5)**; or
- **> 3×ULN with symptoms** (fatigue, nausea, vomiting, RUQ pain/tenderness,
  fever, rash, and/or eosinophilia > 5%).

> Output is a **safety-signal assessment, not a clinical diagnosis** — route real
> subjects to a physician / medical monitor.

## 3. Phase 1 IND — Safety Content [21 CFR 312.23]

- **Pharmacology & Toxicology [312.23(a)(8)]:** pharmacodynamics/MoA + ADME
  summary; **integrated toxicology summary** may rest on *unaudited draft
  reports*, but **final QA'd study reports must be available within 120 days** of
  study start, with a GLP-compliance declaration [312.23(a)(8)(iii)].
- **CMC [312.23(a)(7)]:** graded to phase; **stability data required in all
  phases** for the planned duration.
- **Previous human experience [312.23(a)(9)]:** integrated summary if any.
- **Protocol(s) + Investigator's Brochure.**

## 4. Is an IND Required?

Required for a **clinical investigation of a drug** unless exempt. A *clinical
investigation* [§312.3(b)] = any human use of a drug **except** use of a marketed
drug in the course of medical practice (off-label treatment of an individual is
not a clinical investigation; a *trial* of that use is).

**Marketed-drug exemption [§312.2(b)] — all six must hold:** (1) lawfully
marketed in the US; (2) not to support a new indication/major labeling change;
(3) (Rx) not to support a significant advertising change; (4) **does not involve
a route, dose, population, or factor that significantly increases risk**;
(5) IRB (part 56) + informed consent (part 50) compliant; (6) §312.7 compliant.

Governing questions: **intent** and **risk**. **Commercial vs. research intent is
irrelevant** — investigator-initiated studies still need an IND unless exempt.

## 5. Nonclinical Evaluation of Combinations

Cases: (A) all previously marketed; (B) marketed + NME; (C) all NMEs.

**FDA generally recommends combination tox studies *before* the clinic when:**
(1) the products **share target-organ toxicity or PD activity**, AND (2) either
causes **serious or nonmonitorable toxicity** near clinical exposure; OR (3) any
other serious clinical concern. A **bridging general-tox study** (duration
sufficient to elicit the toxicity of concern, e.g., ~3 months for chronic
indications) with combination dose levels + high dose of each agent alone, at
clinically relevant ratios, is often appropriate.

**May not be needed** with substantial clinical experience with the combination,
no interaction evidence, or only predictable/nonserious/monitorable interactions
(manage by lowering the starting dose instead).

---

### Caveats
- Km/BSA values are read from the MRSD guidance Table 1 — re-verify for real
  calculations.
- The combination guidance predates current FDA pregnancy-labeling terminology.
- The 2013 "without an IND" guidance had a partial stay (Oct 30, 2015 FR notice)
  affecting the dietary-supplement subsection.
