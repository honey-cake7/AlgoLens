"""Provider-independent retrieval, with explicit and honestly labeled fallback."""

from importlib.util import find_spec
from pathlib import Path

from app.retrieval.cache import get_index, search_index
from app.retrieval.catalog import CATALOG_PATH, load_catalog
from app.retrieval.config import CUE_WEIGHT, DEFAULT_FINETUNED_DIR, FINETUNED_MODEL_ID, RetrievalSettings, RetrievalUnavailable, get_retrieval_settings
from app.retrieval.retrievers import CueReranker
from app.schemas.retrieval import SimilarMatch, SimilarResponse

LIMITATION = "Ranking scores are cosine similarities, not confidence probabilities or proof of the same algorithm. This small original catalog may have no strong match."
UNCOVERED_NOTE = "Your statement mentions {topics}, which no problem in this practice catalog covers. The results below are probably a different kind of task."
CUE_NOTE = "Scores blend text similarity with deterministic task cues (such as fixed data versus updates, or contiguous versus gaps allowed). Cues are keyword rules, not algorithm identification."


class SimilarProblemService:
    def __init__(self, settings: RetrievalSettings | None = None, catalog_path: Path = CATALOG_PATH):
        self.settings = settings
        self.catalog_path = catalog_path

    def search(self, statement: str, k: int | None = None, query_source="raw_statement", method: str | None = None) -> SimilarResponse:
        settings = self._choose(self.settings or get_retrieval_settings(), method)
        k = settings.top_k if k is None else k
        if isinstance(k, bool) or not isinstance(k, int) or not 1 <= k <= 20:
            raise ValueError("K must be between 1 and 20")
        records, revision = load_catalog(self.catalog_path)
        method, warnings = settings.method, [LIMITATION]
        reranking = "task_cues" if settings.rerank == "cues" else "none"
        if reranking == "task_cues":
            warnings.append(CUE_NOTE)
        if query_source == "ai_simplification":
            warnings.append("Search reused an existing AI simplification with no reported uncertainties. Its semantic fidelity is not independently verified; compare with a raw-statement search.")
        query = statement.strip()
        if not query or not records:
            warnings.append("The query or practice catalog is empty; no matches are available.")
            return SimilarResponse(query=query, query_source=query_source, requested_method=method, retrieval_method=method, catalog_revision=revision, reranking=reranking, warnings=warnings)
        finetuned = settings.model == FINETUNED_MODEL_ID
        if method == "semantic":
            warnings.append("The fine-tuned MiniLM model can truncate long statements at its 256 word-piece limit." if finetuned else
                            "MiniLM is a general-purpose encoder; long statements can be truncated at its 256 word-piece limit.")
            try:
                index = self._index(method, records, revision, settings)
                ranked = search_index(index, query, k)
            except Exception:
                method = "tfidf"
                warnings.append("The fine-tuned model is not installed locally. Using TF-IDF instead; install the optional semantic dependencies and run `python -m app.retrieval.setup_model --download-trained`. No model was downloaded." if finetuned else
                                "Semantic retrieval is unavailable locally. Using TF-IDF instead; install optional dependencies and run the explicit model setup command. No model was downloaded.")
                index = self._index(method, records, revision, settings)
                ranked = search_index(index, query, k)
        else:
            index = self._index(method, records, revision, settings)
            ranked = search_index(index, query, k)
        # Topic coverage, not a score cutoff: on the dev queries no score
        # threshold separated real matches from out-of-catalog topics.
        uncovered = list(index.uncovered(query)) if isinstance(index, CueReranker) else []
        if uncovered:
            warnings.append(UNCOVERED_NOTE.format(topics=", ".join(uncovered)))
        matches = []
        for item in ranked:
            problem = item.problem
            reason = (("Shared TF-IDF terms: " + ", ".join(item.signals) + ".") if item.signals else "No shared TF-IDF terms.") if method == "tfidf" else "Ranked by cosine similarity between locally encoded task descriptions. No algorithm equivalence was verified."
            if reranking == "task_cues":
                reason += (" Shared task cues: " + ", ".join(item.cues) + ".") if item.cues else " No shared task cues."
            matches.append(SimilarMatch(problem_id=problem.id, title=problem.title, short_description=problem.short_description,
                difficulty=problem.difficulty, technique_tags=[problem.main_technique, *problem.secondary_tags],
                similarity_score=item.score, retrieval_method=method, explanation=reason,
                source_type=problem.source_type, source_url=problem.source_url, source_name=problem.source_name,
                attribution=problem.attribution, license_url=problem.license_url))
        if not matches:
            warnings.append("No positive-similarity candidates were found; try a concise description of the task and its conditions.")
        return SimilarResponse(query=query, query_source=query_source, requested_method=settings.method, retrieval_method=method, catalog_revision=revision, reranking=reranking, embedding_model=settings.model if method == "semantic" else None, uncovered_topics=uncovered, matches=matches, warnings=warnings)

    @staticmethod
    def _choose(settings: RetrievalSettings, method: str | None) -> RetrievalSettings:
        """Apply a per-search choice; None keeps the configured settings."""
        if method is None:
            return settings
        if method == "tfidf":
            return settings.model_copy(update={"method": "tfidf"})
        if method == "finetuned":
            # A configured fine-tuned folder is kept; otherwise use its default folder.
            folder = settings.model_dir if settings.model == FINETUNED_MODEL_ID else DEFAULT_FINETUNED_DIR
            return settings.model_copy(update={"method": "semantic", "model": FINETUNED_MODEL_ID, "model_dir": folder})
        raise ValueError("Unknown retrieval method")

    @staticmethod
    def _index(method, records, revision, settings):
        index = get_index(method, records, revision, settings)
        # Cue vectors are cheap regex features over a small catalog, so the
        # wrapper is rebuilt per search instead of adding another cache.
        return CueReranker(index, CUE_WEIGHT) if settings.rerank == "cues" else index


def finetuned_available() -> bool:
    """Cheap check for the health endpoint: model files present and the
    optional library installed. Loads nothing and never imports PyTorch."""
    try:
        folder = SimilarProblemService._choose(get_retrieval_settings(), "finetuned").model_dir
    except RetrievalUnavailable:
        return False
    return (folder / "algolens_model.json").is_file() and find_spec("sentence_transformers") is not None


def get_similar_service() -> SimilarProblemService:
    return SimilarProblemService()
