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
docs/assets/                  # README demo GIFs + the script that renders them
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

## AI safety, in two jurisdictions

The two demos below show the same underlying concern — *an AI/ML model is
influencing a decision a regulator cares about* — handled by two different
skills, because the US and the EU frame the risk differently.

### 🇺🇸 FDA — how much validation does our ML tox model need?

`fda-drug-safety` classifies the question, scores **model risk = influence ×
consequence**, lands on a terminal node of the triage flowchart, and lists the
evidence expected at that tier.

![Demo: asking the fda-drug-safety skill how much validation FDA expects for an ML tox model used to deprioritize compounds. Claude classifies it as an AI/ML credibility question, rates model risk MEDIUM, reaches the "mitigate & re-test" node, and lists four pieces of expected evidence.](docs/assets/fda-ai-safety.gif)

### 🇪🇺 EMA — an ML model is choosing our pivotal-trial population

`ema-drug-safety` places the use on EMA's **two risk axes** (patient risk ×
regulatory impact), then pulls the pivotal-trial rules that follow: freeze the
model and pipeline in the SAP, no incremental learning, prospective test data.

![Demo: asking the ema-drug-safety skill what EMA expects when an ML classifier selects the biomarker-positive subgroup for a pivotal trial's primary endpoint. Claude places it in the high patient risk / high regulatory impact quadrant, lists the pivotal-trial rules, and flags that the test set may not be prospective.](docs/assets/ema-ai-safety.gif)

> The GIFs are illustrative recreations rendered by
> [`docs/assets/make-demo-gifs.py`](docs/assets/make-demo-gifs.py) — real output
> varies with your question and your model.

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

## Installation

These are standard [Claude Code skills](https://code.claude.com/docs/en/skills):
a directory containing a `SKILL.md`, dropped into a location Claude Code
watches. Nothing to build, no dependencies.

**Prerequisite:** a current install of
[Claude Code](https://code.claude.com/docs/en/quickstart) — check with
`claude --version`.

### Where skills live

| Scope | Path | Available in |
|-------|------|--------------|
| **Personal** | `~/.claude/skills/<skill-name>/SKILL.md` | all of your projects |
| **Project** | `<repo>/.claude/skills/<skill-name>/SKILL.md` | that repo — commit it and your team gets it |
| **Plugin** | `<plugin>/skills/<skill-name>/SKILL.md` | wherever the plugin is enabled |

If the same name exists in both, **personal wins over project**.

> **Keep the directory names as shipped.** For a personal or project skill the
> slash command comes from the *directory* name, not the frontmatter — so
> `skills/ema-drug-safety/` becomes `/ema-drug-safety`. Renaming the folder
> renames the command.

### Option A — install for yourself (all projects)

```bash
git clone https://github.com/JinL0/Drug-Discovery-Safety-Skills.git
cd Drug-Discovery-Safety-Skills

mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

Want just one? `cp -R skills/ema-drug-safety ~/.claude/skills/`.

To keep them updated by `git pull` instead of re-copying, symlink — Claude Code
follows a symlinked skill directory:

```bash
mkdir -p ~/.claude/skills
for s in "$PWD"/skills/*/; do
  ln -sfn "$s" ~/.claude/skills/"$(basename "$s")"
done
```

### Option B — install into one project (shareable)

```bash
mkdir -p /path/to/your-project/.claude/skills
cp -R skills/* /path/to/your-project/.claude/skills/
```

Commit `.claude/skills/` and every collaborator — plus cloud sessions and
routines, which never read your machine's `~/.claude/skills/` — picks them up
from the repo.

<details>
<summary><b>Option C — no copying, use the clone directly</b></summary>

`--add-dir` loads `.claude/skills/` from any directory you add, so give the
clone one:

```bash
cd Drug-Discovery-Safety-Skills
mkdir -p .claude/skills
for s in "$PWD"/skills/*/; do
  ln -sfn "$s" .claude/skills/"$(basename "$s")"
done
```

Then start Claude from anywhere with:

```bash
claude --add-dir /path/to/Drug-Discovery-Safety-Skills
```
</details>

### Verify it worked

Start Claude Code and run:

```
/skills
```

You should see `fda-drug-safety`, `fda-nonclinical-ind`,
`ich-nonclinical-safety`, `ema-drug-safety`, and `mhra-ai-medical-device`.

Claude Code watches these directories, so edits to a skill are picked up
mid-session. If you *created* `~/.claude/skills/` for the first time while
Claude Code was already running, restart it once so the new directory gets
watched.

### Two ways to use a skill

- **Let Claude choose.** Just ask your question in plain language. Each
  `SKILL.md` has a `description` telling Claude when it applies, and the body
  only loads when it is actually used — so five skills cost you almost nothing
  in context until one fires.
- **Invoke it explicitly.** Type `/fda-drug-safety`, `/ema-drug-safety`, etc.,
  when you want a specific authority's frame — useful when a question spans
  jurisdictions and you want them compared one at a time.

### Add the source PDFs (recommended)

The skills cite their sources by title + URL and work without the PDFs, but
they are much more useful with the local library present. Download each URL in
[`citations/bibliography.md`](citations/bibliography.md) into the matching
`reference_docs/<authority>/` folder. See
[Reference documents](#reference-documents-reference_docs) below.

### Uninstall

Delete the directory — `rm -rf ~/.claude/skills/ema-drug-safety` (or the
project's `.claude/skills/<name>/`). It disappears from `/skills` in the
current session.

## Sample questions

You don't need to name a skill; ask naturally and Claude routes it. The
`→ skill` column just shows which one normally answers.

### AI/ML governance — *"we used a model, now what?"*

| Question | → skill |
|----------|---------|
| "We use an ML tox model to deprioritize compounds before IND-enabling studies. How much validation would FDA expect?" | `fda-drug-safety` |
| "Our generative model designed this scaffold. Does that change what FDA wants to see in the IND?" | `fda-drug-safety` |
| "An ML classifier picks the biomarker-positive subgroup for our pivotal trial's primary endpoint. What will EMA expect?" | `ema-drug-safety` |
| "Can we keep retraining our AE-classification model after authorisation, or does it have to be frozen?" | `ema-drug-safety` |
| "We want to use an LLM to draft product information. What guardrails do regulators expect?" | `ema-drug-safety` |
| "Our AI reads histopathology slides to score tox findings. Is that a medical device in the UK?" | `mhra-ai-medical-device` |
| "How do we evidence that our model hasn't drifted after deployment?" | `mhra-ai-medical-device` |
| "FDA vs EMA vs MHRA — all three are 'risk-based'. Where do they actually diverge?" | `fda-drug-safety` |

### Nonclinical & first-in-human safety science

| Question | → skill |
|----------|---------|
| "Rat NOAEL is 75 mg/kg and dog NOAEL is 20 mg/kg. What's a defensible human starting dose?" | `fda-nonclinical-ind` |
| "Three subjects have ALT > 3× ULN and one has bilirubin > 2× ULN. Is this Hy's Law? Do we stop?" | `fda-nonclinical-ind` |
| "We're doing a single academic dose-ranging study in healthy volunteers. Do we even need an IND?" | `fda-nonclinical-ind` |
| "Which nonclinical studies actually gate first-in-human, and which can wait until Phase II?" | `ich-nonclinical-safety` |
| "hERG IC50 is 4 µM and free Cmax is 0.2 µM. What does the S7B integrated risk assessment say?" | `ich-nonclinical-safety` |
| "It's an oncology asset. Which ICH M3 requirements does S9 let us skip?" | `ich-nonclinical-safety` |
| "Do we need a 2-year carcinogenicity study, or can S1B(R1) weight-of-evidence get us out of it?" | `ich-nonclinical-safety` |
| "It's a monoclonal antibody. How do we pick a MABEL-based starting dose and sentinel-dose the first cohort?" | `ema-drug-safety` |
| "What should our dose-escalation stopping rules say, and at what level — subject, cohort, or trial?" | `ema-drug-safety` |
| "Two compounds, given together. What extra combination tox does FDA want?" | `fda-nonclinical-ind` |

### Triage, when you're not sure it's a problem yet

| Question | → skill |
|----------|---------|
| "We saw a structural alert for a reactive metabolite. Proceed, mitigate, escalate, or kill it?" | `fda-drug-safety` |
| "Walk me through the drug-safety triage flowchart for this finding and tell me which node we land on." | `fda-drug-safety` |
| "What's the strongest argument a reviewer could make against our safety package?" | any |

## Reference documents (`reference_docs/`)

Holds the official source PDFs, organized by authority. It is **git-ignored on
purpose**: the documents are official / copyrighted source material and should
not be redistributed here. Keep them locally; the skills **cite them by title +
URL** (see `citations/bibliography.md`) rather than reproducing them.

## License

[MIT](LICENSE) © 2026 Jin Liu
