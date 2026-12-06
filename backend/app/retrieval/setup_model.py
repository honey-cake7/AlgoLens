"""The only application commands allowed to download an embedding model.

    python -m app.retrieval.setup_model --download          # base MiniLM from Hugging Face
    python -m app.retrieval.setup_model --download-trained  # fine-tuned model (decision 029)

Normal searches never download anything; they load these folders local-only.
"""

import argparse
import hashlib
import json
import shutil
import tempfile
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

from app.retrieval.config import DEFAULT_FINETUNED_DIR, DEFAULT_MODEL_DIR, FINETUNED_MODEL_ID, MODEL_ID, TRAINED_MODEL_RELEASE, get_retrieval_settings, use_local_files_only

MAX_ARCHIVE_BYTES = 512 * 1024 * 1024  # far above the ~90 MB model; refuses runaway downloads


class SetupError(Exception):
    """Readable setup failure; never includes raw library errors."""


def download_base():
    settings = get_retrieval_settings()
    # The base model always goes to its own folder, even when the app is
    # configured to use the fine-tuned model.
    model_dir = settings.model_dir if settings.model == MODEL_ID else DEFAULT_MODEL_DIR
    print("Downloading MiniLM weights (~90 MB) plus tokenizer/configuration. Plan several GB for optional dependencies and roughly 1–2 GB RAM for CPU use; actual use varies.")
    from huggingface_hub import HfApi, snapshot_download
    base_id = MODEL_ID
    revision = HfApi().model_info(base_id).sha
    snapshot_download(repo_id=base_id, revision=revision, local_dir=model_dir,
        allow_patterns=["config.json", "config_sentence_transformers.json", "sentence_bert_config.json", "modules.json", "model.safetensors", "tokenizer.json", "tokenizer_config.json", "special_tokens_map.json", "vocab.txt", "1_Pooling/config.json"])
    use_local_files_only()
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(str(model_dir), device="cpu", local_files_only=True, trust_remote_code=False)
    shape = model.encode_query(["Check local encoding"], show_progress_bar=False).shape
    marker = {"model": base_id, "revision": revision, "dimensions": int(shape[1])}
    (Path(model_dir) / "algolens_model.json").write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
    print(f"Verified local CPU encoding: {shape}; model revision {revision}. Normal searches now work offline.")


def safe_extract(archive: Path, destination: Path) -> None:
    """Extract a zip, refusing absolute paths, '..' parts and links."""
    with zipfile.ZipFile(archive) as bundle:
        for member in bundle.infolist():
            parts = PurePosixPath(member.filename.replace("\\", "/")).parts
            if member.filename.startswith(("/", "\\")) or ".." in parts or (parts and ":" in parts[0]):
                raise SetupError(f"Unsafe path in archive: {member.filename}")
            if (member.external_attr >> 16) & 0o170000 == 0o120000:
                raise SetupError(f"Links are not allowed in the archive: {member.filename}")
        bundle.extractall(destination)


def fetch(url: str, target: Path) -> None:
    if not url.startswith("https://"):
        raise SetupError("The release URL must use https")
    with urllib.request.urlopen(url, timeout=60) as response, target.open("wb") as handle:  # noqa: S310 (https enforced)
        copied = 0
        for block in iter(lambda: response.read(1 << 20), b""):
            copied += len(block)
            if copied > MAX_ARCHIVE_BYTES:
                raise SetupError("Download is larger than expected; stopped")
            handle.write(block)


def download_trained(release: dict = TRAINED_MODEL_RELEASE, destination: Path = DEFAULT_FINETUNED_DIR, verify_load: bool = True) -> dict:
    """Download the published fine-tuned model, check its sha256, then install it."""
    if not release.get("url") or not release.get("sha256"):
        raise SetupError("No trained model release is pinned yet (TRAINED_MODEL_RELEASE in app/retrieval/config.py)")
    with tempfile.TemporaryDirectory() as scratch:
        archive = Path(scratch) / "model.zip"
        fetch(release["url"], archive)
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        if digest != release["sha256"]:
            raise SetupError("sha256 mismatch: the downloaded file is not the pinned model; nothing was installed")
        unpacked = Path(scratch) / "model"
        safe_extract(archive, unpacked)
        marker = json.loads((unpacked / "algolens_model.json").read_text(encoding="utf-8"))
        if marker.get("model") != FINETUNED_MODEL_ID or not marker.get("revision"):
            raise SetupError("The archive does not contain the expected fine-tuned model marker")
        if verify_load:
            use_local_files_only()
            from sentence_transformers import SentenceTransformer
            SentenceTransformer(str(unpacked), device="cpu", local_files_only=True, trust_remote_code=False).encode_query(["Check local encoding"], show_progress_bar=False)
        shutil.rmtree(destination, ignore_errors=True)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(unpacked, destination)
    return marker


def main(argv=None):
    parser = argparse.ArgumentParser(description="Explicit one-time model setup (~90 MB weights; dependencies need additional disk/RAM).")
    parser.add_argument("--download", action="store_true", help="Explicitly authorize a Hugging Face download of the base MiniLM model")
    parser.add_argument("--download-trained", action="store_true", help="Explicitly download the pinned fine-tuned model release and check its sha256")
    args = parser.parse_args(argv)
    if not (args.download or args.download_trained):
        parser.error("Use --download or --download-trained to explicitly download a model; normal inference never downloads it")
    if args.download:
        download_base()
    if args.download_trained:
        try:
            marker = download_trained(TRAINED_MODEL_RELEASE)
        except SetupError as error:
            parser.exit(1, f"{error}\n")
        print(f"Installed fine-tuned model {marker['model']} (revision {marker['revision'][:12]}) in {DEFAULT_FINETUNED_DIR}.")
        print("Use it with EMBEDDING_MODEL=algolens/minilm-ft and RETRIEVAL_METHOD=semantic.")


if __name__ == "__main__":
    main()
