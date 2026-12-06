"""Fine-tune the local MiniLM retriever (decision 029). Run explicitly only.

    python -m app.training.train_embedder --base .cache/models/all-MiniLM-L6-v2 \
        --out .cache/models/algolens-minilm-ft --epochs 4 --seed 42

What it does:
1. Checks the frozen test-split lock, then builds (anchor, positive, hard
   negative) triples from the train split and catalog (app/training/pairs.py).
2. Trains with MultipleNegativesRankingLoss: each anchor should be closer to
   its positive than to its hard negative and to every other positive in the
   batch. Uses the GPU when CUDA is available, otherwise the CPU (slower).
3. After every epoch, scores the dev split with the app's ranking (semantic +
   task cues) and keeps the epoch with the best dev recall@5, then MRR.
   The test split is never scored here.
4. Writes the best model with an `algolens_model.json` marker, zips it, and
   prints the zip's sha256 plus a suggested GitHub Release command. It never
   publishes anything itself.

The base model is loaded from a local folder only (download it first with
`python -m app.retrieval.setup_model --download`).
"""

import argparse
import datetime as dt
import hashlib
import json
import shutil
import sys
from pathlib import Path

from app.core.config import REPOSITORY_ROOT
from app.retrieval.config import FINETUNED_MODEL_ID, MODEL_ID, use_local_files_only
from app.retrieval.evaluate import EVALUATION_PATH
from app.training.devscore import score_encoder
from app.training.lock import verify_lock
from app.training.pairs import build_examples


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def weights_revision(model_dir: Path) -> str:
    """Content hash of the saved weights, used as the model revision."""
    weights = sorted(model_dir.rglob("*.safetensors"))
    if not weights:
        raise FileNotFoundError("No safetensors weights were saved")
    digest = hashlib.sha256()
    for path in weights:
        digest.update(path.relative_to(model_dir).as_posix().encode())
        digest.update(sha256_file(path).encode())
    return digest.hexdigest()


def better(candidate: dict, best: dict | None) -> bool:
    if best is None:
        return True
    return (candidate["recall_at_5"], candidate["mrr"]) > (best["recall_at_5"], best["mrr"])


def write_marker(model_dir: Path, *, base_marker: dict, lock: dict, seed: int, epochs: int, best_epoch: int,
                 batch_size: int, learning_rate: float, example_count: int, dev: dict, device: str) -> dict:
    marker = {
        "model": FINETUNED_MODEL_ID,
        "revision": weights_revision(model_dir),
        "base_model": base_marker.get("model", MODEL_ID),
        "base_revision": base_marker.get("revision"),
        "training": {"date": dt.date.today().isoformat(), "seed": seed, "epochs": epochs, "best_epoch": best_epoch,
                     "batch_size": batch_size, "learning_rate": learning_rate, "examples": example_count,
                     "loss": "MultipleNegativesRankingLoss with TF-IDF hard negatives", "device": device},
        "data": {"queries_sha256": sha256_file(EVALUATION_PATH), "test_split_lock": lock},
        "dev_metrics": dev,
        "note": "Selected on the dev split only. Test-split scores are produced after training by app.retrieval.evaluate.",
    }
    (model_dir / "algolens_model.json").write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
    return marker


