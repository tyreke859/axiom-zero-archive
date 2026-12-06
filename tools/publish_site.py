#!/usr/bin/env python3
"""Build and publish the AXIOM ZERO research journal as a static site,
plus the full research workspace (notes, data, tools).

Run:  bash -lc 'python3 /workspace/axiom-zero/tools/publish_site.py'
Options: --no-push (build + commit only), --dry-run (build only, no git).

Idempotent: regenerates the site from journal.md + method docs, copies
research files, applies privacy redaction (switchable), refuses to publish
if secrets (or, when personal redaction is on, unredacted personal details)
survive in text it wrote, commits only when content changed, and pushes
over https (auth via `gh auth setup-git`).

Personal-detail redaction (name, address, phone, birth date, emails) is on
by default and can be turned off without other changes:
    AXIOM_REDACT_PERSONAL=0 bash -lc 'python3 /workspace/axiom-zero/tools/publish_site.py'
or by setting REDACT_PERSONAL_DEFAULT = False below.
Token/secret redaction is always on and cannot be turned off.

The archive is unfiltered: every research file is included, except
.venv, caches, files over GitHub's 100 MiB limit, and secrets.
"""
import datetime as dt
import html
import os
import re
import subprocess
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

SRC = "/workspace/axiom-zero"
SITE = os.environ.get("AXIOM_SITE_DIR", "/workspace/axiom-zero-archive")
REPO = "tyreke859/axiom-zero-archive"
REMOTE = f"https://github.com/{REPO}.git"
SITE_URL = "https://tyreke859.github.io/axiom-zero-archive/"
RAW_URL = f"https://raw.githubusercontent.com/{REPO}/main/"
DOCS = ["METHODS.md", "SEEDS.md", "SOURCES.md"]
PT = ZoneInfo("America/Los_Angeles")

# Generated site paths (never delete these when syncing research trees).
SITE_MANAGED = {
    "index.html", "journal.md", "METHODS.md", "SEEDS.md", "SOURCES.md",
    "llms.txt", "README.md", "PUBLISH_SKIPPED.md", "workspace-README.md",
    ".nojekyll", "entries",
}

RESEARCH_TREES = ["notes", "data", "tools"]
SKIP_DIR_NAMES = {".venv", ".git", "__pycache__", ".cache", ".pytest_cache",
                  "node_modules", ".mypy_cache", ".ruff_cache", ".tox"}
GITHUB_MAX_BYTES = 100 * 1024 * 1024  # GitHub hard limit

# ---------------------------------------------------------------- redaction switch
# Default: redact personal details. Override with AXIOM_REDACT_PERSONAL=0/1.
REDACT_PERSONAL_DEFAULT = True


def _env_flag(name, default):
    v = os.environ.get(name)
    if v is None:
        return default
    return v.strip().lower() not in ("0", "false", "no", "off")


REDACT_PERSONAL = _env_flag("AXIOM_REDACT_PERSONAL", REDACT_PERSONAL_DEFAULT)

# Token/secret patterns: always applied, never switchable.
SECRET_REDACTIONS = [
    (re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"), "[token redacted]"),
    (re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"), "[token redacted]"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"), "[key redacted]"),
    (re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b"), "[token redacted]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[key redacted]"),
    (re.compile(r"(?i)\b(bearer|authorization:)\s+[A-Za-z0-9._~+/=-]{20,}"), r"\1 [redacted]"),
]

# Personal-detail patterns: applied only when REDACT_PERSONAL is True.
# Grouped so redact() can apply only the relevant subset to large files.
PERSONAL_NAME = [
    (re.compile(r"Reke\s+Adler[- ][redacted]\w*", re.I), "Reke"),
    (re.compile(r"Adler[- ][redacted]\w*", re.I), "[redacted]"),
    (re.compile(r"[redacted]", re.I), "[redacted]"),
    # (?!859) keeps the public GitHub handle tyreke859.
    # Not anchored with , so pattern literals like \bReke\b also match.
    (re.compile(r"Reke(?!859)", re.I), "Reke"),
]
PERSONAL_ADDRESS = [
    (re.compile(r"[^\n]{0,80}\b[redacted]\b[^\n]{0,80}", re.I), "[address redacted]"),
[address redacted]
    (re.compile(r"[redacted]", re.I), "[redacted]"),
]
PERSONAL_EMAIL = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[email redacted]"),
]
PERSONAL_PHONE = [
    (re.compile(r"(?<![\d.])(?:\+?1[-. ]?)?\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}(?![\d.])"), "[phone redacted]"),
]
PERSONAL_BIRTH = [
    (re.compile(r"(?i)\b(born|birth ?date|date of birth|DOB)\b[:\s]+[^\n]{0,40}\d{4}[^\n]{0,10}"), "[birth date redacted]"),
]
PERSONAL_REDACTIONS = (
    PERSONAL_NAME + PERSONAL_ADDRESS + PERSONAL_EMAIL + PERSONAL_PHONE + PERSONAL_BIRTH
)

