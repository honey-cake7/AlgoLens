# Stage 4: local similar-problem retrieval

Stage 4 adds information retrieval over original practice examples. It retrieves existing catalog records; it does not generate solutions, call Groq for search, fetch contest statements, or certify algorithmic equivalence. Both retrievers are CPU-compatible, and TF-IDF remains the default. The optional MiniLM model was explicitly downloaded and verified in this workspace; normal runtime only loads local files.

## Data, provenance, and representation

`backend/app/data/practice_problems.json` contains 36 concise, original practice tasks spanning 17 main techniques. Each has a unique ID, title, narrative description, normalized task description, main/secondary technique tags, difficulty, nullable constraints summary, `source_type=original_practice`, and null external URL. They are not copies of named contest tasks and have no invented contest identifiers or links. Pydantic validates required nonblank fields, normalized tags, difficulty, and provenance. The catalog loader rejects duplicate IDs. Current original-only records reject all external URLs; adding real hosted sources later requires a separate verified-source contract, not just filling in a URL.

The searchable corpus representation is `Task: {normalized_description}`. It includes the input structure, objective, permitted operations, and important conditions where relevant, but no solution. Titles, technique labels, IDs, difficulty, and relevance labels do not enter either retriever's vector representation. For example, `capacity_manifest` describes ordered positive weights, at most D contiguous groups, and minimizing capacity; its `binary_search_answer` metadata remains outside retrieval text.

Stage 6 now supports `external_curated` records with verified https source URL, source name, license note, and review date. Under decision 026, the assistant may inspect sources and applicable usage terms without per-record human approval. `license_note` records assistant review, evidence URLs, applicable terms, and attribution requirements; `verified_on` records the actual inspection date. Records with unresolved provenance or usage terms stay outside the catalog. Stage 6 imported 14 Kattis records (see "Stage 6: verified external records" below); each also carries a display `attribution` and the `license_url` linked from the source page.

`backend/app/data/retrieval_queries.json` is a separate 14-query evaluation set. It includes three story-variation pairs, vocabulary/algorithm mismatches, related extensions, multiple relevant records, a broad six-relevant-record practice request, and an unsupported geometry task. Each record includes raw and normalized queries, relevant IDs, a rationale, category, optional pair identifier, and label status.

The user explicitly chose to keep labels **provisional for later review**. They are author-curated judgments, not independently human-reviewed ground truth. Some broader matches are subjective: envelope nesting is treated as related to increasing subsequences; prerequisite layering is treated as related to valid prerequisite ordering. Do not present these provisional metrics as a validated ML benchmark. Before changing labels, read the notes, check each candidate's conditions and objective, record a review status, and regenerate the report. Do not tune labels merely to improve a score.

## Retrieval implementations

`TFIDFRetriever` fits scikit-learn's TfidfVectorizer once per cached catalog representation, using English stop words, unigrams/bigrams, and sublinear term frequency. At query time it transforms with the fitted vocabulary and computes cosine similarity against the document matrix. It does not fit a vectorizer per search. Shared nonzero feature names provide observable lexical explanations.

`SemanticRetriever` receives a locally loaded SentenceTransformer. It uses `encode_document()` for the corpus and `encode_query()` for queries when available, with a compatible `encode()` fallback. The configured model is `sentence-transformers/all-MiniLM-L6-v2`, an English general-purpose encoder producing 384-dimensional vectors. It is not a competitive-programming algorithm classifier. Its default context is 256 word pieces, so long raw statements can lose important later conditions. No chunking/reranking is claimed in this stage.

Both implementations use the same catalog text and cosine ranking. Only positive-score candidates are returned; this is a mathematical positivity filter, **not** a calibrated relevance threshold. Ties break by ascending problem ID; K above corpus size returns fewer records. A TF-IDF query outside the vocabulary returns no matches. Semantic search can return positive yet irrelevant matches for unrelated text. The UI and API explicitly state this limitation.

Cosine similarity is `(q · d) / (||q|| ||d||)`: direction agreement between vectors. It is independent of vector length and is not an 82% algorithm-match probability when its value is 0.82. Scores are finite and bounded to [-1, 1]; invalid encoder outputs fail safely.

## Configuration, model setup, and resources

The retrieval configuration is independent of LLM settings. Invalid Groq credentials or provider selection do not disable `/similar`. It reads these backend settings using the established root .env/process precedence:

| Setting | Default |
| --- | --- |
| RETRIEVAL_METHOD | tfidf |
| RETRIEVAL_TOP_K | 5, allowed 1–20 |
| EMBEDDING_MODEL | sentence-transformers/all-MiniLM-L6-v2; or algolens/minilm-ft (Stage 7 fine-tuned model) |
| EMBEDDING_CACHE_DIR | .cache/models/all-MiniLM-L6-v2 (or .cache/models/algolens-minilm-ft for the fine-tuned model), relative to repository root |

TF-IDF needs the standard `pip install -e './backend[dev]'`. Optional semantic setup from the repository root is:

```powershell
backend/.venv/Scripts/python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
backend/.venv/Scripts/python.exe -m pip install -e './backend[semantic]'
backend/.venv/Scripts/python.exe -m app.retrieval.setup_model --download
```

