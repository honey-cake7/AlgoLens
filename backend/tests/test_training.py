"""Stage 7 training support (decision 029). Offline: no torch, no downloads, no network."""

import hashlib
import json
import zipfile

import numpy as np
import pytest

from app.retrieval import setup_model
from app.retrieval.catalog import CATALOG_PATH, load_catalog, retrieval_text
from app.retrieval.config import DEFAULT_FINETUNED_DIR, FINETUNED_MODEL_ID, RetrievalSettings, get_retrieval_settings
from app.retrieval.evaluate import EVALUATION_PATH, load_queries
from app.training import lock as lock_module
from app.training.devscore import score_encoder
from app.training.pairs import build_examples
from app.training.train_embedder import better, weights_revision, write_marker


@pytest.fixture(scope="module")
def records():
    return load_catalog()[0]


@pytest.fixture(scope="module")
def examples():
    return build_examples()


class HashEncoder:
    """Deterministic bag-of-words vectors; stands in for a sentence encoder."""

    def _vectors(self, sentences):
        rows = []
        for sentence in sentences:
            vector = np.zeros(64)
            for word in sentence.lower().split():
                vector[int(hashlib.md5(word.encode()).hexdigest(), 16) % 64] += 1
            rows.append(vector + 1e-3)
        return np.array(rows)

    def encode_document(self, sentences, **_):
        return self._vectors(sentences)

    def encode_query(self, sentences, **_):
        return self._vectors(sentences)


def test_shipped_test_split_matches_the_lock():
    assert lock_module.verify_lock()["test_query_count"] == 55


