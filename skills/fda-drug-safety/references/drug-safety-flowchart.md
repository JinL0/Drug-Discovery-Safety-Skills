# Drug-Safety Triage Flowchart

Walk this flowchart top to bottom for any drug-discovery / early-development
safety question. Every path ends at one of four **terminal nodes**. When you use
it, state which terminal node you reached and the exact path you took.

## Flowchart

```mermaid
flowchart TD
    A([Safety question about a compound, dataset, study, or AI model]) --> B{Does an AI/ML model<br/>support the conclusion?}

    B -- Yes --> C[Define Context of Use COU<br/>see fda-ai-credibility-framework.md]
    C --> D{Model risk =<br/>influence x consequence}
    D -- High --> E[[ESCALATE TO HUMAN EXPERT<br/>rigorous, independent credibility<br/>evidence required before any use]]
    D -- Medium --> F{Credibility plan executed<br/>and adequate for COU?}
    D -- Low --> F
    F -- No --> G[[MITIGATE & RE-TEST<br/>strengthen data, evaluation,<br/>generalizability; document]]
    F -- Yes --> H{Any unresolved<br/>safety signal below?}

    B -- No --> H

    H --> I{Serious/structural safety alert?<br/>genotox, strong hERG, DILI,<br/>reactive metabolite, class liability}
    I -- Yes, unmitigated --> J[[STOP / DO NOT ADVANCE<br/>redesign, deprioritize, or seek<br/>expert risk-benefit review]]
    I -- Signal, but mitigable --> G

    I -- No serious alert --> K{Nonclinical / IND-enabling<br/>package adequate?<br/>safety margins, dose, coverage}
    K -- No / gaps --> G
    K -- Borderline / novel modality --> E
    K -- Yes --> L{Residual uncertainty or<br/>data quality concern?}
    L -- Yes --> E
    L -- No --> M[[PROCEED / DOCUMENT<br/>record rationale, assumptions,<br/>and human-review sign-off]]
```

## Terminal nodes

| Node | Meaning | Typical next action |
|------|---------|---------------------|
| **PROCEED / DOCUMENT** | Evidence supports advancing under the stated context. | Record rationale, assumptions, safety margins, and human sign-off. |
| **MITIGATE & RE-TEST** | A gap or signal exists but is addressable. | Strengthen data/assays/model evidence, re-run the flowchart. |
| **ESCALATE TO HUMAN EXPERT** | High model risk, novel modality, or unresolved uncertainty. | Route to qualified tox / regulatory-affairs reviewers before proceeding. |
| **STOP / DO NOT ADVANCE** | Serious, unmitigated safety liability. | Redesign, deprioritize, or obtain formal expert risk–benefit review. |

## Node definitions (glossary)

- **Context of Use (COU):** the specific role and scope of a model output in a
  decision — *what* it predicts and *how much* the decision relies on it.
- **Model risk:** `model influence × decision consequence`. See the matrix in
  `fda-ai-credibility-framework.md`.
- **Serious/structural safety alert:** e.g. positive genotoxicity, potent hERG
  block / cardiac liability, drug-induced liver injury (DILI) signal, reactive
  metabolite formation, or a known target/class safety liability.
- **Nonclinical / IND-enabling adequacy:** completeness and quality of the
  safety package (safety pharmacology, repeat-dose tox, genetox, exposure
  coverage, safety-margin justification, dose selection) relative to intended
  first-in-human use — drawing on the ICH S-series and M3 concepts.

> Bias toward the more conservative terminal node when a branch is genuinely
> ambiguous. This flowchart is a reasoning aid, not a regulatory decision tool.