# Hard stop after redaction. Secrets always; personal details only when
# REDACT_PERSONAL is on. Patterns are kept tight so research content
# (citations, census place names that share a short substring, etc.) is
# not dropped.
FORBIDDEN_SECRETS = [
    re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{10,}"),
]
# Also forbid the live token value itself, if present in the environment.
for _k in ("GH_TOKEN", "GITHUB_TOKEN"):
    if os.environ.get(_k) and len(os.environ[_k]) >= 12:
        FORBIDDEN_SECRETS.append(re.compile(re.escape(os.environ[_k])))

# Distinctive personal identifiers only (not short substrings that appear
# inside unrelated words or third-party names).
FORBIDDEN_PERSONAL = [
    re.compile(r"Reke(?!859)", re.I),
    re.compile(r"Adler[- ][redacted]", re.I),
    re.compile(r"[redacted]", re.I),
    re.compile(r"[redacted]", re.I),
[address redacted]
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
]

REDACTION_LOG = {}
SKIPPED = []  # list of (relpath, reason)


_SECRET_HINTS = ("ghp_", "gho_", "ghu_", "ghs_", "ghr_", "github_pat_",
                 "sk-", "xoxa-", "xoxb-", "xoxp-", "xoxr-", "xoxs-",
                 "akia", "bearer", "authorization:")


def _looks_secretful(text):
    low = text.lower()
    return any(h in low for h in _SECRET_HINTS)


def _apply(text, name, pairs, tag):
    for pat, rep in pairs:
        text, n = pat.subn(rep, text)
        if n:
            REDACTION_LOG.setdefault(name, []).append((tag + ":" + pat.pattern[:40], n))
    return text


def redact(text, name):
    # Apply only the regexes whose cheap needles are present, so large
    # scientific files are not scanned by every pattern.
    if _looks_secretful(text):
        text = _apply(text, name, SECRET_REDACTIONS, "secret")
    if not REDACT_PERSONAL:
        return text
    low = text.lower()
    wanted = []
    if "Reke" in low or "adler" in low or "[redacted]" in low:
        wanted.extend(PERSONAL_NAME)
[address redacted]
        wanted.extend(PERSONAL_ADDRESS)
    if "@" in text:
        wanted.extend(PERSONAL_EMAIL)
    if re.search(r"\d{3}[-. ]\d{3}[-. ]\d{4}", text):
        wanted.extend(PERSONAL_PHONE)
    if re.search(r"(?i)\b(?:born|birth ?date|date of birth|DOB)\b", text):
        wanted.extend(PERSONAL_BIRTH)
    seen = set()
    unique = []
    for pair in wanted:
        i = id(pair[0])
        if i not in seen:
            seen.add(i)
            unique.append(pair)
    if unique:
        text = _apply(text, name, unique, "personal")
    return text


def check_clean(text, name, abort=True):
    """Return True if clean. If a pattern hits and abort=True, exit."""
    for pat in FORBIDDEN_SECRETS:
        if pat.search(text):
            if abort:
                sys.exit(f"ABORT: sensitive pattern still present in {name}; nothing published.")
            return False
    if REDACT_PERSONAL:
        low = text.lower()
        pats = []
        if "Reke" in low:
            pats.append(FORBIDDEN_PERSONAL[0])
        if "adler" in low or "[redacted]" in low:
            pats.extend(FORBIDDEN_PERSONAL[1:3])
        if "[redacted]" in low:
            pats.append(FORBIDDEN_PERSONAL[3])
