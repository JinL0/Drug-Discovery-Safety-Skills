# Citations

This folder is the **committed, distributable** record of every regulatory
source the skills in this repo are built on. It is the "final citation folder":
it names each document, its issuing authority, date, and official URL, and maps
it to the skill(s) that use it.

## Why the source files aren't here

The actual PDFs live in the repo-root `reference_docs/` folder, which is
**git-ignored on purpose** (official / copyrighted source material — see the
top-level README). This `citations/` folder distributes only *references*, not
the documents themselves.

- **`bibliography.md`** — the full, grouped citation list. Each entry gives the
  title, authority, date, official download URL, the **local filename** under
  `reference_docs/`, and which skill relies on it.

## Reproducing the local library

To populate `reference_docs/` yourself, download each URL in `bibliography.md`
into the matching subfolder (`reference_docs/fda/`, `.../ich/`, `.../ema/`,
`.../mhra/`, `.../cfr/`, `.../intl/`). Everything there stays local and is never
committed.

## Notes
- Two sources (**TGA Australia**, **Health Canada**) could not be mirrored
  locally because their hosts block automated access from some networks; they are
  cited by URL only and flagged in `bibliography.md`.
- Documents are cited faithfully; the skills paraphrase and cite rather than
  reproduce copyrighted text at length. Draft/consultation/reflection status is
  noted per entry — several are **not** binding law.
