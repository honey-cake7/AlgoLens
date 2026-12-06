from fastapi import APIRouter

from app.schemas.health import HealthResponse
from app.services.similar_problem_service import finetuned_available

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["health"])
def health() -> HealthResponse:
    """Report process health without contacting an LLM provider."""
    return HealthResponse(finetuned_available=finetuned_available())
