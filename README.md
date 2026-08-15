# Drug-Discovery-Safety-Skills

A set of [Claude Code](https://docs.claude.com/en/docs/claude-code) **skills**
for drug-discovery safety, grounded in real regulatory documents from **multiple
authorities** (FDA, ICH, EMA, MHRA) — covering both the safety *science*
(nonclinical → first-in-human) and the *governance of AI/ML* used in drug
development.

> ⚠️ **Disclaimer.** This project provides *informational guidance* to help
> teams structure their thinking and documentation. It is **not** legal,
> medical, or regulatory advice and does not replace qualified
> regulatory-affairs / toxicology review or direct engagement with a health
> authority. Several source documents are drafts, consultations, or non-binding
> reflection papers — status is noted in `citations/bibliography.md`.

## What's inside

```
skills/
  fda-drug-safety/            # FDA AI credibility framework + drug-safety flowchart
  fda-nonclinical-ind/        # MRSD starting dose, Hy's-Law DILI, Phase 1 IND, IND-or-not
  ich-nonclinical-safety/     # ICH M3/S-series: what gates FIH → Phase II/III → marketing
  ema-drug-safety/            # EMA AI-in-lifecycle reflection paper + first-in-human risk
  mhra-ai-medical-device/     # UK AI Airlock lessons + Software/AI as a Medical Device
citations/
  README.md                   # how citations map to the local reference library
  bibliography.md             # every source: title, authority, date, URL, local file, skill
reference_docs/               # source PDFs — LOCAL ONLY (git-ignored), organized by authority
  fda/  ich/  ema/  mhra/  cfr/  intl/
```

Each skill is a directory with a `SKILL.md` entry point and a `references/`
folder holding the distilled, citation-backed knowledge extracted from the
source documents.

## The skills

| Skill | Grounded in | Use it for |
|-------|-------------|------------|
| **`fda-drug-safety`** | FDA AI guidance (Jan 2025, draft) | Risk-based **credibility** of AI/ML models supporting a regulatory decision; a drug-safety **triage flowchart** (proceed / mitigate / escalate / stop) |
| **`fda-nonclinical-ind`** | 5 FDA guidances + 21 CFR 312/58 | **MRSD** first-in-human dose (NOAEL→HED→safety factor), **Hy's-Law** DILI signals & stopping rules, Phase 1 IND safety content, whether an **IND** is required, combination tox |
| **`ich-nonclinical-safety`** | ICH M3(R2), S1A/S1B(R1), S2(R1), S5(R3), S6(R1), S7A, S7B, S9, S11, E6(R3) | Which nonclinical studies **gate** each clinical stage; safety-pharm core battery; hERG/QT; genotox battery; carcinogenicity need; repro tox; biologics; oncology deviations; pediatric juvenile studies |
| **`ema-drug-safety`** | EMA AI reflection paper (2024) + FIH risk-mitigation guideline (2018) | EU **risk-based AI** expectations across the lifecycle; **first-in-human** dose (MABEL/PAD), escalation, sentinel dosing, stopping rules |
| **`mhra-ai-medical-device`** | MHRA AI Airlock report (2025) + SaMD consultation | UK **AIaMD / SaMD** classification & safety; AI-specific risk mitigation (synthetic data, RAG vs hallucination, explainability, drift, PMS) |

## Source documents & citations

The skills are built by **reading real regulatory documents**, distilling the
safety-relevant logic, and citing each source. Because those PDFs are official /
copyrighted material, they are kept in the repo-root **`reference_docs/`** folder,
which is **git-ignored** — only the *references* are committed, in
[`citations/bibliography.md`](citations/bibliography.md).

To rebuild the local library, download each URL in the bibliography into the
matching `reference_docs/<authority>/` subfolder. The bibliography lists **~25
documents** across FDA, ICH, EMA, MHRA, the US CFR, and international GLP bodies
(OECD, WHO, PMDA), plus TGA and Health Canada cited by URL (their hosts block
automated download).

## International drug-discovery regulatory references

Drug discovery is global. Beyond the skills above,
[`skills/fda-drug-safety/references/international-regulatory-agencies.md`](skills/fda-drug-safety/references/international-regulatory-agencies.md)
maps the major authorities and harmonizing bodies for cross-jurisdiction work:

| Region | Authority |
|--------|-----------|
| 🌐 Harmonization | **ICH** (S-series safety, M3 nonclinical), **OECD** (GLP / test guidelines), **WHO** |
| 🇺🇸 United States | **FDA** (CDER / CBER) |
| 🇪🇺 European Union | **EMA** (+ reflection paper on AI in the medicine lifecycle) |
| 🇯🇵 Japan | **PMDA** / MHLW |
| 🇨🇳 China | **NMPA** (incl. CDE) |
| 🇬🇧 United Kingdom | **MHRA** (AI-Airlock sandbox) |
| 🇨🇦 Canada | **Health Canada** (HPFB) |
| 🇦🇺 Australia | **TGA** |
| 🇮🇳 India | **CDSCO** |
| 🇧🇷 Brazil | **ANVISA** |
| 🇰🇷 South Korea | **MFDS** |
| 🇨🇭 Switzerland | **Swissmedic** |

Full links and usage notes are in the
[international regulators reference](skills/fda-drug-safety/references/international-regulatory-agencies.md).

## Using the skills with Claude Code

Claude Code discovers skills from a project or personal `skills/` directory.

1. Clone this repo.
2. Make a skill visible to Claude Code — e.g. copy or symlink a skill directory
   (say `skills/ich-nonclinical-safety/`) into your project's `.claude/skills/`
   (or your personal `~/.claude/skills/`).
3. Ask a drug-safety question. For example:
   - *"We use an ML tox model to deprioritize compounds — how much validation
     does FDA expect?"* → `fda-drug-safety`
   - *"Rat NOAEL is 75 mg/kg; what's a reasonable human starting dose?"* →
     `fda-nonclinical-ind`
   - *"What nonclinical studies do I need before first-in-human?"* →
     `ich-nonclinical-safety`

## Reference documents (`reference_docs/`)

Holds the official source PDFs, organized by authority. It is **git-ignored on
purpose**: the documents are official / copyrighted source material and should
not be redistributed here. Keep them locally; the skills **cite them by title +
URL** (see `citations/bibliography.md`) rather than reproducing them.

## License

[MIT](LICENSE) © 2026 Jin Liu
