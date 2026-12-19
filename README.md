# One-Shot Newsroom Auditor

Entire CanusaNews archive (720 articles) audited in ONE @subquadratic Savant request (subq-savant-1.4, 4M context). No RAG, no chunking, no retrieval top-k.

## Why long context is required
Duplicate clusters, contradictions, entity timelines, and orphan stories across a whole archive cannot be found by retrieval: you must see everything at the same time. A short-context model with top-k retrieval only ever sees fragments.

## What it does
`auditor.py` pulls the public CanusaNews sitemap, builds one prompt containing the full archive, and sends it as a single Savant chat-completions request. The model returns:
1. Duplicate / near-duplicate clusters
2. Likely factual contradictions to verify
3. Entity timelines across articles
4. Orphan stories never followed up

## Representative run
- Corpus: 720 articles from canusanews.com
- Result: 14 duplicate groups identified across the archive in one pass

## Run
```bash
SUBQ_API_KEY=your_key python3 auditor.py
```
Writes `report.md`. Stdlib only, no dependencies. No secrets in this repo; the key is read from the environment.

#BuiltWithSavant #contest