def package(model_dir: Path, release_dir: Path, marker: dict) -> tuple[Path, str]:
    release_dir.mkdir(parents=True, exist_ok=True)
    stem = release_dir / f"algolens-minilm-ft-{dt.date.today():%Y%m%d}"
    archive = Path(shutil.make_archive(str(stem), "zip", root_dir=model_dir))
    digest = sha256_file(archive)
    Path(f"{archive}.sha256").write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    dev = marker["dev_metrics"]
    notes = release_dir / "release-notes.md"
    notes.write_text(
        f"Fine-tuned retrieval model for AlgoLens (base {marker['base_model']}, revision {marker['base_revision']}).\n\n"
        f"- sha256: `{digest}`\n- best epoch: {marker['training']['best_epoch']} of {marker['training']['epochs']}\n"
        f"- dev split (raw + cues): recall@5 {dev['recall_at_5']:.3f}, MRR {dev['mrr']:.3f}\n\n"
        "Selected on dev only. The held-out test split has not been scored with this model.\n", encoding="utf-8")
    return archive, digest


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Fine-tune the local MiniLM retriever on the train split (explicit use only).")
    parser.add_argument("--base", type=Path, default=REPOSITORY_ROOT / ".cache" / "models" / "all-MiniLM-L6-v2")
    parser.add_argument("--out", type=Path, default=REPOSITORY_ROOT / ".cache" / "models" / "algolens-minilm-ft")
    parser.add_argument("--release-dir", type=Path, default=REPOSITORY_ROOT / ".cache" / "release")
    parser.add_argument("--epochs", type=int, default=4)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--learning-rate", type=float, default=2e-5)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)

    lock = verify_lock()
    base_marker_path = args.base / "algolens_model.json"
    if not base_marker_path.is_file():
        parser.error(f"Base model not found at {args.base}; run: python -m app.retrieval.setup_model --download")
    base_marker = json.loads(base_marker_path.read_text(encoding="utf-8"))

    use_local_files_only()  # also disables hub kernels, which broke GPU training offline
    import torch
    from datasets import Dataset
    from sentence_transformers import SentenceTransformer, SentenceTransformerTrainer, SentenceTransformerTrainingArguments
    try:  # newer sentence-transformers 5.x layout
        from sentence_transformers.sentence_transformer.losses import MultipleNegativesRankingLoss
        from sentence_transformers.sentence_transformer.training_args import BatchSamplers
    except ImportError:  # earlier 5.x releases
        from sentence_transformers.losses import MultipleNegativesRankingLoss
        from sentence_transformers.training_args import BatchSamplers
    import transformers
    from transformers import TrainerCallback, set_seed

    set_seed(args.seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cpu":
        print("WARNING: CUDA is not available; training on the CPU (slower, same result format).")
    else:
        print(f"Training on GPU: {torch.cuda.get_device_name(0)}")

    examples = build_examples(check_lock=False)  # lock already verified above
    print(f"Training examples: {len(examples)} (train split + catalog story pairs)")
    dataset = Dataset.from_dict({"anchor": [e.anchor for e in examples], "positive": [e.positive for e in examples],
                                 "negative": [e.negative for e in examples]})
    model = SentenceTransformer(str(args.base), device=device, local_files_only=True, trust_remote_code=False)

    work = args.out.parent / (args.out.name + "-work")
    best_dir = args.out.parent / (args.out.name + "-best")
    for folder in (work, best_dir):
        shutil.rmtree(folder, ignore_errors=True)
    state = {"best": None, "best_epoch": 0, "history": []}

    def evaluate_and_keep(epoch: int):
        model.eval()
        dev = score_encoder(model, "dev")
        state["history"].append({"epoch": epoch, **dev})
        print(f"epoch {epoch}: dev recall@5 {dev['recall_at_5']:.3f}, MRR {dev['mrr']:.3f}")
        if better(dev, state["best"]):
            state["best"], state["best_epoch"] = dev, epoch
            shutil.rmtree(best_dir, ignore_errors=True)
            model.save(str(best_dir))

    class DevSelection(TrainerCallback):
        def on_epoch_end(self, _args, train_state, control, **_kwargs):
            evaluate_and_keep(round(train_state.epoch))
            model.train()
            return control

    evaluate_and_keep(0)  # the untouched base model is a candidate too
    # Transformers v5 takes the warmup fraction as a float warmup_steps; v4 uses warmup_ratio.
    warmup = {"warmup_steps": 0.1} if int(transformers.__version__.split(".")[0]) >= 5 else {"warmup_ratio": 0.1}
    training_args = SentenceTransformerTrainingArguments(
        output_dir=str(work), num_train_epochs=args.epochs, per_device_train_batch_size=args.batch_size,
        learning_rate=args.learning_rate, **warmup, seed=args.seed, batch_sampler=BatchSamplers.NO_DUPLICATES,
        save_strategy="no", eval_strategy="no", logging_steps=10, report_to=[], fp16=device == "cuda", use_cpu=device == "cpu")
    trainer = SentenceTransformerTrainer(model=model, args=training_args, train_dataset=dataset,
                                         loss=MultipleNegativesRankingLoss(model), callbacks=[DevSelection()])
    trainer.train()

    shutil.rmtree(args.out, ignore_errors=True)
    shutil.move(str(best_dir), str(args.out))
    shutil.rmtree(work, ignore_errors=True)
    (args.out / "training_history.json").write_text(json.dumps(state["history"], indent=2) + "\n", encoding="utf-8")
    marker = write_marker(args.out, base_marker=base_marker, lock=lock, seed=args.seed, epochs=args.epochs,
                          best_epoch=state["best_epoch"], batch_size=args.batch_size, learning_rate=args.learning_rate,
                          example_count=len(examples), dev=state["best"], device=device)
    archive, digest = package(args.out, args.release_dir, marker)
    print(f"\nBest epoch: {state['best_epoch']} (0 = base model unchanged)")
    print(f"Model folder: {args.out}")
    print(f"Release zip:  {archive}")
    print(f"sha256:       {digest}")
    print("\nTo publish (you run this; nothing is uploaded automatically):")
    print(f'  gh release create model-v1 "{archive}" --title "Fine-tuned retrieval model v1" --notes-file "{args.release_dir / "release-notes.md"}"')
    return 0


if __name__ == "__main__":
    sys.exit(main())
