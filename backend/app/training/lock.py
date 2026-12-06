"""Freeze the held-out test split before any training (decision 029).

The lock stores a hash of the test-split queries and of the catalog content.
Training code refuses to run if either changed, so a model can never be
selected or retrained after its test data moved. Changing the test split or
catalog later is allowed only as a recorded lock change, and results from
before and after must be reported separately.

    python -m app.training.lock --write   # once, before the first training run
    python -m app.training.lock           # check
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path

from app.retrieval.catalog import CATALOG_PATH, load_catalog
from app.retrieval.evaluate import EVALUATION_PATH, load_queries

LOCK_PATH = Path(__file__).resolve().parents[1] / "data" / "test_split.lock.json"


class TestSplitChanged(Exception):
    """The test split or catalog no longer matches the frozen lock."""


def _catalog_sha256(catalog_path: Path) -> str:
    # Line endings are normalized because Git may check files out with CRLF on
    # Windows; the content, not the checkout setting, must decide a match.
    load_catalog(catalog_path)  # validates the catalog
    return hashlib.sha256(catalog_path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def compute_lock(queries_path: Path = EVALUATION_PATH, catalog_path: Path = CATALOG_PATH) -> dict:
    test = sorted((q.model_dump() for q in load_queries(queries_path) if q.split == "test"), key=lambda q: q["id"])
    canonical = json.dumps(test, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return {"test_queries_sha256": hashlib.sha256(canonical).hexdigest(), "catalog_sha256": _catalog_sha256(catalog_path),
            "test_query_count": len(test)}


def verify_lock(lock_path: Path = LOCK_PATH, queries_path: Path = EVALUATION_PATH, catalog_path: Path = CATALOG_PATH) -> dict:
    if not lock_path.is_file():
        raise TestSplitChanged("No test-split lock found; write it before training")
    expected = json.loads(lock_path.read_text(encoding="utf-8"))
    actual = compute_lock(queries_path, catalog_path)
    if {key: expected.get(key) for key in actual} != actual:
        raise TestSplitChanged("The test split or catalog changed after the lock was written")
    return actual


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write or check the frozen test-split lock.")
    parser.add_argument("--write", action="store_true", help="write the lock (only before the first training run)")
    args = parser.parse_args(argv)
    if args.write:
        LOCK_PATH.write_text(json.dumps(compute_lock(), indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {LOCK_PATH.name}")
        return 0
    try:
        print(json.dumps(verify_lock()))
        return 0
    except TestSplitChanged as error:
        print(f"LOCK MISMATCH: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