def test_lock_ignores_line_endings(tmp_path):
    crlf = tmp_path / "catalog.json"
    crlf.write_bytes(CATALOG_PATH.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
    assert lock_module.compute_lock(catalog_path=crlf) == lock_module.compute_lock()


def test_lock_detects_a_changed_test_label(tmp_path):
    data = json.loads(EVALUATION_PATH.read_text(encoding="utf-8"))
    target = next(item for item in data if item["split"] == "test" and item["relevant_ids"])
    target["relevant_ids"] = target["relevant_ids"][:-1] or ["ledger_ranges"]
    changed = tmp_path / "queries.json"
    changed.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(lock_module.TestSplitChanged):
        lock_module.verify_lock(queries_path=changed)
    with pytest.raises(lock_module.TestSplitChanged):
        lock_module.verify_lock(lock_path=tmp_path / "missing.json")


def test_lock_ignores_train_and_dev_edits(tmp_path):
    data = json.loads(EVALUATION_PATH.read_text(encoding="utf-8"))
    next(item for item in data if item["split"] == "train")["notes"] += " edited"
    path = tmp_path / "queries.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    assert lock_module.verify_lock(queries_path=path)


def test_examples_use_only_train_queries_and_catalog_text(examples, records):
    queries = load_queries()
    train_text = {text for q in queries if q.split == "train" for text in (q.query, q.normalized_query)}
    held_out = {text for q in queries if q.split != "train" for text in (q.query, q.normalized_query)}
    stories = {record.short_description for record in records}
    documents = {retrieval_text(record) for record in records}
    assert examples
    assert all(example.anchor in train_text | stories for example in examples)
    assert not any(example.anchor in held_out for example in examples)
    assert all(example.positive in documents and example.negative in documents for example in examples)
    assert {example.anchor for example in examples} & train_text  # train queries are actually used


def test_hard_negatives_use_a_different_technique(examples, records):
    technique = {retrieval_text(record): record.main_technique for record in records}
    queries = {q.query: q for q in load_queries() if q.split == "train"} | {q.normalized_query: q for q in load_queries() if q.split == "train"}
    by_id = {record.id: record for record in records}
    for example in examples:
        if example.anchor in queries:
            positives = {by_id[rid].main_technique for rid in queries[example.anchor].relevant_ids}
            assert technique[example.negative] not in positives
        else:
            assert technique[example.negative] != technique[example.positive]
        assert example.negative != example.positive


def test_build_examples_refuses_a_changed_test_split(monkeypatch):
    def refuse():
        raise lock_module.TestSplitChanged("changed")
    monkeypatch.setattr("app.training.pairs.verify_lock", refuse)
    with pytest.raises(lock_module.TestSplitChanged):
        build_examples()


def test_dev_scoring_refuses_the_test_split_and_reports_metrics(records):
    with pytest.raises(ValueError, match="held out"):
        score_encoder(HashEncoder(), "test")
    dev = score_encoder(HashEncoder(), "dev", records=records)
    assert dev["queries"] == 23 and 0 <= dev["recall_at_5"] <= 1 and 0 <= dev["mrr"] <= 1


def test_best_epoch_selection_prefers_recall_then_mrr():
    assert better({"recall_at_5": 0.5, "mrr": 0.1}, None)
    assert better({"recall_at_5": 0.5, "mrr": 0.2}, {"recall_at_5": 0.5, "mrr": 0.1})
    assert not better({"recall_at_5": 0.4, "mrr": 0.9}, {"recall_at_5": 0.5, "mrr": 0.1})


def test_marker_records_identity_data_and_dev_only_metrics(tmp_path):
    (tmp_path / "model.safetensors").write_bytes(b"weights")
    lock = lock_module.compute_lock()
    marker = write_marker(tmp_path, base_marker={"model": "sentence-transformers/all-MiniLM-L6-v2", "revision": "abc"}, lock=lock,
                          seed=42, epochs=4, best_epoch=2, batch_size=32, learning_rate=2e-5, example_count=10,
                          dev={"split": "dev", "recall_at_5": 0.5, "mrr": 0.6}, device="cpu")
    saved = json.loads((tmp_path / "algolens_model.json").read_text(encoding="utf-8"))
    assert saved == marker and marker["model"] == FINETUNED_MODEL_ID
    assert marker["revision"] == weights_revision(tmp_path) and marker["base_revision"] == "abc"
    assert marker["data"]["test_split_lock"] == lock and marker["dev_metrics"]["split"] == "dev"
    with pytest.raises(FileNotFoundError):
        weights_revision(tmp_path / "empty")


def test_finetuned_model_id_uses_its_own_folder(monkeypatch):
    assert RetrievalSettings(model=FINETUNED_MODEL_ID).model_dir == DEFAULT_FINETUNED_DIR
    monkeypatch.setenv("EMBEDDING_MODEL", FINETUNED_MODEL_ID)
    monkeypatch.delenv("EMBEDDING_CACHE_DIR")
    assert get_retrieval_settings().model_dir == DEFAULT_FINETUNED_DIR


def _model_zip(path, marker=None, extra=None):
    with zipfile.ZipFile(path, "w") as bundle:
        bundle.writestr("algolens_model.json", json.dumps(marker or {"model": FINETUNED_MODEL_ID, "revision": "r1"}))
        bundle.writestr("model.safetensors", b"weights")
        for name, data in (extra or {}).items():
            bundle.writestr(name, data)
    return path


def _fake_fetch(source):
    def fetch(_url, target):
        target.write_bytes(source.read_bytes())
    return fetch


def test_trained_download_refuses_without_a_pinned_release(tmp_path):
    with pytest.raises(setup_model.SetupError, match="pinned"):
        setup_model.download_trained({"url": None, "sha256": None}, tmp_path / "model", verify_load=False)


def test_trained_download_rejects_sha_mismatch_and_installs_nothing(tmp_path, monkeypatch):
    archive = _model_zip(tmp_path / "model.zip")
    monkeypatch.setattr(setup_model, "fetch", _fake_fetch(archive))
    with pytest.raises(setup_model.SetupError, match="sha256"):
        setup_model.download_trained({"url": "https://example.invalid/m.zip", "sha256": "0" * 64}, tmp_path / "model", verify_load=False)
    assert not (tmp_path / "model").exists()


def test_trained_download_installs_a_verified_archive(tmp_path, monkeypatch):
    archive = _model_zip(tmp_path / "model.zip")
    monkeypatch.setattr(setup_model, "fetch", _fake_fetch(archive))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    marker = setup_model.download_trained({"url": "https://example.invalid/m.zip", "sha256": digest}, tmp_path / "model", verify_load=False)
    assert marker["model"] == FINETUNED_MODEL_ID and (tmp_path / "model" / "model.safetensors").read_bytes() == b"weights"


def test_trained_download_rejects_a_wrong_marker(tmp_path, monkeypatch):
    archive = _model_zip(tmp_path / "model.zip", marker={"model": "someone/else", "revision": "r"})
    monkeypatch.setattr(setup_model, "fetch", _fake_fetch(archive))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    with pytest.raises(setup_model.SetupError, match="marker"):
        setup_model.download_trained({"url": "https://example.invalid/m.zip", "sha256": digest}, tmp_path / "model", verify_load=False)


@pytest.mark.parametrize("name", ["../escape.txt", "/absolute.txt", "nested/../../escape.txt", "C:/drive.txt"])
def test_safe_extract_rejects_path_traversal(tmp_path, name):
    archive = _model_zip(tmp_path / "evil.zip", extra={name: b"x"})
    with pytest.raises(setup_model.SetupError, match="Unsafe"):
        setup_model.safe_extract(archive, tmp_path / "out")
    assert not (tmp_path / "escape.txt").exists()


def test_fetch_requires_https(tmp_path):
    with pytest.raises(setup_model.SetupError, match="https"):
        setup_model.fetch("http://example.invalid/m.zip", tmp_path / "m.zip")


def test_setup_cli_refuses_trained_download_until_pinned(capsys, monkeypatch):
    monkeypatch.setattr(setup_model, "TRAINED_MODEL_RELEASE", {"url": None, "sha256": None})
    with pytest.raises(SystemExit) as exit_info:
        setup_model.main(["--download-trained"])
    assert exit_info.value.code == 1 and "pinned" in capsys.readouterr().err


def test_pinned_release_is_an_https_github_asset_with_a_sha256():
    from app.retrieval.config import TRAINED_MODEL_RELEASE
    assert TRAINED_MODEL_RELEASE["url"].startswith("https://github.com/honey-cake7/AlgoLens/releases/download/")
    assert TRAINED_MODEL_RELEASE["url"].endswith(".zip")
    assert len(TRAINED_MODEL_RELEASE["sha256"]) == 64 and int(TRAINED_MODEL_RELEASE["sha256"], 16) >= 0


def test_model_loading_disables_hub_downloads_and_kernels(tmp_path, monkeypatch):
    # Hub kernels fetch code from the Hub on GPUs; they broke offline training (decision 029).
    from app.retrieval import cache
    from app.retrieval.config import RetrievalUnavailable
    for name in ("HF_HUB_OFFLINE", "TRANSFORMERS_OFFLINE", "USE_HUB_KERNELS"):
        monkeypatch.delenv(name, raising=False)
    (tmp_path / "algolens_model.json").write_text(json.dumps({"model": FINETUNED_MODEL_ID, "revision": "r"}), encoding="utf-8")
    with pytest.raises(RetrievalUnavailable):
        cache.load_local_encoder(tmp_path, FINETUNED_MODEL_ID)  # no weights here, so loading fails
    import os
    assert os.environ["USE_HUB_KERNELS"] == "0" and os.environ["HF_HUB_OFFLINE"] == "1"
