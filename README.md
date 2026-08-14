# Drug-Discovery-Safety-Skills

A [Claude Code](https://docs.claude.com/en/docs/claude-code) **skill** for
drug-discovery safety, grounded in **U.S. FDA regulations** — with special
attention to how AI/ML models used in drug development are evaluated for
credibility.

> ⚠️ **Disclaimer.** This project provides *informational guidance* to help
> teams structure their thinking and documentation. It is **not** legal,
> medical, or regulatory advice and does not replace qualified
> regulatory-affairs / toxicology review or direct engagement with a health
> authority.

## What's inside

```
skills/
  fda-drug-safety/
    SKILL.md                                  # the skill entry point
    references/
      drug-safety-flowchart.md                # drug-safety triage flowchart (Mermaid)
      fda-ai-credibility-framework.md         # 7-step risk-based AI credibility framework
      international-regulatory-agencies.md     # cross-jurisdiction regulator references
reference_docs/                               # FDA source PDFs — LOCAL ONLY (git-ignored)
```

## The `fda-drug-safety` skill

The skill helps you reason about drug-discovery and early-development safety the
way an FDA reviewer would, and — when an AI/ML model supports a safety or
regulatory conclusion — how to establish that model's **credibility** using a
**risk-based** approach (model risk = *influence* × *consequence*).

Key features:

- **Drug-safety triage flowchart** that routes any safety question to one of
  four outcomes: *Proceed / document*, *Mitigate & re-test*, *Escalate to human
  expert*, or *Stop / do not advance*.
- **FDA AI credibility framework** — the 7-step assessment (question of
  interest → context of use → model risk → plan → execute → document →
  adequacy + lifecycle) with a model-risk matrix.
- **International references** for cross-jurisdiction work.

### Primary source

This skill is based on the FDA draft guidance:

> **Considerations for the Use of Artificial Intelligence to Support Regulatory
> Decision-Making for Drug and Biological Products** — Draft Guidance for
> Industry (CDER, CBER, CDRH, CVM, OCE, OCP, OII), **January 2025**.
> <https://www.fda.gov/regulatory-information/search-fda-guidance-documents>

The PDF lives in `reference_docs/` **locally only** — it is excluded from this
repository via `.gitignore` (see [Reference documents](#reference-documents)).

## International drug-discovery regulatory references

Drug discovery is global. The skill is FDA-first, but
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

## Using the skill with Claude Code

Claude Code discovers skills from a project or personal `skills/` directory.
To try this skill:

1. Clone this repo.
2. Make the skill visible to Claude Code — e.g. copy or symlink
   `skills/fda-drug-safety/` into your project's `.claude/skills/` (or your
   personal `~/.claude/skills/`).
3. Ask a drug-safety question (e.g. *"We use an ML tox model to deprioritize
   compounds — how much validation does FDA expect?"*). Claude invokes the
   skill, walks the flowchart, and applies the credibility framework.

## Reference documents

The `reference_docs/` folder holds the official FDA source PDF(s). It is
**git-ignored on purpose**:

- The documents are official / copyrighted source material and should not be
  redistributed here.
- Keep them locally for your own reference; the skill **cites them by title +
  URL** rather than reproducing them.

To use the skill fully, download the FDA guidance yourself and place it in
`reference_docs/`.

## License

[MIT](LICENSE) © 2026 Jin Liu