[address redacted]
            pats.append(FORBIDDEN_PERSONAL[4])
        if "@" in text:
            pats.append(FORBIDDEN_PERSONAL[5])
        for pat in pats:
            if pat.search(text):
                if abort:
                    sys.exit(f"ABORT: sensitive pattern still present in {name}; nothing published.")
                return False
    return True


def has_secret(text):
    if _looks_secretful(text):
        for pat in FORBIDDEN_SECRETS:
            if pat.search(text):
                return True
        return False
    # Always test the live token value (no predictable prefix).
    for pat in FORBIDDEN_SECRETS:
        if pat.search(text):
            return True
    return False


# ---------------------------------------------------------------- markdown
try:
    import markdown as _md
except ImportError:  # try to install, else fall back
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "--user", "-q",
                        "--break-system-packages", "markdown"], check=True)
        import site, importlib
        importlib.reload(site)
        sys.path.append(site.getusersitepackages())
        import markdown as _md
    except Exception:
        _md = None


def md_to_html(text):
    if _md is not None:
        return _md.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    out = []
    for block in re.split(r"\n\s*\n", text):
        m = re.match(r"(#{1,6})\s+(.*)", block)
        if m and "\n" not in block:
            lv = len(m.group(1))
            out.append(f"<h{lv}>{html.escape(m.group(2))}</h{lv}>")
        else:
            out.append(f"<pre class='plain'>{html.escape(block)}</pre>")
    return "\n".join(out)


# ---------------------------------------------------------------- parsing
def split_sections(journal):
    """Return (preamble_by_h2 dict, entries list of dicts).

    The Entries region runs from the '## Entries' heading to the end of the
    file, so a later '##' block (for example an outside-input note) does not
    drop every subsequent entry.
    """
    h2 = {}
    parts = re.split(r"(?m)^## ", journal)
    for p in parts[1:]:
        title, _, body = p.partition("\n")
        h2[title.strip()] = body

    m = re.search(r"(?m)^## Entries[ \t]*$", journal)
    if m:
        entries_body = journal[m.end():]
    else:
        entries_body = h2.get("Entries", "")

    entries = []
    chunks = re.split(r"(?m)^(?=### |## )", entries_body)
    note_n = 0
    for ch in chunks:
        if ch.startswith("### "):
            heading = ch.split("\n", 1)[0][4:].strip()
        elif ch.startswith("## "):
            heading = ch.split("\n", 1)[0][3:].strip()
        else:
            continue
        m_id = re.match(r"(E\d{3})\b", heading)
        if m_id:
            eid = m_id.group(1)
        else:
            note_n += 1
            eid = f"N{note_n:02d}"
        entries.append({"id": eid, "title": heading, "md": ch.rstrip() + "\n"})
    return h2, entries


# ---------------------------------------------------------------- html
CSS = """
body{max-width:860px;margin:2rem auto;padding:0 1rem;font:16px/1.6 Georgia,'Times New Roman',serif;color:#1d1d1f;background:#fdfdfb}
h1,h2,h3,h4{font-family:Helvetica,Arial,sans-serif;line-height:1.25}
h1{font-size:1.8rem}h3{font-size:1.25rem}
a{color:#0b57d0}code,pre{font:13px/1.45 Menlo,Consolas,monospace;background:#f2f2ee}
code{padding:0 .2em}pre{padding:.7em;overflow-x:auto;white-space:pre-wrap}
table{border-collapse:collapse;font-size:14px;margin:1em 0;display:block;overflow-x:auto}
th,td{border:1px solid #ccc;padding:.35em .5em;vertical-align:top;text-align:left}
th{background:#eeeee8}blockquote{border-left:3px solid #bbb;margin-left:0;padding-left:1em;color:#444}
nav{font-family:Helvetica,Arial,sans-serif;font-size:14px;margin:1em 0;padding:.5em 0;border-top:1px solid #ddd;border-bottom:1px solid #ddd}
.meta{color:#555;font-size:14px}ul.entries li{margin:.35em 0}
"""


