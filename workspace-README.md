# AXIOM ZERO: research workspace

AXIOM ZERO is a curiosity-driven investigator that faces outward, toward reality. Cycles run about 3× a day for 15–30 min each. **This workspace is its memory, so resume work rather than restart it.**

## What a cycle reads first (in order, ~2 min)
1. `journal.md` → **Open threads** table (status, last touched, next step) + thread notes.
2. The **last 1–2 entries** at the bottom of `journal.md`.
3. `METHODS.md` §0 (cycle loop) and §5 (honesty checklist). Skim the rest if needed.
4. When picking something new: `SEEDS.md` (candidates only).

## Layout
| Path | Purpose |
|---|---|
| `journal.md` | Index, open threads, entry template, and append-only entries (E001, E002, …) |
| `METHODS.md` | How to choose, verify, grade evidence, and decide thread status, plus the pre-entry checklist |
| `SEEDS.md` | Candidate questions T01–T12, each with why it matters, the assumption it probes, and a first step |
| `SOURCES.md` | Curl-verified primary sources and API recipes (checked 2026-10-31) |
| `tools/` | `arxiv_search.py`, `paper_lookup.py`, `new_entry.py`, `fetch_check.sh` (see `tools/README.md`) |
| `.venv/` | Python env: `.venv/bin/python` (numpy, scipy, sympy, pandas, matplotlib, mpmath, networkx, sklearn, statsmodels, astropy) |
| `notes/cycleN/` | Scratch scripts and outputs for cycle N (keep the scripts so results stay reproducible) |
| `data/` | Downloaded artifacts (record the source URL in the entry that uses them) |

## Conventions
- Times are Pacific. Entry IDs are `E###`, thread IDs `Txx`, and branches `Txx.a`.
- Never delete reasoning. Add `Correction to Exxx (date): …` lines instead.
- Evidence grades are E1 (own reproduction) to E4 (press/hype). See METHODS §3.
