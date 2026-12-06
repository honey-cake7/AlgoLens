from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    service: Literal["algolens-api"] = "algolens-api"
    # Whether the "Fine-tuned model" matching choice can work on this server.
    # The free hosted API has no PyTorch, so it reports False there.
    finetuned_available: bool = False
