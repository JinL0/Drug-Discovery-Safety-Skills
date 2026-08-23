#!/usr/bin/env python3
"""Render the README demo GIFs (fda-ai-safety.gif, ema-ai-safety.gif).

These are *illustrative* recreations of a Claude Code session using the
`fda-drug-safety` skill -- they are drawn, not screen-recorded, so the text
stays legible and the files stay small.

Usage:  python3 docs/assets/make-demo-gifs.py
Requires: Pillow (`pip install Pillow`) and a monospace font (macOS Menlo by
default; override with FONT_REGULAR / FONT_BOLD below).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# --------------------------------------------------------------------------
# Look & feel
# --------------------------------------------------------------------------

FONT_REGULAR = ("/System/Library/Fonts/Menlo.ttc", 0)
FONT_BOLD = ("/System/Library/Fonts/Menlo.ttc", 1)
FONT_SIZE = 17
LINE_H = 25
PAD_X = 26
PAD_TOP = 52
PAD_BOTTOM = 22

COLORS = {
    "bg": "#0f1117",
    "chrome": "#1b1e27",
    "chrome_text": "#7c8598",
    "dim": "#6b7280",
    "prompt": "#7c8598",
    "user": "#e8eaed",
    "skill": "#8fd694",
    "file": "#7aa2f7",
    "head": "#e6a066",
    "body": "#b6becd",
    "flag": "#f2cc60",
    "stop": "#f7768e",
    "ok": "#8fd694",
}

# --------------------------------------------------------------------------
# Tiny markup: "{key}text{/}" colours a run; "**text**" bolds it.
# --------------------------------------------------------------------------


def parse(line):
    """Turn a marked-up line into [(text, color, bold), ...]."""
    segs, buf, color, bold, i = [], "", "body", False, 0
    while i < len(line):
        if line[i] == "{" and "}" in line[i:]:
            close = line.index("}", i)
            tag = line[i + 1 : close]
            if tag == "/" or tag in COLORS:
                if buf:
                    segs.append((buf, color, bold))
                    buf = ""
                color = "body" if tag == "/" else tag
                i = close + 1
                continue
        if line.startswith("**", i):
            if buf:
                segs.append((buf, color, bold))
                buf = ""
            bold = not bold
            i += 2
            continue
        buf += line[i]
        i += 1
    if buf:
        segs.append((buf, color, bold))
    return segs


def plain(line):
    return "".join(t for t, _, _ in parse(line))


# --------------------------------------------------------------------------
# Frame rendering
# --------------------------------------------------------------------------


class Renderer:
    def __init__(self, title, width, height):
        self.title = title
        self.width = width
        self.height = height
        self.regular = ImageFont.truetype(FONT_REGULAR[0], FONT_SIZE, index=FONT_REGULAR[1])
        self.bold = ImageFont.truetype(FONT_BOLD[0], FONT_SIZE, index=FONT_BOLD[1])
        self.char_w = self.regular.getlength("M")

    def frame(self, lines, cursor=False):
        img = Image.new("RGB", (self.width, self.height), COLORS["bg"])
        d = ImageDraw.Draw(img)

        # window chrome
        d.rectangle([0, 0, self.width, 34], fill=COLORS["chrome"])
        for n, dot in enumerate(("#f7768e", "#e6a066", "#8fd694")):
            cx = 20 + n * 20
            d.ellipse([cx - 6, 11, cx + 6, 23], fill=dot)

        d.text(
            (self.width / 2, 17),
            self.title,
            font=self.regular,
            fill=COLORS["chrome_text"],
            anchor="mm",
        )

        y = PAD_TOP
        for line in lines:
            x = PAD_X
            for text, color, is_bold in parse(line):
                font = self.bold if is_bold else self.regular
                d.text((x, y), text, font=font, fill=COLORS[color])
                x += font.getlength(text)
            if cursor and line is lines[-1]:
                d.rectangle([x + 2, y + 2, x + 2 + self.char_w, y + FONT_SIZE + 4],
                            fill=COLORS["user"])
            y += LINE_H
        return img


def build_gif(path, title, prompt_lines, output_lines, spinner_frames=7):
    """prompt_lines are typed out; output_lines appear one at a time."""
    prompt_lines = list(prompt_lines)  # rewritten in place below
    all_lines = prompt_lines + [""] + output_lines
    probe = ImageFont.truetype(FONT_BOLD[0], FONT_SIZE, index=FONT_BOLD[1])
    longest = max(probe.getlength(plain(l)) for l in all_lines)
    width = max(int(PAD_X * 2 + longest) + 8, 760)
    height = PAD_TOP + LINE_H * (len(all_lines) + 1) + PAD_BOTTOM

    r = Renderer(title, width, height)
    frames, durations = [], []

    def push(lines, ms, cursor=False):
        frames.append(r.frame(lines, cursor=cursor))
        durations.append(ms)

    # 1. blank prompt
    shown = ["{prompt}> {/}"]
    push(shown, 700, cursor=True)

    # 2. type the question
    for idx, line in enumerate(prompt_lines):
        typed = plain(line)
        prefix = "{prompt}> {/}{user}" if idx == 0 else "{user}  "
        body = typed[2:]
        for cut in range(0, len(body) + 1, 4):
            shown = prompt_lines[:idx] + [prefix + body[:cut] + "{/}"]
            push(shown, 30, cursor=True)
        prompt_lines[idx] = prefix + body + "{/}"
    push(prompt_lines, 900)

    # 3. "matching a skill" beat (Menlo has no braille, so animate the dots)
    for i in range(spinner_frames):
        dots = "." * (i % 4)
        push(prompt_lines + ["", f"{{skill}}●{{/}} {{dim}}Matching a skill{dots}{{/}}"], 160)

    # 4. reveal the answer
    revealed = []
    for line in output_lines:
        revealed.append(line)
        ms = 620 if plain(line).strip() == "" else 240
        push(prompt_lines + [""] + revealed, ms)

    durations[-1] = 5200

    pal = frames[0].convert("P", palette=Image.ADAPTIVE, colors=64)
    quantized = [f.quantize(palette=pal, dither=Image.NONE) for f in frames]
    path.parent.mkdir(parents=True, exist_ok=True)
    quantized[0].save(
        path,
        save_all=True,
        append_images=quantized[1:],
        duration=durations,
        loop=0,
        optimize=True,
        disposal=2,
    )
    print(f"{path}  {width}x{height}  {len(frames)} frames  {path.stat().st_size/1024:.0f} KB")


# --------------------------------------------------------------------------
# Demo 1 — FDA: is our ML tox model credible enough?
# --------------------------------------------------------------------------

FDA_PROMPT = [
    "> We use an ML tox model to deprioritize compounds before IND-enabling",
    "  studies. How much validation would FDA expect?",
]

FDA_OUTPUT = [
    "{skill}●{/} {user}**Skill(fda-drug-safety)**{/}",
    "  {dim}└─ references/fda-ai-credibility-framework.md{/}",
    "     {dim}references/drug-safety-flowchart.md{/}",
    "",
    "{head}**Classification**{/}  Lane 3 — AI/ML model credibility",
    "",
    "{head}**Context of use**{/}",
    "  Model ranks compounds for de-prioritization. No compound advances",
    "  to IND on the model's output alone.",
    "",
    "{head}**Model risk = influence × consequence**{/}",
    "  influence     {flag}MEDIUM{/}  triage only; wet-lab tox still runs",
    "  consequence   {flag}MEDIUM{/}  a false negative carries a liability forward",
    "  {user}**→ risk tier   MEDIUM**{/}",
    "",
    "{head}**Flowchart terminal node**{/}  {flag}**MITIGATE & RE-TEST**{/}",
    "",
    "{head}**Evidence expected at MEDIUM risk**{/}",
    "  1. A one-sentence COU statement you can put in the filing",
    "  2. Held-out test data independent of training/tuning data",
    "  3. Generalizability to your chemical space (scaffold-split, not random)",
    "  4. Human review of edge cases + a drift-monitoring owner",
    "",
    "{head}**Escalate to a human expert**{/} if the model ever becomes the sole",
    "basis for dropping a safety signal — that flips influence to HIGH.",
    "",
    "{dim}Informational guidance only — not legal or regulatory advice.{/}",
]

# --------------------------------------------------------------------------
# Demo 2 — EMA: an ML model selects the pivotal-trial population
# --------------------------------------------------------------------------

EMA_PROMPT = [
    "> An ML classifier picks the biomarker-positive subgroup for our",
    "  pivotal trial's primary endpoint. What will EMA expect?",
]

EMA_OUTPUT = [
    "{skill}●{/} {user}**Skill(ema-drug-safety)**{/}",
    "  {dim}└─ references/ema-ai-lifecycle.md{/}",
    "",
    "{head}**Track 1**{/}  AI across the medicinal product lifecycle",
    "",
    "{head}**Risk placement (EMA's two axes)**{/}",
    "  patient risk        {stop}HIGH{/}  it decides who is treated",
    "  regulatory impact   {stop}HIGH{/}  it defines the primary-endpoint population",
    "  {user}**→ highest-scrutiny quadrant — seek EMA Scientific Advice early**{/}",
    "",
    "{head}**Pivotal-trial rules that now bind you**{/}",
    "  • Freeze the model {user}**and**{/} the pre-processing pipeline, documented",
    "    in the SAP {user}**before**{/} database lock / unblinding",
    "  • Incremental learning is {stop}not accepted{/} in a pivotal trial",
    "  • Test on prospective, representative data — the hold-out set is",
    "    used {flag}once{/}; re-tuning after testing needs a new independent set",
    "  • Mid-trial model changes require regulatory interaction",
    "",
    "{head}**Also expected, scaled to this risk level**{/}",
    "  • Full architecture, training data, dev/validation/test logs in the",
    "    dossier; GCP (ICH E6) applies to the whole pipeline",
    "  • Interpretable model preferred — a black box needs justification",
    "  • Class-imbalance-robust metrics (e.g. MCC), not bare accuracy",
    "  • Documented data provenance + a fall-back if the model fails",
    "",
    "{head}**Gap to close**{/}  You have not said whether the test set is truly",
    "prospective. If it is retrospective, that is the first thing EMA asks.",
    "",
    "{dim}Reflection paper = non-binding principle, not law. Guidance only.{/}",
]


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    build_gif(here / "fda-ai-safety.gif", "claude — fda-drug-safety", FDA_PROMPT, FDA_OUTPUT)
    build_gif(here / "ema-ai-safety.gif", "claude — ema-drug-safety", EMA_PROMPT, EMA_OUTPUT)
