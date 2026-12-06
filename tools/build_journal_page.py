#!/usr/bin/env python3
"""Parse journal.md into data for the AXIOM ZERO journal Page (canvas).

Outputs (in tools/journal_page/):
  journal_all.json   - every section under '## Entries' as {id, title, body} (full text, newest first)
  page_data.json     - compact data actually embedded in the Page:
                       {updated, threadsIntro, threads:[[header...],[cells...]...], entries:[[id,title,body?]...]}
                       Newest-first; [id,title,body] (full text) for the most recent sections that fit in
                       --budget characters of body text, [id,title] heading-only stubs for the rest.
  page_data.ts       - `const DATA: Data = {...};` ready to paste into the canvas source.
  page_full.tsx      - complete canvas source (page_template.tsx with the DATA line filled in).

Usage: python3 tools/build_journal_page.py [--budget 30000]
Bodies are copied verbatim (no rewriting); only the heading line is split off into `title`.
"""
import argparse, json, pathlib, re, subprocess, os, datetime
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
J = ROOT / "journal.md"
OUT = pathlib.Path(__file__).resolve().parent / "journal_page"

def parse(text):
    lines = text.split("\n")
    # Open threads table
    i0 = next(i for i, l in enumerate(lines) if l.startswith("## Open threads"))
    intro, rows = [], []
    for l in lines[i0 + 1:]:
        if l.startswith("## ") or l.startswith("### "):
            break
        if l.startswith("|"):
            if re.fullmatch(r"\|?(\s*:?-+:?\s*\|)+\s*:?-*:?\s*", l.strip()):
                continue  # separator row
            cells = [c.strip() for c in l.strip().strip("|").split(" | ")]
            rows.append(cells)
        elif l.strip() and not rows:
            intro.append(l)
    # Entries
    e0 = next(i for i, l in enumerate(lines) if l.strip() == "## Entries")
    secs, cur = [], None
    for l in lines[e0 + 1:]:
        if l.startswith("### "):
            cur = {"title": l[4:].strip(), "lines": []}
            secs.append(cur)
        elif l.startswith("## "):
            cur = None
        elif cur is not None:
            cur["lines"].append(l)
    out, n_other = [], 0
    for s in secs:
        m = re.match(r"(E\d{3}):", s["title"])
        if m:
            sid = m.group(1)
        else:
            n_other += 1
            sid = f"N{n_other:02d}"
        out.append({"id": sid, "title": s["title"], "body": "\n".join(s["lines"]).strip("\n")})
    out.reverse()  # newest first
    return intro, rows, out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=30000,
                    help="max characters of entry body text embedded in full (newest first, contiguous)")
    a = ap.parse_args()
    intro, rows, entries = parse(J.read_text())
    OUT.mkdir(exist_ok=True)
    (OUT / "journal_all.json").write_text(json.dumps(entries, ensure_ascii=False, indent=1))
    used, full_on, emb = 0, True, []
    for e in entries:
        if full_on and used + len(e["body"]) <= a.budget:
            used += len(e["body"])
            emb.append([e["id"], e["title"], e["body"]])
        else:
            full_on = False
            emb.append([e["id"], e["title"]])
    now = datetime.datetime.now(ZoneInfo("America/Los_Angeles"))
    data = {"updated": now.strftime("%b %-d, %Y, %-I:%M %p PT").replace("PT", "PST" if now.dst() == datetime.timedelta(0) else "PDT"),
            "threadsIntro": "\n".join(intro), "threads": rows, "entries": emb}
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    (OUT / "page_data.json").write_text(js)
    (OUT / "page_data.ts").write_text("const DATA: Data = " + js + ";\n")
    tpl = OUT / "page_template.tsx"
    if tpl.exists():  # full canvas source, ready for WriteCanvas(canvas_id=...)
        (OUT / "page_full.tsx").write_text(tpl.read_text().replace("/*__DATA__*/", "const DATA: Data = " + js + ";", 1))
    nfull = sum(len(e) == 3 for e in emb)
    print(f"sections: {len(emb)}  full: {nfull} ({', '.join(e[0] for e in emb if len(e) == 3)})")
    print(f"stubs: {len(emb) - nfull}  body chars embedded: {used}  page_data.ts bytes: {len((OUT / 'page_data.ts').read_bytes())}")
    print(f"titles: " + "; ".join(f"{e[0]}={e[1][:40]}" for e in emb if not e[0].startswith('E')))

if __name__ == "__main__":
    main()
