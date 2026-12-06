#!/usr/bin/env python3
"""Search arXiv via its public Atom API.
Usage: arxiv_search.py "query terms" [-n 10] [--sort relevance|submittedDate|lastUpdatedDate] [--cat physics.gen-ph]
Query syntax: plain words search all fields; or use arXiv fields: ti:, au:, abs:, cat:, e.g. 'ti:"dark energy" AND cat:astro-ph.CO'
"""
import argparse, urllib.parse, urllib.request, xml.etree.ElementTree as ET, textwrap, time
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
p = argparse.ArgumentParser()
p.add_argument("query"); p.add_argument("-n", type=int, default=10)
p.add_argument("--sort", default="relevance"); p.add_argument("--cat", default=None)
p.add_argument("--abstract", action="store_true", help="print full abstracts")
a = p.parse_args()
q = a.query if any(k in a.query for k in ("ti:", "au:", "abs:", "cat:", "all:")) else "all:" + " AND all:".join(f'"{w}"' if " " in w else w for w in a.query.split())
if a.cat: q = f"({q}) AND cat:{a.cat}"
url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"search_query": q, "max_results": a.n, "sortBy": a.sort, "sortOrder": "descending"})
for attempt in range(3):
    try:
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "axiom-zero/0.1"}), timeout=30).read(); break
    except Exception as e:
        if attempt == 2: raise
        time.sleep(3)
root = ET.fromstring(data)
entries = root.findall("a:entry", NS)
print(f"# arXiv: {q}  ({len(entries)} shown)\n")
for e in entries:
    t = " ".join(e.find("a:title", NS).text.split())
    au = [x.find("a:name", NS).text for x in e.findall("a:author", NS)]
    pub = e.find("a:published", NS).text[:10]
    link = e.find("a:id", NS).text
    cat = e.find("arxiv:primary_category", NS).attrib.get("term")
    s = " ".join(e.find("a:summary", NS).text.split())
    print(f"- {t}\n  {', '.join(au[:4])}{' et al.' if len(au)>4 else ''} | {pub} | {cat} | {link}")
    print(textwrap.indent(textwrap.fill(s if a.abstract else s[:300] + ("..." if len(s) > 300 else ""), 100), "  > ") + "\n")
