"""Independent local retrieval settings; invalid LLM settings do not affect search."""

import os
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError, model_validator

from app.core.config import REPOSITORY_ROOT, _environment

MODEL_ID = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_MODEL_DIR = REPOSITORY_ROOT / ".cache" / "models" / "all-MiniLM-L6-v2"
# Stage 7 (decision 029): MiniLM fine-tuned on the train split, used only when
# EMBEDDING_MODEL selects it. TF-IDF stays the default retrieval method.
FINETUNED_MODEL_ID = "algolens/minilm-ft"
DEFAULT_FINETUNED_DIR = REPOSITORY_ROOT / ".cache" / "models" / "algolens-minilm-ft"
# Pinned after the model is published as a GitHub Release asset. The explicit
# `setup_model --download-trained` command refuses to run while these are None
# and rejects any download whose sha256 differs.
TRAINED_MODEL_RELEASE: dict = {
    "url": "https://github.com/honey-cake7/AlgoLens/releases/download/model-v1/algolens-minilm-ft-20261206.zip",
    "sha256": "9d6662ef03c9d444d0393eed6440dd2f32748393b6d7f27953ff4d15f29b88da",
}
# Task-cue blend weight, selected on the dev split only (docs/RETRIEVAL.md).
CUE_WEIGHT = 0.2


def use_local_files_only() -> None:
    """Keep model loading on this machine.

    HF_HUB_OFFLINE stops Hugging Face downloads. USE_HUB_KERNELS=0 stops
    transformers from swapping layers for "hub kernels", which it does by
    default when the optional `kernels` package is installed and which fetch
    code from the Hub (on a GPU this failed even in offline mode).
    """
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["USE_HUB_KERNELS"] = "0"


class RetrievalUnavailable(Exception):
    """Internal failure. API exposes fixed messages, never raw library errors."""


class RetrievalSettings(BaseModel):
    model_config = ConfigDict(frozen=True, hide_input_in_errors=True)
    method: Literal["tfidf", "semantic"] = "tfidf"
    top_k: int = Field(default=5, ge=1, le=20)
    model: Literal["sentence-transformers/all-MiniLM-L6-v2", "algolens/minilm-ft"] = MODEL_ID
    model_dir: Path = DEFAULT_MODEL_DIR
    # "cues" blends deterministic task-cue similarity into the base ranking;
    # "none" reproduces the Stage 4 text-only ranking exactly.
    rerank: Literal["cues", "none"] = "cues"

    @model_validator(mode="before")
    @classmethod
    def finetuned_default_dir(cls, values):
        # The fine-tuned model lives in its own folder unless a folder is given.
        if isinstance(values, dict) and values.get("model") == FINETUNED_MODEL_ID and "model_dir" not in values:
            values = {**values, "model_dir": DEFAULT_FINETUNED_DIR}
        return values


def get_retrieval_settings() -> RetrievalSettings:
    env = _environment()
    names = {"method": "RETRIEVAL_METHOD", "top_k": "RETRIEVAL_TOP_K", "model": "EMBEDDING_MODEL", "model_dir": "EMBEDDING_CACHE_DIR", "rerank": "RETRIEVAL_RERANK"}
    try:
        settings = RetrievalSettings(**{key: env[name] for key, name in names.items() if name in env})
        if not settings.model_dir.is_absolute():
            settings = settings.model_copy(update={"model_dir": REPOSITORY_ROOT / settings.model_dir})
        return settings
    except ValidationError:
        raise RetrievalUnavailable("Invalid local retrieval configuration") from None
