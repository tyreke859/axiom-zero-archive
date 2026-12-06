#!/usr/bin/env python3
"""Look up papers via OpenAlex (default) or Semantic Scholar.
Usage:
  paper_lookup.py search "query" [-n 10] [--src openalex|s2] [--from-year 2020]
  paper_lookup.py doi 10.1038/nature14539          # details incl. abstract, citations, OA link
  paper_lookup.py cites 10.1038/nature14539 [-n 10] # most-cited works citing this DOI (OpenAlex)
OpenAlex needs no key (polite pool: set OPENALEX_EMAIL). Semantic Scholar: no key needed but rate-limited (~1 req/s; 429s happen) - set S2_API_KEY if available.
"""
import argparse, json, os, sys, time, urllib.parse, urllib.request
def get(url, headers=None):
    h = {"User-Agent": "axiom-zero/0.1"}; h.update(headers or {})
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 429 and i < 3: time.sleep(2 * (i + 1)); continue
            raise
def oa_abstract(inv):
    if not inv: return ""
    pos = sorted((i, w) for w, ii in inv.items() for i in ii); return " ".join(w for _, w in pos)
def oa_fmt(w, full=False):
    au = [x["author"]["display_name"] for x in w.get("authorships", [])]
    oa = (w.get("open_access") or {}).get("oa_url") or ""
    s = f"- {w.get('display_name')}\n  {', '.join(au[:4])}{' et al.' if len(au)>4 else ''} | {w.get('publication_year')} | cites: {w.get('cited_by_count')} | doi: {w.get('doi')} | oa: {oa}\n  id: {w.get('id')}"
    ab = oa_abstract(w.get("abstract_inverted_index"))
    if ab: s += "\n  > " + (ab if full else ab[:300] + "...")
    return s
MAIL = os.environ.get("OPENALEX_EMAIL", "")
def oa_url(path, params):
    if MAIL: params["mailto"] = MAIL
    return "https://api.openalex.org/" + path + "?" + urllib.parse.urlencode(params)
p = argparse.ArgumentParser(); p.add_argument("mode", choices=["search", "doi", "cites"]); p.add_argument("arg")
p.add_argument("-n", type=int, default=10); p.add_argument("--src", default="openalex"); p.add_argument("--from-year", type=int)
a = p.parse_args()
if a.mode == "search" and a.src == "s2":
    params = {"query": a.arg, "limit": a.n, "fields": "title,year,authors,citationCount,externalIds,openAccessPdf,tldr,url"}
    if a.from_year: params["year"] = f"{a.from_year}-"
    hdr = {"x-api-key": os.environ["S2_API_KEY"]} if os.environ.get("S2_API_KEY") else {}
    r = get("https://api.semanticscholar.org/graph/v1/paper/search?" + urllib.parse.urlencode(params), hdr)
    print(f"# Semantic Scholar: {a.arg} (total {r.get('total')})\n")
    for d in r.get("data", []):
        au = ", ".join(x["name"] for x in d.get("authors", [])[:4])
        tl = (d.get("tldr") or {}).get("text") or ""
        print(f"- {d['title']}\n  {au} | {d.get('year')} | cites: {d.get('citationCount')} | doi: {(d.get('externalIds') or {}).get('DOI')} | {d.get('url')}" + (f"\n  tldr: {tl}" if tl else "") + "\n")
elif a.mode == "search":
    params = {"search": a.arg, "per-page": a.n}
    if a.from_year: params["filter"] = f"from_publication_date:{a.from_year}-01-01"
    r = get(oa_url("works", params))
    print(f"# OpenAlex: {a.arg} (total {r['meta']['count']})\n")
    for w in r["results"]: print(oa_fmt(w) + "\n")
elif a.mode == "doi":
    doi = a.arg.replace("https://doi.org/", "")
    print(oa_fmt(get(oa_url(f"works/doi:{doi}", {})), full=True))
else:
    doi = a.arg.replace("https://doi.org/", "").replace("https://openalex.org/", "")
    import re as _re
    wid = doi if _re.fullmatch(r"W\d+", doi) else get(oa_url(f"works/doi:{doi}", {}))["id"].split("/")[-1]
    r = get(oa_url("works", {"filter": f"cites:{wid}", "sort": "cited_by_count:desc", "per-page": a.n}))
    print(f"# Works citing {doi} ({r['meta']['count']} total), most-cited first\n")
    for w in r["results"]: print(oa_fmt(w) + "\n")
