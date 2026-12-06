#!/usr/bin/env python3
"""Append a dated entry (from the template in journal.md) to the end of journal.md and add it to the index.
Usage: new_entry.py "Short title" [--thread T03] [--cycle N] [--dry-run]
Prints the entry ID. Then edit the entry's placeholders in journal.md.
"""
import argparse, datetime, pathlib, re
J = pathlib.Path(__file__).resolve().parent.parent / "journal.md"
p = argparse.ArgumentParser(); p.add_argument("title"); p.add_argument("--thread", default="—")
p.add_argument("--cycle", default=None); p.add_argument("--dry-run", action="store_true")
a = p.parse_args()
txt = J.read_text()
m = re.search(r"<!-- TEMPLATE START -->\n```markdown\n(.*?)```\n<!-- TEMPLATE END -->", txt, re.S)
if not m: raise SystemExit("template markers not found in journal.md")
tpl = m.group(1)
from zoneinfo import ZoneInfo
now = datetime.datetime.now(ZoneInfo("America/Los_Angeles"))
ids = [int(x) for x in re.findall(r"^### E(\d{3})", txt, re.M)]
eid = f"E{(max(ids) + 1 if ids else 1):03d}"
cyc = a.cycle or str(len(ids))
entry = (tpl.replace("{ID}", eid).replace("{TITLE}", a.title).replace("{DATE}", now.strftime("%Y-%m-%d %H:%M %Z"))
            .replace("{CYCLE}", cyc).replace("{THREADS}", a.thread))
idx_line = f"| {eid} | {now:%Y-%m-%d} | {a.title} | {a.thread} |\n"
if a.dry_run: print(entry); raise SystemExit
txt = txt.replace("<!-- INDEX END -->", idx_line + "<!-- INDEX END -->", 1)
txt = txt.rstrip("\n") + "\n\n" + entry
J.write_text(txt)
print(f"{eid} appended to {J}")