Before running that command on another machine: expect about 90 MB of selected model/tokenizer/configuration files, several GB of optional dependency disk space, and roughly 1–2 GB of RAM as a planning estimate. Actual memory depends on library versions, process count, and inputs; this is not a measured memory requirement. The observed model cache here is **87.3 MiB**. CPU PyTorch's wheel downloaded here was 126.6 MB; installed packages occupy more space. No GPU or paid account is required. The full upstream repository contains additional export/weight formats; setup downloads only the required safetensors/tokenizer/configuration files.

`setup_model.py --download` is the sole network download path. Without the flag it exits before importing download libraries. It resolves an upstream commit, downloads the selected files at that revision, loads them locally, verifies an embedding, and writes a local identity marker containing model ID, revision, and dimensions. The verified revision here is `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`.

Runtime reads only a model directory with the expected identity marker, calls SentenceTransformer with CPU, `local_files_only=True`, and `trust_remote_code=False`, and makes no hosted embedding requests. A missing/corrupt model, missing optional dependencies, or encoding failure causes a visible TF-IDF fallback. `requested_method=semantic` and `retrieval_method=tfidf` record the distinction; individual matches use the actual method. No weights or cache files are committed; `.cache/` is ignored.

After setup, select `RETRIEVAL_METHOD=semantic` in backend configuration and restart. The implementation leaves existing real .env files unchanged. To enforce offline operation additionally, set `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` in the backend process. The setup command intentionally requires internet; search and evaluation do not.

## Caching and concurrency

The loader hashes catalog bytes together with the retrieval representation version. Changes to any catalog field safely invalidate the index, even if the search text happens to be unchanged. Bump `REPRESENTATION_VERSION` when changing text preparation/vectorizer policy. The process retains at most two indexes and one local encoder. Catalog changes regenerate corpus vectors while reusing an unchanged loaded model.

The model cache key includes model ID, resolved local directory, and file names, sizes, and modification timestamps. Model changes produce a new encoder/index key; weights are stat'ed rather than rehashed on every query. This lightweight invalidation assumes ordinary filesystem timestamp behavior. There is no persistent embedding matrix, Redis, database, or vector store. Restarting regenerates a small corpus index. Multiple backend workers each have their own memory cache.

A lock guards initialization and neural search. `/similar` is synchronous and FastAPI executes it in a worker thread. Combined analysis offloads search with `run_in_threadpool`, so heavy loading/encoding does not occupy the event loop. Optional integrated retrieval has a three-second waiting budget: on timeout, the successful analysis and hints return with a safe warning. A worker already loading a model may finish and warm the cache after the response. A first standalone search has the existing browser deadline of 45 seconds. This is a small single-process design, not distributed search or a throughput claim.

## API and frontend

`POST /api/v1/similar` accepts `{"statement":"...","k":5,"method":"tfidf"}`. The optional `method` is a per-search choice: `tfidf` (word match) or `finetuned` (the Stage 7 model `algolens/minilm-ft`, used from `EMBEDDING_CACHE_DIR` when that names the fine-tuned model, otherwise from `.cache/models/algolens-minilm-ft`). Leaving it out keeps the configured `RETRIEVAL_METHOD`. Other values return 422. It shares the existing 20–20,000 trimmed Unicode-character input contract; malformed JSON, blank/invalid statements, and noninteger/out-of-range K return 422. The service handles an empty catalog/query explicitly. The endpoint returns a safe 503 for configuration/catalog failures without exposing raw exceptions.

SimilarResponse includes actual query, query source, requested/actual method, the embedding model that ranked the matches (`embedding_model`, null for TF-IDF), catalog revision, matches, and warnings. Each match contains ID, title, description, difficulty, technique tags, finite cosine score, actual method, metadata/signal-based explanation, original-practice provenance, and null URL. No model generates recommendation explanations.

`POST /api/v1/analyze` adds optional server-owned `similar_problems` and `retrieval_warning`, outside AnalysisContent. The Groq adapter, prompt, generation schema, and single request remain unchanged. Fake mode always searches the actual user statement. Real AI mode may reuse an existing simplification only when the provider reports no uncertainties. That rule is a heuristic, not a semantic reliability proof; the response and UI disclose AI query provenance. With reported uncertainty, raw text is used. No extra rewrite request occurs.

Retrieval configuration/loading/timeout failures cannot replace a successful analysis with an error. The frontend also discards malformed optional retrieval data while retaining valid analysis/hints. Standalone malformed retrieval responses are rejected safely. **Find similar problems** makes only a `/similar` request. **Assess constraints only** still uses only `/assess`. All actions share input validation, duplicate-submit protection, stale-result clearing, and preserved input on error.

The existing design is preserved. Similar Problems shows up to five original practice cards with difficulty, tags, scores, actual method, explanations, and limitations. It starts collapsed for combined analyses because tags may hint at a technique, and expanded for explicit practice search. A **Similar-problem matching** switch in the input panel chooses **Word match** (the default) or **Fine-tuned model** for each search. Changing it while results are shown reruns only the `/similar` search; the analysis and hints stay. A full analysis searches with the server default, so the app reruns the practice search when that differs from the switch. If the server cannot load the fine-tuned model, the results say so in a visible note and use word match. No fake external links are rendered. Desktop/mobile browser checks and screenshot inspection cover the flow.

