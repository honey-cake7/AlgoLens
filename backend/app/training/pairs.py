"""Training examples for the fine-tuned retriever (decision 029).

Only `train` queries are used. Dev and test queries never become training
text. Each example is an (anchor, positive, negative) triple:

- anchor: a train query (raw and normalized forms) or a record's story text;
- positive: the retrieval text of a relevant record (the same text the app
  indexes, which excludes technique labels);
- negative: a "hard negative", the record TF-IDF ranks highest for the anchor
  whose main technique differs from every positive. These are the near misses
  the baseline confuses, which is what fine-tuning should learn to separate.

Technique labels are used only to choose negatives, never as model input.
"""

from dataclasses import dataclass

from app.retrieval.catalog import load_catalog, retrieval_text
from app.retrieval.evaluate import load_queries
from app.retrieval.retrievers import TFIDFRetriever
from app.training.lock import verify_lock


@dataclass(frozen=True)
class Example:
    anchor: str
    positive: str
    negative: str


def _hard_negative(index: TFIDFRetriever, anchor: str, exclude_ids: set[str], exclude_techniques: set[str]) -> str | None:
    scores = index.scores(anchor)
    if scores is None:
        return None
    for position in scores.argsort()[::-1]:
        record = index.records[int(position)]
        if record.id not in exclude_ids and record.main_technique not in exclude_techniques:
            return retrieval_text(record)
    return None


def build_examples(check_lock: bool = True, queries=None, records=None) -> list[Example]:
    """Build training triples from the train split and the catalog.

    The test-split lock is checked first, so training data can never be built
    after the held-out queries or catalog changed.
    """
    if check_lock:
        verify_lock()
    records = records if records is not None else load_catalog()[0]
    queries = queries if queries is not None else load_queries()
    by_id = {record.id: record for record in records}
    index = TFIDFRetriever(records)
    examples: list[Example] = []
    for query in queries:
        if query.split != "train" or not query.relevant_ids:
            continue
        positives = [by_id[rid] for rid in query.relevant_ids]
        techniques = {record.main_technique for record in positives}
        for anchor in dict.fromkeys((query.query, query.normalized_query)):
            negative = _hard_negative(index, anchor, set(query.relevant_ids), techniques)
            if negative is None:
                continue
            examples.extend(Example(anchor, retrieval_text(record), negative) for record in positives)
    # Story -> task pairs teach the model that a narrative and its formal task
    # describe the same problem. They use catalog text only, no query labels.
    for record in records:
        negative = _hard_negative(index, record.short_description, {record.id}, {record.main_technique})
        if negative is not None:
            examples.append(Example(record.short_description, retrieval_text(record), negative))
    return examples
