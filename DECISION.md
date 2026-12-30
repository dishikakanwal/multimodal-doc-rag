# Go / no-go rules (written 30 Dec 2026, before any results)
Decision date: 2 Jan 2027

GO if all are true:
- ViDoRe V3 public sets download and load (start with HR)
- My BM25 NDCG@10 on HR is within 2 points of the paper's number
- One full set can be embedded by a visual retriever within free GPU time

NO-GO fallback: RAG evaluation and reliability harness

## Target (added 30 Dec, before any run)
BM25S on HR, English queries only (paper Table 9), NDCG@10 = 49.6. GO if mine is 47.6 to 51.6.