## Measured experiment and metric definitions

Run from the repository root after installing normal dependencies:

```powershell
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
backend/.venv/Scripts/python.exe -m app.retrieval.evaluate --output docs/retrieval_results.json
```

If the local encoder is unavailable, the script measures TF-IDF and records semantic results as **not evaluated**. It never substitutes fallback TF-IDF numbers into a semantic result. The report records corpus revision, representation version, model commit, dependency versions, per-query IDs, and story-pair overlap.

For query-specific relevant set R and returned top-five set A:

- Precision@5 = |A ∩ R| / 5. Returning fewer than five does not shrink the denominator.
- Recall@5 = |A ∩ R| / |R|. The six-relevant-record query uses denominator six.
- Reciprocal rank = 1 / position of the first relevant result in the full returned positive-score ranking; zero when no relevant result is returned. MRR averages these values, not their ranks. It is not truncated at five or at the public API's K limit.
- For the no-relevant-record query, P@5 is zero; recall/MRR are undefined and excluded from those means. The report states 14 total queries and 13 queries contributing recall/MRR. This query's returned neighbors remain visible as failure evidence.
- For each story pair, top-five Jaccard overlap = intersection size / union size. It measures ranking consistency, not correctness.

Observed with catalog revision `a50a6c0bbe14d476` and **provisional labels**:

| Representation | Method | P@5 | R@5 | MRR |
| --- | --- | --- | --- | --- |
| Raw narrative | TF-IDF | 0.2286 | 0.7308 | 0.6468 |
| Raw narrative | MiniLM | 0.2714 | 0.8077 | 0.7532 |
| Authored normalized task | TF-IDF | 0.3000 | 0.9231 | 0.8846 |
| Authored normalized task | MiniLM | 0.3286 | 0.9744 | 1.0000 |

Normalized queries are a separate authored representation experiment, not a claim that production automatically normalizes raw statements equally well. No hints, predicted tags, ground-truth technique labels, or known solutions are injected into representations. Query descriptions can still share task vocabulary with the catalog; the small curated collection and subjective labels limit generalization. There is no train/test learning, fine-tuning, independent held-out benchmark, or statistical significance claim.

Failures and comparisons to retain:

- Raw `capacity_timetables`: TF-IDF's first two neighbors were skyline rectangle and coin combinations, with recall@5 = 0. MiniLM retrieved freight capacity first but still reached only recall@5 = 0.5.
- Raw `rainfall_intervals`: MiniLM put interval updates and interval union first and missed the fixed range-sum relevant record in its top five. TF-IDF retrieved the labeled range-sum match. Similar words/meaning do not guarantee the right computational operation.
- Raw `prerequisites`: TF-IDF missed both relevant records in its top five. MiniLM did better on that query.
- `circle_geometry`: neither method has a relevant catalog example; both still return weak textual neighbors. No calibrated out-of-domain rejection is implemented.
- For normalized `stateful_choices`, MiniLM recalls four of six relevant records (0.6667), while MRR is 1 because its first result is relevant. High MRR does not imply complete recall.
- Raw story-pair Jaccard overlap is low: partition 0.111 for both methods; range sums 0.429 TF-IDF versus 0.250 MiniLM; weighted paths 0.250 versus 0.429. Semantic normalization improves two pairs, but does not make narrative invariance universal.

## Verification and file guide

Automated tests force TF-IDF defaults, a temporary absent model directory, offline Hugging Face settings, ignored real dotenv contents, and blocked external DNS/socket access. Semantic unit tests use deterministic mock vectors. A subprocess test refuses neural-library imports during app startup; setup without `--download` is tested; missing-model evaluation never disguises fallback as semantic measurement.

Observed checks: 248 backend tests passed in 13.67s; TypeScript/Vite production build passed (38 modules, Vite 2.81s); the final complete browser run passed 52 desktop/mobile tests in 1.2 minutes. An earlier locator failure and its correction are recorded in LEARNING_LOG.md. Tests ran on 5174/8001 while the user's 5173/8000 servers remained running. Screenshots were inspected at both viewports. Real neural verification is a separately labeled manual offline smoke/evaluation, not part of the automated suite. After the final provenance-only change, all 30 retrieval unit tests also passed.

| File | Study responsibility |
| --- | --- |
| `app/data/practice_problems.json` | Inspect/edit original task descriptions and provenance |
| `app/data/retrieval_queries.json` | Review provisional relevance IDs and rationales |
| `app/schemas/retrieval.py` | Catalog and response validation, bounded K, honest methods |
| `app/schemas/analysis_input.py` | Shared input contract without output-schema cycles |
| `app/retrieval/catalog.py` | Task representation and revision hashing |
| `app/retrieval/retrievers.py` | TF-IDF, task-aware encoding, cosine, deterministic ranking |
| `app/retrieval/cache.py` | Local-only loading, bounded cache, invalidation, locking |
| `app/retrieval/config.py` | Retrieval settings independent of provider validity |
| `app/retrieval/setup_model.py` | Explicit download and local identity verification |
| `app/services/similar_problem_service.py` | Fallback policy, observable explanations, provenance |
| `app/api/routes/similar.py` | Standalone worker-thread endpoint and safe errors |
| `app/retrieval/evaluate.py` | Correct metrics, representation comparison, failure evidence |
| `frontend/src/components/SimilarProblems.tsx` | Cards, method/score caveats, collapsed recommendations |
| `docs/retrieval_results.json` | Actual reproducible per-query results |

