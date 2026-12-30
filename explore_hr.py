from collections import Counter
from datasets import load_dataset

NAME = "vidore/vidore_v3_hr"

# 1. Load the three parts. First run downloads ~450 MB.
corpus  = load_dataset(NAME, "corpus",  split="test")
queries = load_dataset(NAME, "queries", split="test")
qrels   = load_dataset(NAME, "qrels",   split="test")

# 2. Size and columns of each part
for name, ds in [("corpus", corpus), ("queries", queries), ("qrels", qrels)]:
    print(f"\n{name}: {ds.num_rows} rows")
    print(ds.column_names)

# 3. Queries per language
print("\nQueries per language:", Counter(queries["language"]))

# 4. Relevance labels (0, 1, 2) and content types of relevant pages
print("Relevance scores:", Counter(qrels["score"]))
print("Content types:", Counter(t for row in qrels["content_type"] for t in row))

# 5. One page: image vs extracted text
page = corpus[10]          # change this number to look at other pages
print(f"\nPage {page['corpus_id']}, doc {page['doc_id']}, page {page['page_number_in_doc']}")
print(page["markdown"][:1500])
page["image"].show()       # opens the page image