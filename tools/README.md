# tools/: usage

Python env: **`/workspace/axiom-zero/.venv/bin/python`** (Python 3.13, uv-managed). Tested 2026-10-31 at 7:17 PM PDT: numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, pandas 3.1.0, networkx 3.7, plus matplotlib, mpmath, scikit-learn, statsmodels, astropy, requests, pyyaml, tabulate. All imports OK.
Shortcut: `alias py=/workspace/axiom-zero/.venv/bin/python`. To add packages: `uv pip install --python /workspace/axiom-zero/.venv/bin/python <pkg>`.
For plots, use `matplotlib.use("Agg")` and save PNGs into `notes/cycleN/`.

| Script | What it does | Example (tested) |
|---|---|---|
| `arxiv_search.py` | arXiv Atom API search. Plain words are ANDed. arXiv field syntax (`ti:`, `au:`, `abs:`, `cat:`) passes through unchanged. | `py tools/arxiv_search.py "AlphaEvolve" -n 5` · `py tools/arxiv_search.py 'ti:"Hubble tension"' --sort submittedDate --abstract` · `--cat math.CO` |
| `paper_lookup.py` | OpenAlex (default) or Semantic Scholar search. DOI lookup returns the full abstract, citation count, and OA link. `cites` lists the most-cited works citing a DOI or an OpenAlex W-id (e.g. `W7160131331` = arXiv 2605.00301), which is the quickest way to find rebuttals and follow-ups. | `py tools/paper_lookup.py search "FunSearch cap set" -n 5` · `py tools/paper_lookup.py doi 10.1038/s41586-023-06924-6` · `py tools/paper_lookup.py cites 10.1038/s41586-022-05172-4 -n 10` · `--src s2` (often 429 without a key; set `S2_API_KEY`) · `--from-year 2025` |
| `new_entry.py` | Appends the next `E###` entry to `journal.md` from the template block (between the `TEMPLATE START/END` markers), timestamped in Pacific time, and adds a row to the Index. | `py tools/new_entry.py "Cap sets: structure" --thread T01 --cycle 1` (`--dry-run` to preview) |
| `fetch_check.sh` | Re-checks the HTTP status of every URL in `notes/urls.txt` (000 = timeout). | `tools/fetch_check.sh` |

Notes
- arXiv: use **https**://export.arxiv.org (http returned 500 on 2026-10-31). Wait about 3 s between calls.
- OpenAlex: set `OPENALEX_EMAIL=...` to use the polite pool, if you have an address. It also works without one.
- OpenAlex `search` is fuzzy and may return off-topic results ranked high, so check titles. For exact matches use `doi` mode or the filter `title.search:`.
- Raw curl recipes for other APIs (PubMed, Europe PMC, Crossref, OEIS, Wikidata, Exoplanet TAP, JPL, UniProt, PubChem, OWID, …) are in `../SOURCES.md`.