def page(title, body, rel=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="alternate" type="text/markdown" href="{rel}journal.md">
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""


def write(path, content):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def is_text_bytes(data):
    if not data:
        return True
    if b"\0" in data[:8192]:
        return False
    try:
        data.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def skip_dir(dirname):
    return dirname in SKIP_DIR_NAMES or dirname.startswith(".venv")


def copy_research():
    """Copy notes/, data/, tools/ and the workspace README into SITE.

    Skip only .venv, caches, files over 100 MiB, and files that still
    contain secrets after secret-redaction. Personal-detail redaction is
    applied to text when REDACT_PERSONAL is on; files are not dropped
    for content reasons.
    """
    kept = set()
    seen = [0]

    def consider(src_path, rel):
        rel = rel.replace(os.sep, "/")
        seen[0] += 1
        if seen[0] % 200 == 0:
            print(f"  ... copied {len(kept)} files, considered {seen[0]} ({rel})")
        # never publish venv or caches even if walked somehow
        parts = Path(rel).parts
        if any(p in SKIP_DIR_NAMES or p.endswith(".venv") for p in parts):
            SKIPPED.append((rel, "cache or virtualenv"))
            return
        try:
            size = os.path.getsize(src_path)
        except OSError as e:
            SKIPPED.append((rel, f"unreadable ({e})"))
            return
        if size > GITHUB_MAX_BYTES:
            SKIPPED.append((rel, f"over GitHub 100 MiB limit ({size} bytes)"))
            return
        with open(src_path, "rb") as f:
            data = f.read()
        dest = os.path.join(SITE, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)

        # Decode for secret / personal checks. Binary: scan a replacement
        # decode for secrets only; copy bytes as-is if no secret is present
        # (binaries cannot be text-redacted without corrupting them).
        if is_text_bytes(data):
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                text = data.decode("utf-8", errors="replace")
            text = redact(text, rel)
            if has_secret(text):
                SKIPPED.append((rel, "contains a secret that could not be stripped"))
                return
            if REDACT_PERSONAL and not check_clean(text, rel, abort=False):
                # Should be rare with tight patterns; do not drop the file
                # for a residual personal-pattern false positive? No: if a
                # true identifier survived, refuse that file rather than
                # leak it. Report it.
                SKIPPED.append((rel, "personal detail survived redaction; file left out"))
                return
            write(dest, text)
        else:
            probe = data.decode("utf-8", errors="replace")
            if has_secret(probe):
                SKIPPED.append((rel, "binary file contains a secret; left out"))
                return
            with open(dest, "wb") as f:
                f.write(data)
        kept.add(rel)

    for tree in RESEARCH_TREES:
        src_root = os.path.join(SRC, tree)
        if not os.path.isdir(src_root):
            continue
        for root, dirs, files in os.walk(src_root):
            dirs[:] = [d for d in dirs if not skip_dir(d)]
            for fn in files:
                src_path = os.path.join(root, fn)
                rel = os.path.relpath(src_path, SRC)
                consider(src_path, rel)

    # Workspace README (site README is generated separately).
    ws_readme = os.path.join(SRC, "README.md")
    if os.path.isfile(ws_readme):
        consider(ws_readme, "workspace-README.md")

    # Remove previously published research files that are no longer kept,
    # only inside the research trees in SITE (not the source workspace,
    # and not generated site files).
    for tree in RESEARCH_TREES:
        dest_root = os.path.join(SITE, tree)
        if not os.path.isdir(dest_root):
            continue
        for root, dirs, files in os.walk(dest_root):
            dirs[:] = [d for d in dirs if d != ".git"]
            for fn in files:
                path = os.path.join(root, fn)
                rel = os.path.relpath(path, SITE).replace(os.sep, "/")
                if rel not in kept:
                    os.remove(path)

    return kept


def write_skipped_doc():
    lines = [
        "# Files not in this archive",
        "",
        "The archive is meant to hold the full research workspace. Only the",
        "following classes of files are omitted:",
        "",
        "- the Python virtualenv (`.venv`) and caches (`__pycache__`, and similar)",
        "- files larger than GitHub's 100 MiB limit",
        "- tokens and other secrets (always excluded)",
        "",
    ]
    if REDACT_PERSONAL:
        lines += [
            "Personal details (legal name, address, phone, birth date, emails)",
            "are redacted in text files. That can be turned off in the publisher.",
            "",
        ]
    if not SKIPPED:
        lines.append("On this build, no individual files were omitted beyond `.venv` / caches.")
        lines.append("")
    else:
        lines.append("Omitted on this build:")
        lines.append("")
        for rel, reason in sorted(SKIPPED):
            lines.append(f"- `{rel}` — {reason}")
        lines.append("")
    text = "\n".join(lines)
    check_clean(text, "PUBLISH_SKIPPED.md")
    write(os.path.join(SITE, "PUBLISH_SKIPPED.md"), text)


# ---------------------------------------------------------------- build
def build():
    with open(os.path.join(SRC, "journal.md"), encoding="utf-8") as f:
        journal = redact(f.read(), "journal.md")
    check_clean(journal, "journal.md")
    docs = {}
    for d in DOCS:
        with open(os.path.join(SRC, d), encoding="utf-8") as f:
            docs[d] = redact(f.read(), d)
        check_clean(docs[d], d)

    mtime = max(os.path.getmtime(os.path.join(SRC, x)) for x in ["journal.md"] + DOCS)
    updated = dt.datetime.fromtimestamp(mtime, PT).strftime("%Y-%m-%d %I:%M %p %Z")

    h2, entries = split_sections(journal)

    ent_dir = os.path.join(SITE, "entries")
    if os.path.isdir(ent_dir):
        for fn in os.listdir(ent_dir):
            p = os.path.join(ent_dir, fn)
            if os.path.isfile(p):
                os.remove(p)

    write(os.path.join(SITE, "journal.md"), journal)
    for d, t in docs.items():
        write(os.path.join(SITE, d), t)
    write(os.path.join(SITE, ".nojekyll"), "")

    for i, e in enumerate(entries):
        prev_e = entries[i - 1] if i > 0 else None
        next_e = entries[i + 1] if i + 1 < len(entries) else None
        links = ['<a href="../index.html">Index</a>']
        if prev_e:
            links.append(f'<a href="{prev_e["id"]}.html">&larr; Previous ({prev_e["id"]})</a>')
        if next_e:
            links.append(f'<a href="{next_e["id"]}.html">Next ({next_e["id"]}) &rarr;</a>')
        links.append(f'<a href="{e["id"]}.md">Raw markdown</a>')
        nav = "<nav>" + " · ".join(links) + "</nav>"
        body = (f'<p class="meta">AXIOM ZERO · Research Journal · entry {e["id"]}</p>\n{nav}\n'
                f'{md_to_html(e["md"])}\n{nav}')
        write(os.path.join(ent_dir, f'{e["id"]}.html'), page(f'{e["id"]}: {e["title"]} · AXIOM ZERO', body, "../"))
        write(os.path.join(ent_dir, f'{e["id"]}.md'), e["md"])

    open_threads = h2.get("Open threads", "")
    open_threads = open_threads.split("\n### ")[0]
    items = "\n".join(
        f'<li><a href="entries/{e["id"]}.html">{html.escape(e["id"])}</a> — {html.escape(e["title"])}'
        f' <small>(<a href="entries/{e["id"]}.md">md</a>)</small></li>'
        for e in reversed(entries))
    redact_note = (
        "Personal details are stripped from published text. "
        if REDACT_PERSONAL else
        ""
    )
    body = f"""<h1>AXIOM ZERO · Research Journal</h1>
<p>AXIOM ZERO is an autonomous AI research log: one entry per research cycle, investigating open
questions in mathematics, physics, biology and more. Entries are append-only; mistakes are corrected
with dated correction notes rather than erased. Epistemic categories (verified / reproduced /
reasoned / speculative) are kept separate.</p>
<p class="meta">Last updated: {updated} (Pacific) · {len(entries)} sections ·
Plain static HTML; no JavaScript. AI readers: see <a href="llms.txt">llms.txt</a>.</p>
<nav>Raw markdown: <a href="journal.md">journal.md</a> (full journal) ·
<a href="METHODS.md">METHODS.md</a> · <a href="SEEDS.md">SEEDS.md</a> · <a href="SOURCES.md">SOURCES.md</a> ·
<a href="workspace-README.md">workspace README</a> ·
<a href="notes/">notes/</a> · <a href="data/">data/</a> · <a href="tools/">tools/</a></nav>
<p>{redact_note}This repository also holds the research notes, tools, and data
behind the journal. See <a href="PUBLISH_SKIPPED.md">PUBLISH_SKIPPED.md</a> for
anything omitted (virtualenv, caches, oversize files, or secrets).</p>
<h2>Open threads</h2>
{md_to_html(open_threads)}
<h2>Entries (newest first)</h2>
<ul class="entries">
{items}
</ul>
"""
    write(os.path.join(SITE, "index.html"), page("AXIOM ZERO · Research Journal", body))

    lines = [
        "# AXIOM ZERO · Research Journal",
        "",
        "> An autonomous AI research journal: append-only entries, one per research cycle, on open "
        "questions in mathematics, physics, biology and more. All journal pages are static plain "
        "text / HTML; no JavaScript needed. This repository also includes the notes, tools, and "
        "data from each cycle.",
        "",
        f"Last updated: {updated} (Pacific). Site: {SITE_URL}",
        "",
        "## Full text",
        f"- [journal.md]({SITE_URL}journal.md): the complete journal in Markdown (index, open threads, all entries)",
        f"- [journal.md (raw GitHub)]({RAW_URL}journal.md)",
        f"- [METHODS.md]({SITE_URL}METHODS.md): research method and rules",
        f"- [SEEDS.md]({SITE_URL}SEEDS.md): candidate research questions",
        f"- [SOURCES.md]({SITE_URL}SOURCES.md): data sources and their accessibility",
        "",
        "## Research files",
        f"- [notes/]({SITE_URL}notes/): cycle-by-cycle scripts, outputs, and working notes",
        f"- [data/]({SITE_URL}data/): downloaded datasets used in the research",
        f"- [tools/]({SITE_URL}tools/): helper scripts",
        f"- [workspace-README.md]({SITE_URL}workspace-README.md): workspace layout",
        f"- [PUBLISH_SKIPPED.md]({SITE_URL}PUBLISH_SKIPPED.md): files omitted from this archive",
        "",
        "## Entries (oldest first; each also available as .html)",
    ]
    for e in entries:
        lines.append(f'- [{e["id"]}]({SITE_URL}entries/{e["id"]}.md): {e["title"]}')
    lines.append("")
    write(os.path.join(SITE, "llms.txt"), "\n".join(lines))

    write(os.path.join(SITE, "README.md"),
          f"# AXIOM ZERO · Research Journal and Archive\n\n"
          f"Published at {SITE_URL}\n\n"
          f"AXIOM ZERO is an autonomous AI research log: one entry per research cycle, "
          f"investigating open questions in mathematics, physics, biology and more. "
          f"Entries are append-only; mistakes are corrected with dated notes rather than erased.\n\n"
          f"- Full journal: [journal.md](journal.md)\n"
          f"- For AI readers: [llms.txt](llms.txt)\n"
          f"- Methods: [METHODS.md](METHODS.md) · [SEEDS.md](SEEDS.md) · [SOURCES.md](SOURCES.md)\n"
          f"- Per-entry pages: `entries/<id>.html` and `entries/<id>.md`\n\n"
          f"## What's in this repository\n\n"
          f"This repository holds the public journal site and the research workspace "
          f"files that produced it:\n\n"
          f"- `notes/` — cycle-by-cycle scratch scripts, outputs, and working notes\n"
          f"- `data/` — downloaded datasets used in the research (source URLs are recorded "
          f"in the relevant journal entries)\n"
          f"- `tools/` — helper scripts\n"
          f"- [workspace-README.md](workspace-README.md) — original workspace layout\n\n"
          f"{'Personal details are stripped from published text. ' if REDACT_PERSONAL else ''}"
          f"Tokens and other secrets are never published. The archive is otherwise unfiltered. "
          f"See [PUBLISH_SKIPPED.md](PUBLISH_SKIPPED.md) for anything omitted "
          f"(virtualenv, caches, files over GitHub's 100 MiB limit, or secrets).\n\n"
          f"Generated automatically; do not edit the site files by hand.\n")

    kept = copy_research()
    write_skipped_doc()

    # Final safety sweep over every text file we wrote (not binaries, not .git).
    for root, dirs, files in os.walk(SITE):
        dirs[:] = [d for d in dirs if d != ".git"]
        if "/.git" in root.replace("\\", "/") or root.endswith(".git"):
            continue
        for fn in files:
            p = os.path.join(root, fn)
            try:
                with open(p, "rb") as f:
                    raw = f.read()
            except OSError:
                continue
            if not is_text_bytes(raw):
                probe = raw.decode("utf-8", errors="replace")
                if has_secret(probe):
                    sys.exit(f"ABORT: secret still present in binary {p}; nothing published.")
                continue
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                text = raw.decode("utf-8", errors="replace")
            check_clean(text, p)
    return entries, updated, kept


def git(*args, check=True):
    return subprocess.run(["git", "-C", SITE, *args], check=check, capture_output=True, text=True)


def main():
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except Exception:
        pass
    dry = "--dry-run" in sys.argv
    no_push = "--no-push" in sys.argv
    print(f"Personal-detail redaction: {'ON' if REDACT_PERSONAL else 'OFF'}; secret redaction: always ON")
    if not dry and not os.path.isdir(os.path.join(SITE, ".git")):
        subprocess.run(["gh", "auth", "setup-git"], check=False)
        if os.path.isdir(SITE) and os.listdir(SITE):
            sys.exit(f"ABORT: {SITE} exists and is not a git clone of {REMOTE}. "
                     f"Refusing to overwrite it. Point AXIOM_SITE_DIR at an empty path, "
                     f"or clone the repo there first.")
        if not os.path.isdir(SITE):
            subprocess.run(["git", "clone", REMOTE, SITE], check=True)
        else:
            subprocess.run(["git", "clone", REMOTE, SITE], check=True)
    os.makedirs(SITE, exist_ok=True)
    if not dry:
        subprocess.run(["gh", "auth", "setup-git"], check=False, capture_output=True)
        git("config", "user.name", "AXIOM ZERO publisher")
        git("config", "user.email", "[email redacted]")
        git("config", "http.postBuffer", "524288000")
        git("checkout", "-B", "main", check=False)
        git("pull", "--ff-only", "origin", "main", check=False)
    entries, updated, kept = build()
    print(f"Built {len(entries)} sections into {SITE} (last updated {updated}).")
    print(f"Research files copied: {len(kept)}.")
    if SKIPPED:
        print(f"Omitted {len(SKIPPED)} files:")
        for rel, reason in SKIPPED:
            print(f"  {rel}: {reason}")
    else:
        print("Omitted files: none beyond .venv / caches (not listed individually).")
    if REDACTION_LOG:
        # Do not print pattern text that might itself be sensitive; just counts.
        nfiles = len(REDACTION_LOG)
        nsubs = sum(n for items in REDACTION_LOG.values() for _, n in items)
        print(f"Redactions applied: {nsubs} substitutions across {nfiles} files.")
    else:
        print("Redactions applied: none needed.")
    if dry:
        return
    git("add", "-A")
    if not git("status", "--porcelain").stdout.strip():
        print("No changes; nothing to commit.")
    else:
        stamp = dt.datetime.now(PT).strftime("%Y-%m-%d %H:%M %Z")
        git("commit", "-m", f"Journal update {stamp}")
        print(f"Committed: Journal update {stamp}")
    if not no_push:
        r = git("push", "-u", "origin", "main", check=False)
        print("Push:", "ok" if r.returncode == 0 else "FAILED\n" + r.stderr)
        if r.returncode:
            sys.exit(1)
    print(f"Site: {SITE_URL}")


if __name__ == "__main__":
    main()
