#!/usr/bin/env python3
"""Literature query helper. Logs every query to querylog.tsv.
Usage:
  q.py arxiv "<search_query>" [max]          (arXiv API search_query syntax)
  q.py arxivid id1,id2,...                   (fetch by id)
  q.py oa "<free text>" [max]                (OpenAlex search)
  q.py oadoi <doi>                           (OpenAlex by DOI)
  q.py cr "<free text>" [max]                (Crossref query.bibliographic)
  q.py crdoi <doi>
"""
import sys, json, urllib.request, urllib.parse, xml.etree.ElementTree as ET, datetime, os, re, time

LOG = os.environ.get("LIT_QUERYLOG", "querylog.tsv")
UA = {"User-Agent": "lit-review-script/0.1"}

def get(url):
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            err = e
            time.sleep(8 * (i + 1))
    raise err

def log(src, q, n):
    with open(LOG, "a") as f:
        f.write(f"{datetime.date.today()}\t{src}\t{q}\t{n}\n")

NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

def arxiv_parse(xml):
    root = ET.fromstring(xml)
    out = []
    for e in root.findall("a:entry", NS):
        aid = e.find("a:id", NS).text.rsplit("/abs/", 1)[-1]
        title = " ".join(e.find("a:title", NS).text.split())
        auth = [a.find("a:name", NS).text for a in e.findall("a:author", NS)]
        pub = e.find("a:published", NS).text[:10]
        summ = " ".join(e.find("a:summary", NS).text.split())
        jr = e.find("arxiv:journal_ref", NS)
        doi = e.find("arxiv:doi", NS)
        out.append(dict(id=aid, title=title, authors=auth, published=pub, summary=summ,
                        journal_ref=jr.text if jr is not None else None,
                        doi=doi.text if doi is not None else None))
    tot = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    return out, (tot.text if tot is not None else "?")

def show_arxiv(items, full):
    for it in items:
        a = it["authors"]
        au = ", ".join(a[:4]) + (" et al." if len(a) > 4 else "")
        print(f"[{it['id']}] {it['published']} | {it['title']} | {au} | JR={it['journal_ref']} DOI={it['doi']}")
        if full:
            print("   ABS:", it["summary"][:full])

def main():
    mode = sys.argv[1]
    full = int(os.environ.get("ABS", "0"))
    if mode == "arxiv":
        q = sys.argv[2]; mx = sys.argv[3] if len(sys.argv) > 3 else "20"
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": q, "max_results": mx, "sortBy": "relevance"})
        items, tot = arxiv_parse(get(url))
        log("arXiv API", q, f"total={tot}")
        print("TOTAL", tot); show_arxiv(items, full)
    elif mode == "arxivid":
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"id_list": sys.argv[2], "max_results": 100})
        items, tot = arxiv_parse(get(url))
        show_arxiv(items, full)
    elif mode == "oa":
        q = sys.argv[2]; mx = sys.argv[3] if len(sys.argv) > 3 else "20"
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"search": q, "per-page": mx})
        d = json.loads(get(url))
        log("OpenAlex", q, f"total={d['meta']['count']}")
        print("TOTAL", d["meta"]["count"])
        for w in d["results"]:
            au = ", ".join(x["author"]["display_name"] for x in w["authorships"][:4])
            src = (w.get("primary_location") or {}).get("source") or {}
            print(f"[{w.get('doi')}] {w.get('publication_year')} | {w.get('title')} | {au} | {src.get('display_name')} | cites={w.get('cited_by_count')}")
            if full and w.get("abstract_inverted_index"):
                inv = w["abstract_inverted_index"]; pos = {}
                for k, v in inv.items():
                    for p in v: pos[p] = k
                print("   ABS:", " ".join(pos[i] for i in sorted(pos))[:full])
    elif mode == "oadoi":
        d = json.loads(get("https://api.openalex.org/works/doi:" + sys.argv[2]))
        au = ", ".join(x["author"]["display_name"] for x in d["authorships"])
        src = (d.get("primary_location") or {}).get("source") or {}
        b = d.get("biblio", {})
        print(f"{d.get('doi')} | {d.get('publication_year')} | {d.get('title')} | {au} | {src.get('display_name')} vol={b.get('volume')} issue={b.get('issue')} p={b.get('first_page')}-{b.get('last_page')} | cites={d.get('cited_by_count')}")
        if full and d.get("abstract_inverted_index"):
            inv = d["abstract_inverted_index"]; pos = {}
            for k, v in inv.items():
                for p in v: pos[p] = k
            print("   ABS:", " ".join(pos[i] for i in sorted(pos))[:full])
    elif mode == "cr":
        q = sys.argv[2]; mx = sys.argv[3] if len(sys.argv) > 3 else "20"
        url = "https://api.crossref.org/works?" + urllib.parse.urlencode(
            {"query.bibliographic": q, "rows": mx})
        d = json.loads(get(url))
        log("Crossref", q, f"total={d['message']['total-results']}")
        for w in d["message"]["items"]:
            au = ", ".join((x.get("family") or x.get("name", "")) for x in w.get("author", [])[:4])
            yr = (w.get("issued", {}).get("date-parts") or [[None]])[0][0]
            print(f"[{w.get('DOI')}] {yr} | {(w.get('title') or [''])[0]} | {au} | {(w.get('container-title') or [''])[0]}")
    elif mode == "crdoi":
        d = json.loads(get("https://api.crossref.org/works/" + sys.argv[2]))["message"]
        au = ", ".join(f"{x.get('given','')} {x.get('family','')}".strip() for x in d.get("author", []))
        yr = (d.get("issued", {}).get("date-parts") or [[None]])[0][0]
        print(f"{d.get('DOI')} | {yr} | {(d.get('title') or [''])[0]} | {au} | {(d.get('container-title') or [''])[0]} vol={d.get('volume')} issue={d.get('issue')} page={d.get('page')} art={d.get('article-number')}")

main()