Backend file paths in the table are relative to backend/. Existing AnalysisService/App/API types are extended rather than replaced. Tests live in test_retrieval.py, test_similar_api.py, and the existing workflow/provider suites.

Primary references: [TfidfVectorizer](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html), [Sentence Transformers semantic search](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html), [MiniLM model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), and [local-files-only model loading](https://sbert.net/docs/package_reference/sentence_transformer/model.html).

## Twelve learning concepts

1. **Information retrieval:** search a fixed collection for relevant records. `ledger_ranges` is returned from the catalog rather than invented from a prompt.
2. **TF-IDF:** term frequency captures local repetition; inverse document frequency downweights common corpus terms. The implementation also uses bigrams and English stop words. This is a strong, inspectable baseline.
3. **Vectors:** a fitted vocabulary gives each TF-IDF dimension a known term/phrase; a document becomes a sparse numeric row. No vocabulary is learned from each new query.
4. **Sentence embeddings:** MiniLM maps a task to a learned dense 384-number representation. Unlike a TF-IDF coordinate, one embedding coordinate is not a directly named algorithm feature.
5. **Cosine similarity:** compare vector directions, not probabilities. The mock-encoder test uses [3,0] and [1,0] to verify cosine 1 despite different lengths.
6. **Semantic versus algorithmic similarity:** a rainfall story can resemble interval-update prose while asking static sums. Necessary operations, positivity, contiguity, direction, and update timing can change the algorithm.
7. **Top-K:** return the K highest-ranked eligible candidates, not K guaranteed relevant tasks. Public K is capped at 20, with five cards shown in the UI.
8. **Precision and recall:** precision measures how many shown results are labeled relevant; recall measures how much of the query's relevant set was recovered. A query with six relevant tasks cannot achieve recall 1 from five results.
9. **MRR:** rewards an early first useful result. It can be perfect while recall remains incomplete, as the broad stateful-choice query demonstrates.
10. **Caching:** precompute corpus vectors once per revision; encode only each incoming query. Changing catalog/preparation/model identity invalidates the right cache rather than serving stale vectors.
11. **Baselines and experiments:** using the same queries/representations/labels makes TF-IDF versus MiniLM comparisons meaningful. Keep wins and failures; a larger model is not automatically better on every query.
12. **Future contrastive learning/reranking:** reviewed positive pairs and hard negatives such as static sums versus interval updates could eventually teach algorithm-aware representations. Separate train/validation/test data and compare against this baseline before adopting improvements. Stage 5 might add verified algorithm-aware features or ranking experiments, but no training, reranker, or later-stage implementation starts here.

# Stage 5: task-cue reranking, hard negatives, and a held-out split

Stage 4 showed text similarity confusing tasks that share vocabulary but need different algorithms (static range sums versus interval updates; unrelated neighbors for out-of-catalog queries). Stage 5 measures one small, explainable fix without training, new dependencies, or Groq calls.

## What changed

- **Catalog: 36 → 50 original records.** The 14 additions are mostly *hard negatives* placed next to existing records: range sums with point updates (vs. static `ledger_ranges`), static range minimum, weighted interval selection (vs. maximum-count `meeting_schedule`), grid flood fill (vs. `maze_steps`), 0/1-weight and negative-weight shortest paths (vs. the Dijkstra records), minimum spanning tree, unsorted two-sum (vs. sorted `pair_budget`), longest common subsequence, subset sum, maximize-the-minimum placement, lowest common ancestor, and bipartite checking. Same provenance rules: original text, `source_url: null`, technique labels excluded from retrieval text.
- **Queries: 14 → 36, with an explicit `split`.** The original 14 are the **dev** split. The 22 new **test** queries were written *before* any cue rule existed and were never used to choose rules or weights. They include 8 hard negatives, a static-sum story pair, technique coverage the dev split lacked, and one no-match geometry query. Labels remain `provisional_author_judgment`.
- **Task cues** (`app/retrieval/cues.py`): ~23 regex signals over the solution-free task text, such as fixed data vs. updates, contiguous vs. gaps allowed, directed vs. undirected, nonnegative vs. negative edge weights, weighted vs. unit steps, minimize-max vs. maximize-min, plus binary cues (graph, tree, grid, many queries, index ranges, time intervals, strings, counting, connectivity, cycles, single-use items, exact target, sorted input, geometry, next greater, common ancestor, two-way split). Opposite cues share a **signed axis**, so a conflict lowers similarity. Negated phrases ("never updated", "need not be contiguous") are stripped before the opposite cue is tested. Edge-weight axes only activate when graph vocabulary is present.
- **`CueReranker`** wraps either base retriever: `score = (1 − w) · text_cosine + w · cue_cosine`, still in [−1, 1]. Only positive blended scores are returned, so a strong cue conflict can remove a lexically similar record entirely. `w = 0.2` (`CUE_WEIGHT`) was chosen on the dev split only.
- **API/UI:** `SimilarResponse.reranking` is `"task_cues"` or `"none"`. Explanations add "Shared task cues: …". The UI shows "TF-IDF + task cues" and "Blended score". `RETRIEVAL_RERANK=none` restores the exact Stage 4 ranking. Older responses without the field still render.

## Weight selection (dev split only)

Objective: mean of R@5 and MRR over raw and normalized dev queries, TF-IDF base, 50-record catalog.

| w | none | 0.1 | 0.15 | **0.2** | 0.25 | 0.3 | 0.4 | 0.6 |
|---|---|---|---|---|---|---|---|---|
| objective | 0.728 | 0.853 | 0.856 | **0.864** | 0.857 | 0.852 | 0.841 | 0.831 |

Gains form a broad plateau (0.1–0.35), so the result is not sensitive to the exact weight.

## Measured results (catalog `e00501f992b177b3`, queries `75aed4ad080dd355`)

| Split | Query | Ranking | P@5 | R@5 | MRR |
|---|---|---|---|---|---|
| dev (14) | raw | TF-IDF | 0.200 | 0.654 | 0.574 |
| dev (14) | raw | TF-IDF + cues | 0.257 | 0.808 | 0.904 |
| dev (14) | normalized | TF-IDF | 0.286 | 0.910 | 0.776 |
| dev (14) | normalized | TF-IDF + cues | 0.286 | 0.910 | 0.833 |
| **test (22)** | raw | TF-IDF | 0.145 | 0.714 | 0.467 |
| **test (22)** | raw | TF-IDF + cues | **0.182** | **0.857** | **0.699** |
| **test (22)** | normalized | TF-IDF | 0.200 | 0.952 | 0.909 |
| **test (22)** | normalized | TF-IDF + cues | **0.218** | **1.000** | **0.952** |

Full per-query output: [retrieval_results_stage5.json](retrieval_results_stage5.json). MiniLM was **not evaluated** in Stage 5 because the optional model is not installed on the machine that ran it; the report says so rather than substituting fallback numbers. Stage 4's MiniLM results remain in [retrieval_results.json](retrieval_results.json) for the 36-record catalog. Adding 14 distractors lowered the plain TF-IDF dev baseline (raw R@5 0.731 → 0.654), as expected for a larger catalog.

## Held-out wins and remaining failures (raw test queries)

Improved: `cheapest_day_lookup`, `frozen_price_totals` (static sums now rank `ledger_ranges` first instead of the update record), `token_corridors`, `unique_streak`, `taller_ahead`, `rival_dorms` (no shared TF-IDF terms; found only through cues), `pipeline_layout` (recall 0 → 1), `common_genes`, `exact_parcel`, `dungeon_moves`, `payroll_subtrees`.

Still failing, kept as evidence and not tuned against:

- `mixing_desk_levels` (updates + range sums): "set one channel to a new level" does not trigger the update cue, so the hard negative still wins.
- `archive_page_sums`, `merging_clubs`: story vocabulary ("word counts per page", "clubs merge") shares too little with the task text, and no cue fires strongly enough.
- `lecture_fees`: `paid_bookings` ranks 4th. The weighted/unweighted interval distinction has no cue.
- `polygon_area` (no relevant record): weak neighbors are still returned. No out-of-domain abstention is implemented.

## Limits

The same author wrote the queries, labels, and cue rules. Writing the test split before the rules reduces, but does not remove, that bias: 21 positive test queries is small and the improvement is exploratory evidence, not proof of generalization. Cues are keyword rules: they miss paraphrases, can fire on incidental words, and do not identify algorithms. Semantic + cues is implemented and unit-tested with fake encoders but not measured. Reranking adds about 6 ms per search on the 50-record catalog (cue vectors are cached per index).

# Stage 5b: label review, full technique coverage, out-of-catalog notice

- **Catalog 50 → 58.** One original second example was added for each technique that had a single record (Fenwick, sparse table, Bellman–Ford, binary lifting, flood fill, hash map, MST, 0/1 BFS). `catalog_check` caught one near duplicate (range max vs. range min, cosine 0.80), which was reworded. Now every technique has at least 2 records.
- **Labels reviewed** under a written policy; see [LABEL_REVIEW.md](LABEL_REVIEW.md). The status is `assistant_reviewed_pending_user`, **not** human-reviewed.
- **Queries 36 → 42.** Six out-of-catalog test queries were written before the notice rule existed.
- **Cue weight kept at 0.2.** After relabeling, the dev sweep is flat (0.15–0.4 within 0.02 objective, with 0.4 marginally best). Changing the default for a noise-level difference after test results were seen would be cherry-picking.

## "No close match" notice

On the dev split, **no score threshold separates** real matches from out-of-catalog queries. The geometry query's top score (0.245) is higher than several genuine matches (as low as 0.138). The notice therefore uses topic **coverage** instead: if the query has a task cue that no catalog record shares with the same sign, the response lists it in `uncovered_topics` and the UI shows "No close match in this catalog". Results stay visible.

| Split | No-match queries flagged | Real-match queries wrongly flagged |
|---|---|---|
| dev (design) | 1/1 | 0/13 |
| **test, held-out** | **1/7 raw · 2/7 normalized** | **1/21** |
| test after the inflection fix (no longer held-out) | 1/7 · 2/7 | 0/21 |

The held-out false flag was a real cue bug: "maximiz**ing** the minimum" did not match the "maximize the minimum" pattern, so a covered topic looked uncovered. Both min/max patterns now accept inflections. The fix was found on the test split, so the post-fix row is not a held-out result.

**Limitation:** the notice only fires for topics that some cue describes (currently geometry, and objectives such as maximize-the-minimum). String matching, number theory, games and flows have no cue, so they pass silently. Adding cues for those topics is deliberately **not** done here: the new out-of-catalog test queries cover exactly those topics, so adding the cues and measuring on those queries would make the evaluation meaningless. A fresh no-match query set should be written by someone else first.

## Results (catalog `6a5fc5904c6de7d5`, queries `8a061f5d9df1b6b4`, TF-IDF)

| Split | Query | Ranking | P@5 | R@5 | MRR |
|---|---|---|---|---|---|
| dev (14) | raw | text | 0.171 | 0.556 | 0.606 |
| dev (14) | raw | + cues | 0.257 | 0.756 | 0.865 |
| dev (14) | normalized | text | 0.257 | 0.846 | 0.737 |
| dev (14) | normalized | + cues | 0.286 | 0.893 | 0.776 |
| test (28: 21 positive, 7 no-match) | raw | text | 0.136 | 0.595 | 0.460 |
| test (28) | raw | + cues | **0.164** | **0.738** | **0.678** |
| test (28) | normalized | text | 0.200 | 0.881 | 0.906 |
| test (28) | normalized | + cues | **0.214** | **0.929** | **0.952** |

These are not comparable with the Stage 5 table. The catalog, labels and no-match count changed, and P@5 counts each no-match query as 0. Full per-query output: [retrieval_results_stage5b.json](retrieval_results_stage5b.json). MiniLM is still not evaluated on this machine.

# Stage 6: verified external records

**What was added.** 14 `external_curated` records from Kattis (catalog 58 → 72; 58 original + 14 external). On 2026-11-20 the assistant opened each problem page (all returned HTTP 200) under decision 026. It read the title, author, source and the Creative Commons badge on each page: 8 are CC BY 3.0, 5 are CC BY-SA 3.0 and 1 is CC0. This is **assistant review, not human verification**, and each `license_note` says so and cites the page.

**What is stored.**
- AlgoLens stores a paraphrased summary and a link, never the original statement text.
- Because CC BY and BY-SA require credit, every external record has an `attribution` line (title, author, source, license) and a `license_url`. The match card shows both under the "Open original problem" link.
- For BY-SA records, the paraphrased summary is offered under CC BY-SA 3.0, and the attribution says so.
- Backend and browser reject an external match without credit, and reject a non-https license link.

**Left out, with reasons.**
- `conveyorbelts` (max flow) and `frosting` (pure arithmetic): verified and licensed, but their techniques are outside the catalog's 25-technique taxonomy. Adding a one-record technique would fail the coverage check.
- Kattis's site-wide licensing page (`/help/licenses`) returned 404, and the Terms of Service page had no reuse text. Permission therefore rests on each page's own license badge, which links to the Creative Commons deed.

**Labels.** The new records were labeled against every query with the existing policy (LABEL_REVIEW.md), not only where they happened to rank well. 12 queries gained relevant IDs (see LABEL_REVIEW.md); hard negatives were kept out, for example Dijkstra for the 0/1-weight query and Fenwick for static range sums. The status remains `assistant_reviewed_pending_user`. Cue rules and the weight (0.2) were **not** changed.

## Results (catalog `3d6d20895ba4f673`, queries `2181d623041c5c7d`, TF-IDF)

| Split | Query | Ranking | Stage 5b (58 records) P@5 / R@5 / MRR | Stage 6 (72 records, relabeled) P@5 / R@5 / MRR |
|---|---|---|---|---|
| dev | raw | + cues | 0.257 / 0.756 / 0.865 | 0.300 / 0.726 / 0.904 |
| dev | normalized | + cues | 0.286 / 0.893 / 0.776 | 0.343 / 0.853 / 0.776 |
| test (held-out) | raw | text | 0.136 / 0.595 / 0.460 | 0.136 / 0.464 / 0.505 |
| test (held-out) | raw | + cues | 0.164 / 0.738 / 0.678 | 0.186 / 0.683 / 0.712 |
| test (held-out) | normalized | + cues | 0.214 / 0.929 / 0.952 | 0.257 / 0.909 / 0.952 |

**Before relabeling** (the new records counted as irrelevant everywhere), held-out raw + cues was 0.150 / 0.667 / 0.639. "No close match" flagging is unchanged: 1/7 raw and 2/7 normalized no-match queries flagged, and 0/21 false flags.

**How to read this.** The two columns are **not** directly comparable, because both the catalog and the relevant sets changed.
- P@5 and MRR rose: more correct neighbours now exist.
- R@5 fell: several queries now have more relevant records than fit in five slots, and new distractors compete. For example, the `stateful_choices` query now has 11 relevant records.

None of this shows the method improved; it is a bigger, more realistic catalog measured honestly. Full per-query output: [retrieval_results_stage6.json](retrieval_results_stage6.json).

**Known regression (fixed in 6b below).** For "range-sum queries on an array that is never updated", the update-based `sensor_adjustments` edged out the static `ledger_ranges` (0.352 vs 0.351). The cause first given here, a cue gap, was **wrong**: the cue rules already mark the conflict. The real cause is lexical; see 6b.

## Stage 6b: plural folding in TF-IDF

**Diagnosis.** The cue rules already handled the slipping query above: the query is "fixed data", `ledger_ranges` agrees and `sensor_adjustments` conflicts ("assignments" are updates). The ranking was lost on text. TF-IDF treated "range" and "ranges", or "query" and "queries", as unrelated words. The query's "range-sum queries" overlapped the update record's exact wording more than the static record's "index ranges".

**Change.** TF-IDF now folds simple plurals on both the catalog and query side: "-ies" becomes "-y", and a trailing "s" is dropped except after "ss", "us" or "is". Stop words are removed first, exactly as before. This is not a stemmer. `analyze()` in `retrievers.py` reproduces scikit-learn's word analyzer (English stop words, unigrams + bigrams), and a run with folding switched off reproduced the previous dev numbers exactly. `REPRESENTATION_VERSION` is now `task-only-v1-plural`, so cached indexes rebuild.

**Chosen on dev only.** Dev split, with the cue weight unchanged at 0.2; each cell is P@5 / R@5 / MRR:

| Dev | Before | After |
|---|---|---|
| raw text | 0.186 / 0.488 / 0.624 | 0.200 / 0.515 / 0.629 |
| raw + cues | 0.300 / 0.726 / 0.904 | 0.329 / 0.784 / 0.904 |
| normalized text | 0.314 / 0.821 / 0.737 | 0.357 / 0.873 / 0.788 |
| normalized + cues | 0.343 / 0.853 / 0.776 | 0.343 / 0.853 / 0.801 |

The unit-test query now ranks `ledger_ranges` first by a clear margin (0.426 vs 0.379).

**Held-out test, measured once afterwards (catalog `827559d9f7ca0747`).** Nothing was tuned on these numbers.

| Test (held-out) | Before | After |
|---|---|---|
| raw text | 0.136 / 0.464 / 0.505 | 0.150 / 0.528 / 0.466 |
| raw + cues (**app default**) | 0.186 / 0.683 / 0.712 | 0.186 / 0.683 / 0.712 (unchanged) |
| normalized text | 0.221 / 0.774 / 0.905 | 0.221 / 0.774 / 0.873 |
| normalized + cues | 0.257 / 0.909 / 0.952 | 0.264 / 0.925 / 0.921 |

**How to read this.** On held-out data the default configuration is unchanged. Elsewhere, recall and precision rise slightly while MRR falls slightly. The test split confirms "no harm to the default", not a general improvement. "No close match" flagging is unchanged (1/7 raw, 2/7 normalized, 0/21 false flags). Full output: [retrieval_results_stage6b.json](retrieval_results_stage6b.json).


## Stage 7: data for a fine-tuned retriever (decision 029)

The catalog grew from 72 to 301 records (287 original, 14 Kattis), covering 38 techniques with at least 5 records each. The 13 new techniques are segment tree, Floyd–Warshall, strongly connected components, bridges and articulation points, trie, binary search, backtracking, priority queue, stack, sweep line, maximum subarray, monotonic deque and Euler paths. No records were added for the no-match test topics (string matching, primes, recurrences, games, max flow, hulls, polygon area, enclosing circles), so those queries still test the "no close match" notice. Every new record was checked against all existing queries, and the matching queries gained labels.

There are now 150 queries: 70 `train` (fine-tuning only), 25 `dev` (model and epoch selection) and 55 `test` (held out). Each new query targets a family of records that share a main idea under the [label policy](LABEL_REVIEW.md). Labels were approved by automated review at the user's request and are **not human-reviewed**. A train query that paraphrased a test query was rewritten; the highest train-to-other-split TF-IDF similarity is now 0.36. `backend/app/data/test_split.lock.json` freezes the test queries and catalog content (line endings ignored), and training refuses to run if either changes.

Larger relevant sets (up to 9 records) cap recall@5 lower than in Stage 6, so these numbers are not comparable with earlier stages.

### Baseline before training (catalog `157d6fd713b8f75e`, queries `e71f8af464bb0958`, TF-IDF)

| Split | Queries | Text only R@5 / MRR | + cues R@5 / MRR |
|---|---|---|---|
| dev raw | 25 (23 with matches) | 0.247 / 0.491 | 0.373 / 0.625 |
| test raw | 55 (46 with matches) | 0.243 / 0.446 | **0.325 / 0.602** |
| test normalized | 55 | 0.469 / 0.909 | 0.485 / 0.885 |

Full rows are in [retrieval_results_stage7_baseline.json](retrieval_results_stage7_baseline.json). The "no close match" notice flags 1 of 9 raw held-out no-match queries with no false flags.

**Success margin, stated before training:** on raw test queries, the fine-tuned model + cues must reach at least **R@5 0.375 and MRR 0.652** (TF-IDF + cues plus 0.05 each). Otherwise the model is reported and not offered. TF-IDF + cues stays the default either way.

### Held-out result: passed (scored once on 2026-12-06)

The model `algolens/minilm-ft` (revision `7ba4afed1f31`, best epoch 4 of 4 on dev, trained on an NVIDIA GPU, release `model-v1`) was scored on the test split once, after training. It ran on CPU with the same data hashes as the baseline. Nothing was retrained, reselected or retuned afterwards.

| Test split, 55 queries (46 with matches) | Raw R@5 / MRR | Normalized R@5 / MRR |
|---|---|---|
| TF-IDF + cues (baseline, the default) | 0.325 / 0.602 | 0.485 / 0.885 |
| MiniLM base + cues | 0.366 / 0.718 | 0.562 / 0.937 |
| MiniLM fine-tuned, text only | 0.510 / 0.867 | 0.627 / 0.951 |
| **MiniLM fine-tuned + cues** | **0.497 / 0.878** | 0.622 / 0.962 |

On raw test queries, fine-tuned + cues clears the margin of 0.375 / 0.652 by +0.122 R@5 and +0.226 MRR. The base model alone does not clear it: its R@5 is 0.366, so fine-tuning is the source of the gain. The "no close match" notice behaves the same as the baseline (1 of 9 raw no-match queries flagged, no false flags). Dev raw + cues is 0.503 / 0.815. Full rows are in [retrieval_results_stage7.json](retrieval_results_stage7.json).

Read these numbers with care:
- **Labels are not human-reviewed.** The same automated process wrote the records, the queries and their labels (decision 029). The scores measure agreement with that process, not with an independent judge, and the shared writing style may make held-out queries easier for a model trained on train queries.
- **The test set is small.** With 46 scored queries, one query moves R@5 by about 0.02.
- **Cues and the text-only model.** On test, the fine-tuned model without cues has a slightly higher R@5 (0.510 vs 0.497) and a lower MRR. The cue weight was not changed because of this; changing it now would be tuning on test.
- A higher score shows the model finds labeled similar records more often. It does not show that the records are algorithmically equivalent.

Because the margin was met, the fine-tuned model is offered as an **option**. TF-IDF + cues stays the default. To use it on the main PC:

```powershell
backend/.venv/Scripts/python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
backend/.venv/Scripts/python.exe -m pip install -e './backend[semantic]'
backend/.venv/Scripts/python.exe -m app.retrieval.setup_model --download-trained
```

Then pick **Fine-tuned model** under "Similar-problem matching" in the app, or send `"method": "finetuned"` to `/api/v1/similar`. To make it the server default instead, set `RETRIEVAL_METHOD=semantic` and `EMBEDDING_MODEL=algolens/minilm-ft` in the backend configuration and restart. The first fine-tuned search after a restart loads the model and encodes the catalog (about 15 s on this laptop's CPU); later searches take tens of milliseconds. `--download-trained` fetches the pinned release zip (83.4 MB), checks its sha256 before unpacking, and unpacks it into `.cache/models/algolens-minilm-ft`. That folder is used automatically when `EMBEDDING_CACHE_DIR` is not set; a relative `EMBEDDING_CACHE_DIR` is resolved from the repository root. As with the base model, a missing or broken model falls back visibly to TF-IDF.

Known baseline weakness: `paint_ranges_sum` (range assignment with range sums) repeats the phrase "range-sum queries on an array" and outranks the static-array record `ledger_ranges` for a static range-sum question. Cues lift `ledger_ranges` from 7th to 2nd but cannot overturn that text overlap. Records were not reworded and the cue weight was not retuned to hide it.

## Training on a GPU PC

Training runs on a separate PC with an NVIDIA GPU. Nothing trains during tests, builds or CI.

1. On the training PC, install Git, Python 3.11–3.13 and a current NVIDIA driver. To publish the result, also install the GitHub CLI and sign in (`gh auth login`).
2. Get the code and run the training script from the repository folder:

   ```powershell
   git clone https://github.com/honey-cake7/AlgoLens.git
   cd AlgoLens
   powershell -ExecutionPolicy Bypass -File scripts\train_gpu.ps1
   ```

   On an existing clone, run `git pull` instead of `git clone`. For an RTX 50-series card, add `-Cuda cu128`. If the GPU runs out of memory, add `-BatchSize 16`.
3. The script creates `backend\.venv-train`, installs CUDA PyTorch and the `train` extra, checks the GPU, downloads the base MiniLM model (~90 MB, explicit), checks the test-split lock, runs the backend tests and trains. After each epoch it scores the **dev** split only and keeps the best epoch; epoch 0, the unchanged base model, is a candidate too. The test split is never scored there.
4. It prints the path of `.cache/release/algolens-minilm-ft-<date>.zip`, its sha256 and a `gh release create` command. Running that command publishes the zip as a GitHub Release asset.
5. Back on the main PC, pin the asset URL and sha256 in `TRAINED_MODEL_RELEASE` (`backend/app/retrieval/config.py`). Then run `python -m app.retrieval.setup_model --download-trained`, which checks the sha256 before unpacking. Then score the held-out split **once** with `python -m app.retrieval.evaluate`, using `EMBEDDING_MODEL=algolens/minilm-ft`.

Training uses MultipleNegativesRankingLoss on 913 (anchor, positive, hard negative) triples: train queries (raw and normalized) to each relevant record, plus each record's story to its task text. The hard negative is the record TF-IDF ranks highest with a different main technique. Technique labels pick negatives only; they never enter the model's input. The model folder's `algolens_model.json` records the base revision, data hashes, seed, settings and dev metrics.
