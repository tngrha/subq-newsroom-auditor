#!/usr/bin/env python3
"""One-Shot Newsroom Auditor: whole CanusaNews archive -> ONE SubQ Savant request. No RAG, no chunking."""
import os, json, sys, urllib.request, re
SITEMAP="https://canusanews.com/sitemap.xml"
def corpus():
    req=urllib.request.Request(SITEMAP,headers={"User-Agent":"Mozilla/5.0"}); xml=urllib.request.urlopen(req,timeout=30).read().decode()
    urls=re.findall(r"<loc>([^<]+)</loc>",xml)
    arts=[u for u in urls if "/articles/" in u]
    return arts
def prompt(urls):
    body="\n".join(f"[{i+1}] {u}" for i,u in enumerate(urls))
    return f"""You are auditing an entire news archive in ONE request. Below are {len(urls)} article URLs (slugs encode headlines/dates/topics).
Tasks: 1) duplicate/near-duplicate clusters 2) likely factual contradictions to verify 3) entity timelines across articles 4) orphan stories never followed up.
Cite article numbers. Be specific, no fabrication.
ARCHIVE:\n{body}"""
def main():
    urls=corpus(); p=prompt(urls)
    print(f"articles={len(urls)} prompt_chars={len(p)} est_tokens={len(p)//4}")
    key=os.environ.get("SUBQ_API_KEY")
    if not key: print("BLOCKER: SUBQ_API_KEY not set (rotate in console.subq.ai, no top-up)"); return 2
    req=urllib.request.Request("https://api.subq.ai/v1/chat/completions",
      data=json.dumps({"model":"subq-savant-1.4","messages":[{"role":"user","content":p}]}).encode(),
      headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"})
    try:
        with urllib.request.urlopen(req,timeout=600) as r:
            out=json.load(r); print(out["choices"][0]["message"]["content"])
            open("report.md","w").write(out["choices"][0]["message"]["content"])
    except urllib.error.HTTPError as e:
        print(f"HTTP {e.code}: {e.read().decode()[:500]}"); return 1
if __name__=="__main__": sys.exit(main())
