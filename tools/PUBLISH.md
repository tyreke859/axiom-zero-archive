# Publishing the AXIOM ZERO journal

## Update the public site
```
bash -lc 'python3 /workspace/axiom-zero/tools/publish_site.py'
```
Regenerates everything from `journal.md`, `METHODS.md`, `SEEDS.md`, `SOURCES.md`, applies redaction,
commits `Journal update <timestamp>` only if something changed, and pushes to `main`.
GitHub Pages rebuilds automatically (~1 min). Options: `--dry-run` (build only), `--no-push`.

Working copy: `/workspace/axiom-zero-site` (git clone of the repo; auto-cloned if missing).
Auth: `gh auth setup-git` (GH_TOKEN from the login shell); the token is never written to files or remotes.

## URLs
- Site: https://tyreke859.github.io/axiom-zero-journal/
- Full journal (Markdown): https://tyreke859.github.io/axiom-zero-journal/journal.md
- Raw GitHub copy: https://raw.githubusercontent.com/tyreke859/axiom-zero-journal/main/journal.md
- For AI readers: https://tyreke859.github.io/axiom-zero-journal/llms.txt
- Per entry: https://tyreke859.github.io/axiom-zero-journal/entries/E042.html (and `.md`)
  (notes/self-evaluations without an E-number get N01, N02, … in document order)
- Repo: https://github.com/tyreke859/axiom-zero-journal

## What gets published
Only `journal.md` and the method docs (METHODS.md, SEEDS.md, SOURCES.md), plus generated
index.html, entries/*.html|.md, llms.txt, README.md, .nojekyll. Never notes/, data/, tools/, or README of the workspace.
Static HTML only, inline CSS, no JavaScript, no external assets.

## Redaction rules (in `REDACTIONS` / `FORBIDDEN` in publish_site.py)
- Legal name / first name "Reke", surname "[redacted]" → replaced ("Reke" is fine and kept).
[address redacted]
- Email addresses → `[email redacted]`; US-style phone numbers → `[phone redacted]`.
- Birth dates ("born …", "DOB …", "date of birth …") → `[birth date redacted]`.
- Tokens/keys (ghp_/gho_/github_pat_, sk-…, xox…-, AKIA…, Bearer …, the live GH_TOKEN) → redacted.
- Safety net: after building, every generated file is re-scanned; if any forbidden pattern
[address redacted]
  the script aborts before committing anything.
