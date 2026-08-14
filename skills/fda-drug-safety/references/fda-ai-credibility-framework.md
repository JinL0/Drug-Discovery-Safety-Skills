# FDA Risk-Based AI Credibility Framework

Condensed working notes based on the FDA draft guidance **"Considerations for
the Use of Artificial Intelligence to Support Regulatory Decision-Making for
Drug and Biological Products"** (CDER, CBER, CDRH, CVM, OCE, OCP, OII —
January 2025). The full PDF is stored locally in `reference_docs/` and is not
distributed with this repo.

> Source (cite, do not reproduce verbatim at length):
> U.S. FDA, *Considerations for the Use of Artificial Intelligence to Support
> Regulatory Decision-Making for Drug and Biological Products* — Draft Guidance
> for Industry, January 2025.
> https://www.fda.gov/regulatory-information/search-fda-guidance-documents

## Core idea

When an AI/ML model output is used to **support a regulatory decision**, the
amount and rigor of evidence needed to trust that model (its *credibility*)
should be **proportional to model risk**. More influence and more serious
consequences ⇒ more evidence.

## The 7-step credibility-assessment framework

1. **Define the question of interest.** The specific decision, concern, or
   question the model helps address.
2. **Define the context of use (COU).** A precise statement of what the model
   is used for and the *scope* of its role in addressing the question — what it
   outputs and how that output feeds the decision.
3. **Assess model risk.** A function of:
   - **Model influence** — how much the decision relies on the model vs. other
     independent evidence.
   - **Decision consequence** — the impact of an adverse outcome if the model
     is wrong (patient safety, product quality, etc.).
4. **Develop a credibility-assessment plan** proportional to the model risk,
   covering the activities that will establish trust for the COU.
5. **Execute the plan.** Address, at a level scaled to risk:
   - **Data** — relevance, quality, provenance, representativeness, independence
     of test data from training/tuning data.
   - **Model development** — training/tuning approach, and evaluation of
     performance and **generalizability** to the intended population/inputs.
6. **Document results** of the credibility assessment, including any deviations
   from the plan and their justification.
7. **Determine adequacy** of the model for the COU. If inadequate, revise
   (more data, better evaluation, narrower COU, or added human oversight) and
   iterate. Plan **lifecycle maintenance** — monitoring, performance drift,
   change control, and retraining across the model's life cycle.

## Model-risk matrix (influence × consequence)

|                         | Low consequence | Medium consequence | High consequence |
|-------------------------|-----------------|--------------------|------------------|
| **Low influence**       | Low risk        | Low–Medium         | Medium           |
| **Medium influence**    | Low–Medium      | Medium             | High             |
| **High influence**      | Medium          | High               | **High**         |

- **Low risk** → lighter evidence; internal validation may suffice; document COU
  and basic performance.
- **Medium risk** → structured plan; independent test data; documented
  generalizability; human review of edge cases.
- **High risk** → rigorous, often **independent** evidence; conservative COU;
  strong human oversight; consider early FDA engagement. In the drug-safety
  flowchart, high model risk routes to **ESCALATE TO HUMAN EXPERT**.

## Practical prompts to answer for any model

- What exactly is the COU, in one sentence?
- What independent evidence exists *besides* the model?
- What is the worst-case consequence if the model is wrong?
- Are the test data truly independent and representative of the deployment inputs?
- How will drift / degradation be detected after deployment, and who owns it?
- What is the human-in-the-loop checkpoint before the output affects a decision?

## Lifecycle note

Credibility is not one-and-done. Establish monitoring, define triggers for
re-assessment (data shift, new populations, model updates), and keep change
control records. Treat the credibility assessment as a living artifact tied to
the COU.
