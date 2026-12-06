"""Score an in-memory encoder on the dev split, the way the app ranks.

Used during training to pick the best epoch. It deliberately refuses the test
split: held-out scores are computed once, after training, with
`python -m app.retrieval.evaluate` on the downloaded model (decision 029).
"""

from app.retrieval.catalog import load_catalog
from app.retrieval.config import CUE_WEIGHT
from app.retrieval.evaluate import load_queries, metrics
from app.retrieval.retrievers import CueReranker, SemanticRetriever


def score_encoder(encoder, split: str = "dev", records=None, queries=None) -> dict:
    if split == "test":
        raise ValueError("The test split is held out; score it only after training with app.retrieval.evaluate")
    records = records if records is not None else load_catalog()[0]
    queries = [query for query in (queries if queries is not None else load_queries()) if query.split == split and query.relevant_ids]
    index = CueReranker(SemanticRetriever(records, encoder), CUE_WEIGHT)
    rows = []
    for query in queries:
        ranked = [match.problem.id for match in index.search(query.query, len(records))]
        rows.append(metrics(ranked, set(query.relevant_ids)))
    mean = lambda key: sum(row[key] for row in rows) / len(rows) if rows else 0.0
    return {"split": split, "representation": "raw", "cue_weight": CUE_WEIGHT, "queries": len(rows),
            "recall_at_5": mean("recall_at_5"), "mrr": mean("reciprocal_rank")}
