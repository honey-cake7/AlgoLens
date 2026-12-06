# Architectural decisions

## 001 — One repository, modular monolith

Keep frontend and backend together with separate dependency environments. This makes changes easy to review and avoids network boundaries between backend feature modules. Use the existing workspace as the root rather than nesting another repository; the root directory is now AlgoLens. Microservices, queues, and production infrastructure add no value for initialization.

## 002 — FastAPI and Pydantic

FastAPI provides concise Python routes and generated OpenAPI docs. Python also provides a direct path to future NLP experiments. Pydantic validates runtime contracts, including future structured LLM outputs. Type correctness and schema correctness cannot prove semantic correctness, so model evaluation remains a separate requirement. Uvicorn serves the API locally.

## 003 — React, TypeScript, Vite, Tailwind

React supports incremental components and stateful interactions. TypeScript catches mismatched contracts during development. Vite keeps local feedback fast and creates production bundles; Tailwind provides consistent responsive styling without a component framework. Use Tailwind's Vite plugin and CSS import. Keep a single page in App.tsx until routing is necessary.

## 004 — LLM-first, beginning in Stage 2

Start with an existing model to learn what representations and evaluations the product needs before spending effort training a dedicated model. Stage 1 established the mock interface. Stage 2 adds the provider boundary and structured output with Groq Free, replacing the original paid-OpenAI integration plan to respect the explicit ₹0 budget. No OpenAI API SDK or paid service is integrated.

## 005 — Explicit configuration and minimal dependencies

Backend CORS origins come from environment configuration; frontend API location is public configuration. Local defaults make first startup straightforward. Ignore .env and document examples. Keep credentials out of source and browser bundles. Use a frontend lockfile; Python uses compatible bounded dependency ranges for this stage, with a Python lock strategy deferred until reproducible deployment or collaboration requires one.

## 006 — Deferred until justified

No database, pgvector, Redis, MLflow, Docker production setup, authentication, billing, scraping, or training code. Stage 2 authorized provider analysis; Stage 3 authorized local constraint/growth analysis. The user's Stage 4 request now authorizes scikit-learn retrieval and optional CPU Sentence Transformers/PyTorch, with explicit local setup and no paid services. Ollama and larger infrastructure remain deferred.

## 007 — Honest deterministic mock contract

Stage 1 established a strict statement string of 20–20,000 Unicode code points after trimming. Keep those bounds in Stage 2; the frontend mirrors them for guidance while Pydantic remains authoritative. Invalid input and malformed JSON use standard HTTP 422 responses.

The original nested mock contract established a clearly unrelated fixed example without confidence scores or keyword rules. Stage 2 extends that contract and keeps honest demo labeling through server-owned metadata.

## 008 — Local state and explicit failure states

Use React state for input, loading, errors, results and sequential hint reveal. Disable editing during a pending request, prevent duplicate submission with an immediate request reference, abort on unmount, and preserve input on failure. Clear stale results on edits and reset hints on each new response. Stage 2 increases the browser deadline to 45 seconds, above the backend's bounded provider deadline. All hints are delivered together; client reveal is not a security guarantee.

## 009 — Real browser workflow checks

Playwright is development-only and uses installed Microsoft Edge. Its local servers run the actual application; the main round trip verifies browser POST through CORS to FastAPI. Explicit interception tests failures and delayed responses without adding fake backend modes. Stage 2 runs twelve scenarios at desktop and narrow viewports, pins fake mode and empty credentials, and blocks external page requests. No UI, state-management, routing or animation library was introduced.

## 010 — Zero-budget provider selection

Default to FakeLLMProvider, which is deterministic, clearly unrelated to the submitted statement, and works without a key or network. Groq requires explicit backend configuration and an analysis submission. A small Protocol supports later local Ollama inference without provider-specific code in routes or components. No LangChain, LlamaIndex, training library, or orchestration framework is needed.

Use the current official async Groq SDK, with GPT-OSS 120B as default and a deliberate 20B alternative. The known model allowlist avoids silently switching to another model. Model availability and account billing status are not probed at startup; account Free access must be checked manually. If it is unavailable, fake mode keeps the project usable for ₹0.

## 011 — One strict request, then runtime validation

Use Chat Completions with strict JSON Schema. Generate the schema from semantic AnalysisContent, with required closed objects and explicit nullable values. Python validators add text and exact hint-order checks without complex generation-schema constructs. Pydantic validates the returned JSON; truncated or malformed output is rejected without a repair call. Provider metadata is assigned by the server, never the model.

Keep the system policy in its own module and serialize untrusted problem text separately. Explicitly preserve operation counts, contiguity, graph direction and other task semantics. The prompt asks for short educational justifications, not hidden reasoning or complete solutions. Reject fenced code blocks as a limited guard; semantic fidelity and hint restraint still need review.

## 012 — Quota and failure safeguards

One normal submission makes one request. Disable the SDK's default retries, including quota retries. Default completion budget is 3,072 tokens (512–4,096 allowed), low reasoning effort, with a total 30-second deadline (at most 40 configurable) and a 45-second browser deadline. All hint reveal is local. No streaming, tools, browsing, model listing, paid fallback, account upgrade or automatic model change is used.

Expose only fixed error codes/messages and never raw provider errors. Keep credentials in SecretStr and backend-only configuration; pin the official API host rather than accepting an environment redirect. Re-read settings per request so a restart/reconfiguration does not require a cache reset. A root .env is optional; process settings win. Never rewrite a real .env.

## 013 — Offline tests and honest completion status

Backend tests force fake defaults, ignore real .env files, block external network connections, and mock the actual SDK's HTTP transport. Browser tests force fake configuration and empty credentials and block external page requests; AI rendering uses an explicit fixture. No test or build consumes inference quota.

Live schema acceptance, account access, and semantic quality cannot be established by mocks. Stage 2 was initially recorded as implemented and verified offline, with live acceptance pending. The user's Stage 3 handoff subsequently reports Stage 2 complete and working. Record that provenance separately from automated evidence; do not claim a new live verification or completed semantic benchmark. EVALUATION.md remains a manual rubric; no live call is automatically initiated to complete it.

## 014 — Bounded numeric grammar and traceable extraction

Use standard-library regular expressions and Decimal for a narrow literal/scientific/power/product grammar. Never use eval/exec, arbitrary Python expressions, or a new parser dependency. Normalize Unicode notation with original-character offsets. Bound expression length, factors, exponents, constraint count, and numeric magnitudes; cap integers at 2^53−1 for exact JSON/browser transport. Reject malformed suffixes rather than extracting a misleading numeric prefix.

Keep numbers, meanings, and scope distinct. Descriptive evidence assigns roles; variable letters alone do not establish size. Preserve every accepted source, intersect conjunctive bounds, retain conflicts, and abstain for conditional/disjunctive meanings. Example sections are conservatively excluded. English patterns are intentionally limited and extended through positive/negative labeled tests. Do not describe regex extraction as complete semantic understanding.

## 015 — Abstract growth and conservative aggregate bounds

Evaluate nine representative functions at a reliable contextual cap. Use log10 for huge exponential/factorial values and lgamma for factorials. Expose finite log magnitude and null numeric work above 10^300. A selected profile needs a unique usable primary size; do not pick an arbitrary convenient bound among multiple arrays.

Use transparent growth bands of 10^6 and 10^8 abstract units for promising/possibly-feasible/likely-infeasible guidance. These are rough pedagogical choices, not measured throughput or universal runtime thresholds. Always expose caveats and distinguish per-instance growth from conservative all-test upper bounds. Resource headers remain context; no unsupported runtime or memory-fit prediction is made.

An aggregate sum(n) <= S overrides naive T·max(n) linear totals. With nonnegative n_i <= U, polynomial totals are bounded by S·U^(p−1). Count-dependent profiles require T, possibly derived from S and a positive explicit lower bound. Do not derive a count from a zero lower bound. Missing/conflicting information and aggregate exponential/factorial totals can remain unavailable. Conditional multi-parameter profiles illustrate possible algorithms without identifying one. See DETERMINISTIC_ANALYSIS.md for assumptions and limitations.

## 016 — Server-owned deterministic results and explicit offline access

Add `deterministic` to AnalyzeResponse, not AnalysisContent. The provider's prompt, strict generation schema, SDK adapter, retries, and one-request behavior remain unchanged. AnalysisService runs the local engine before its existing provider call, combines both results, and optionally adds a tentative wording-based discrepancy. Keep original AI guidance; fake examples are unrelated and must not be compared against the submitted statement.

Expose POST `/api/v1/assess` with the same statement validation and no provider/settings dependency. This makes local analysis accessible even when Groq settings are invalid or its request fails. Preserve safe provider errors from `/analyze`; the UI offers **Assess constraints only** explicitly instead of silently switching providers or manufacturing AI content. Both actions share loading protection and stale-result clearing. Source labels distinguish extracted evidence, deterministic heuristics, AI suggestions, and demo examples.

All Stage 3 tests stay offline; no new dependency, model call, environment-file edit, account change, or paid service is needed. Stage 3 ends after implementation, tests, build, and documentation; later milestones require a new request.

## 017 — Original catalog and local retrieval without provider calls

The user explicitly authorizes Stage 4 semantic similar-problem retrieval, superseding older deferred-retrieval and hint-quality ordering. Keep the modular monolith and original provider/deterministic paths. Add 36 original practice records with no external URLs and a Pydantic provenance contract. Share input validation through a small independent module to avoid output-schema cycles. Exclude technique labels/titles/difficulty from retrieval text; both methods search the same solution-free normalized task descriptions.

Use scikit-learn TF-IDF as default and optional Sentence Transformers MiniLM on CPU. Cosine scores are ranking values, not probabilities or algorithm proofs. Stable ID ties and explicit no-match behavior keep the baseline deterministic. No vector database, hosted embeddings, scraping, paid API, or new Groq request is justified for 36 records.

Only the explicit setup command may download selected model files. Runtime requires a local identity marker and uses local-files-only loading, CPU, and no remote code. Missing/invalid semantic setup visibly falls back to TF-IDF with actual-method labels. Corpus representation/catalog and local model fingerprints invalidate bounded in-memory caches. Keep one encoder loaded and reuse corpus vectors; worker threads keep synchronous CPU work off the event loop.

Standalone /similar has no provider dependency. Combined analysis uses the actual statement in fake mode; a real AI simplification is reused only when it reports no uncertainty, with an explicit unverified-provenance caveat. Optional retrieval has a three-second wait budget and cannot discard successful analysis/hints. A worker may finish cache warm-up after timeout. The frontend also isolates malformed optional retrieval data, preserves paste guidance, and collapses integrated recommendations because tags may reveal technique clues.

## 018 — Measured, provisional retrieval evaluation

Keep 14 authored benchmark queries separate from the catalog, including narrative changes, algorithm mismatches, multiple relevant answers, and no strong catalog match. The user selected provisional relevance labels for later human review. Record that status explicitly; never claim independent human ground truth. Do not inject technique labels or hints into query representations.

Compare TF-IDF and real cached MiniLM on identical raw and separately authored normalized queries. Measure Precision@5 with denominator five, Recall@5 with each query's full relevance set, and MRR over all returned positive-score candidates. No-relevance queries contribute P@5=0 and are excluded from undefined recall/MRR. Retain full per-query output, model/library/corpus provenance, story-pair overlap, and failure cases. Missing semantic setup means not evaluated, never disguised fallback metrics.

Optional dependencies and weights were explicitly announced and installed/downloaded for separate offline neural verification. Automated tests still use fake encoders, offline flags, ignored real dotenv contents, and blocked networks. Stage 4 ends here; algorithm-aware features, training, reranking, and larger infrastructure remain later work only on request.

## 019 — Stage 5: deterministic task cues before any learned reranker

The user requested Stage 5. Stage 4 failures were mostly about computational structure hidden under shared vocabulary (static versus updated arrays, contiguous versus subsequence, weight sign). Address that first with transparent regex cues over the same solution-free task text, blended into the existing cosine as `(1 − w) · text + w · cue` with signed axes for mutually exclusive properties. This needs no training, dependency, download, database, or Groq call, and each match can explain which cues it shares. Technique labels, titles, tags, and difficulty remain excluded from every representation.

Default `RETRIEVAL_RERANK=cues` because it improved both the dev split and a held-out test split for TF-IDF. `RETRIEVAL_RERANK=none` reproduces Stage 4 exactly. Rebuild the thin reranker per search but cache cue vectors per base index (weak references follow the existing two-index cache). A strong conflict may push a record to a nonpositive score and remove it; this is intended and measured, not hidden.

## 020 — Dev/test split and hard negatives

Keep the original 14 queries as `split: dev` and choose the cue weight only there. Write new `split: test` queries before cue rules exist, and never tune rules or weights against them. Report remaining test failures instead of fixing them in place; later rule changes must be evaluated against a newly written held-out set. Add original hard-negative catalog records beside existing ones so evaluation rewards algorithmic distinctions, not just topic overlap. Write Stage 5 measurements to a separate report so Stage 4's real MiniLM numbers remain reproducible history. Labels stay provisional author judgments until the user reviews them.

## 021 — Hardening without new dependencies

The 2026-11-14 audit (docs/SECURITY.md) reproduced a quadratic constraint-parser path, event-loop blocking, unbounded request bodies, and unlimited live-provider calls. Fix them with small pure-ASGI middleware and standard-library code rather than adding a rate-limiting or security package. The parser rewrite must keep output identical, which was verified by differential fuzzing against the previous implementation. Limits are per process and in memory, which suits a local single-user app. Shared or multi-worker deployments would need a different design, and that is out of scope.

## 022 — Stage 6 groundwork: provenance rules before external data

External records are now *representable* but not present. A record with `source_type: external_curated` must carry an https `source_url`, `source_name`, `license_note`, and `verified_on`, and original records may carry none of these. Backend and browser both validate, and the browser renders only safe https links. No external record was added. The initial requirement for a person to open and verify each source is superseded by decision 026; URLs must still never be generated or guessed. `app.retrieval.catalog_check` reports near duplicates, single-record techniques, unknown relevance IDs, and query/catalog leakage, and CI runs it in strict mode. Persistence and vector databases stay deferred: 50 in-memory records do not justify them.

## 023 — Stage 7 deliberately not implemented; Stage 8 limited to local quality

Stage 7 (trained classifiers, contrastive embeddings, rerankers) is not implemented. AGENTS.md forbids ML training, and 50 records with 36 author-labeled queries would overfit and leak. Its entry gates are recorded in ROADMAP.md instead. Stage 8 is implemented only where it costs ₹0 and needs no hosting: security middleware, request logging, CI on GitHub's free runners, and documented limits. Deployment, monitoring services, and authentication remain out of scope until a hosting decision is made.

## 024 — Stage 5b: reviewed labels, coverage-based "no close match", no re-tuning

Labels follow a written reuse-the-main-idea policy (LABEL_REVIEW.md) and are marked `assistant_reviewed_pending_user`, never "human-reviewed", until the user signs off. Keep the cue weight at 0.2 despite a flat dev plateau, so as not to tune to noise or to test results already seen. Detect out-of-catalog topics through cue coverage rather than a score threshold, because dev scores overlap. Results are never hidden, so a wrong notice costs a warning, not a missing answer. Report held-out numbers from before any fix that test results revealed, and label post-fix numbers as no longer held-out. Do not add topic cues for the topics in the new no-match queries until an independent query set exists.

## 025 — Frontend redesign: one visual identity, local fonts, motion that explains

The UI moves from generic teal-and-blur styling to a single "lab notebook" identity: warm paper, ink, and one signal colour, defined as design tokens in `index.css` and redefined for dark mode. Fraunces (headings) and JetBrains Mono (numbers, labels) are bundled from `@fontsource-variable` packages under the SIL Open Font License, so pages make no font requests to third parties and tests stay offline. Code-font ligatures are off, so `<=` is never displayed as `≤` and users see exactly what they typed. Motion serves the reading method: a lens marks clues in a fixed, labeled illustration, a live paste checklist reports which parts of a statement are present (presence checks only, not analysis), the steps rail draws on scroll, and a results jump bar tracks the section being read. Every effect is disabled under `prefers-reduced-motion`. A link-only input is refused with an instruction to paste the text, because AlgoLens never fetches pages. Safety notes were moved behind toggles, not removed.

Scroll-scrubbed effects (added after 025): the hero exits with per-line parallax, "Feel the limit" pins while scroll grows n from 10 to 10⁶ and redraws operation counts against a labeled ~10⁸-per-second rule of thumb (arithmetic on n only, never on user input), and "How it works" focuses the step at the reading line while a pinned scene changes. JS writes one progress variable per frame and CSS derives everything from it, so scrolling back reverses each effect and React does not re-render per frame. Reduced motion shows a still state with no pinning. There is no scroll hijacking: native scrolling, keyboard and screen readers work unchanged.

Background (after 025): the static graph-paper grid was replaced by drifting competitive-programming notation (`backgrounds/notation.ts` on one fixed canvas via `useBackdrop.ts`). Faint tokens such as O(n log n), dp[i][j] and n ≤ 2·10⁵ float upward at different depths with scroll parallax; now and then one is marked in the accent colour, the cursor acts as a lens that brings nearby tokens into focus, and a click on empty space releases a few marked tokens. Tokens use the ink colour at low opacity, so the same drawing suits light and dark themes. The user chose it from seven live candidates (search dots, contours, graph, notation, sorting skyline, warm glow, plain paper); the others were removed. It is decorative only (aria-hidden, no pointer events, never reads user input), stops drawing in hidden tabs, re-reads theme colours on toggle, and draws one still frame under reduced motion.

## 026 — Assistant verification of external data provenance

The user authorizes the assistant to verify external sources and applicable usage terms independently, removing the requirement for per-record human verification in Stage 6. Inspect the actual source page or dataset record and primary license evidence, including any separate terms for underlying third-party content. Check that the record corresponds to the cited source and that the intended reuse is supported by those terms. Public accessibility or a repository license alone does not establish permission for all underlying content.

Keep the existing provenance contract: `source_url`, `source_name`, `license_note`, and `verified_on`. In `license_note`, identify the review as assistant review and record the evidence URLs, dataset version or revision when applicable, license terms, and attribution requirements. `verified_on` is the actual date of inspection. Leave records with unresolved provenance or usage terms out of the catalog and report why; never invent verification evidence or describe assistant review as human verification. Run the strict catalog checker after imports. Schema validation checks metadata structure, not the truth of provenance or legal permission.

This decision changes external-source review responsibility. Existing relevance-label statuses still describe their actual review history; delegating source checks does not make labels user-reviewed.

## 027 — Stage 6 import: licensed Kattis records, paraphrased with attribution

Kattis was chosen because each problem page shows its own license badge. On 2026-11-20 the assistant inspected 16 candidate pages. 14 were imported: 8 CC BY 3.0, 5 CC BY-SA 3.0, 1 CC0. Conveyor Belts (max flow) and Frosting (arithmetic) were verified but left out because their techniques are outside the 25-technique taxonomy. Kattis's site-wide license help page returned 404, so permission rests on each page's badge, which links to the Creative Commons deed.

AlgoLens stores a paraphrased summary and a link, never statement text. Because CC BY and BY-SA require credit where the material is shown, records gain `attribution` and `license_url`; both are required for external records, forbidden for original ones, validated in the backend and browser, and rendered on the match card. BY-SA summaries state they are shared under CC BY-SA 3.0. Titles and authors come from the pages; nothing was guessed.

The new records were labeled against all 42 queries with the existing policy, including the test split; cue rules and the 0.2 weight were not changed. Pre-relabel held-out numbers are reported alongside post-relabel numbers in RETRIEVAL.md. Labels stay `assistant_reviewed_pending_user`.

## 028 — Plural folding in TF-IDF; same-origin API through the Vite proxy

TF-IDF folds simple plurals symmetrically (`analyze()` in `retrievers.py`). The change was chosen on the dev split, where every configuration was equal or better. The held-out split was measured once afterwards: the default (raw + cues) is unchanged; other settings trade slightly higher recall for slightly lower MRR (RETRIEVAL.md, 6b). The earlier note blaming a cue gap for the slipping query was wrong and is corrected there. Cue rules and the 0.2 weight are unchanged.

The browser now calls `/api` on its own origin by default, and Vite's dev and preview servers forward it to the backend (`ALGOLENS_API_TARGET`, default `http://127.0.0.1:8000`; a Node-side setting that never reaches the bundle). A phone on the same Wi-Fi therefore needs only the frontend port (`npm run dev:lan`), while the backend stays bound to 127.0.0.1, reachable only from this PC. Same-origin calls need no CORS. `VITE_API_BASE_URL` remains available to call a backend on another origin directly, which then requires `CORS_ORIGINS`. Browser tests use the proxy path, so they exercise what users run. The same layout suits a future single-host deployment. A favicon matching the lens mark was added.

## 029 — Stage 7: fine-tune the local retriever; label approval delegated to automated review

On 2026-12-06 the user opened Stage 7 and delegated all of the work, including label approval. Gate 1 ("user-reviewed labels") is therefore replaced: labels are approved by automated review under the written relevance policy, with status `automated_review_user_delegated`. They are not human-reviewed and must never be described that way. Because the same process writes the records, the queries and their labels, held-out scores measure agreement with that process, not with an independent judge; reports must say so. A later user spot check would strengthen them.

Scope: fine-tune `all-MiniLM-L6-v2` as a bi-encoder with a contrastive loss (in-batch negatives plus TF-IDF-mined hard negatives with a different main technique). It reuses the existing semantic retriever and cue blend, and it is small enough for CPU inference. Classifiers, cross-encoder reranking and training from scratch stay out of scope.

Data gates: about 300 catalog records and about 150 queries, split into `train` (training only), `dev` (model and epoch selection) and `test` (held out). The test split is frozen by `backend/app/data/test_split.lock.json` before any training, and a test fails if it changes. Existing test queries stay in `test`.

Success margin, stated in advance: on the frozen test split, raw queries, fine-tuned model + cues must beat TF-IDF + cues by at least 0.05 recall@5 **and** at least 0.05 MRR. Otherwise the model is reported and not offered. Either way TF-IDF + cues stays the default.

Training runs on the user's separate NVIDIA PC through an explicit script (`scripts/train_gpu.ps1`); a GPU is allowed for training only. The model returns as a GitHub Release asset whose sha256 is pinned in the repository. It is downloaded only by an explicit setup command and loaded local-only on CPU. Tests and CI never train or download.

Outcome (2026-12-06): the model trained on the GPU PC (best dev epoch 4 of 4, dev raw + cues R@5 0.503, MRR 0.815) was published as release `model-v1` and pinned by sha256 `9d6662ef…88da`. The test split was scored once, afterwards: raw fine-tuned + cues R@5 0.497 and MRR 0.878 against the required 0.375 and 0.652. The margin is met, so `algolens/minilm-ft` is offered as an option through `RETRIEVAL_METHOD=semantic` and `EMBEDDING_MODEL=algolens/minilm-ft`. TF-IDF + cues stays the default. Nothing was retuned after the test scores; a later model needs a new frozen test split or must report these as already-seen results.

## 030 — Free hosting: API on Render, page on Vercel (word match online)

On 2026-12-06 the user asked to host AlgoLens online at ₹0. A Hugging Face Space (one Docker container with the fine-tuned model) was built first (draft PR #12) and dropped: Hugging Face's docs now say Docker and Gradio Spaces require a paid plan to create (PRO, $9/month). Free tiers were checked on their own pages the same day. The user chose:

- **API on Render**, free web service (512 MB RAM, 0.1 CPU; sleeps after 15 idle minutes, about a minute to wake; 750 free hours a month). It runs the backend with Render's native Python from `render.yaml`, with base dependencies only. 512 MB cannot hold PyTorch, so online matching is **word match only**. `/api/v1/health` reports `finetuned_available`, and the app disables the fine-tuned choice with a note where it is false. The fine-tuned model stays available locally. Converting it to ONNX could bring it online later and would be a separate decision.
- **Page on Vercel**, Hobby plan (free, non-commercial). `VITE_API_BASE_URL` points at the Render API. The API allows only the Vercel address through `CORS_ORIGINS`.

Security: the page policy (own files only, no inline scripts, `connect-src` limited to itself and the API origin) is written into `index.html` at build time from `VITE_API_BASE_URL`, because a static host's config cannot read settings. The build refuses non-https API addresses (http only for localhost). `vercel.json` adds no-framing, nosniff and no-referrer headers. The inline theme script moved to `frontend/public/theme-init.js` for this. API responses keep the strict policy.

Defaults: `LLM_PROVIDER=fake`, `RETRIEVAL_METHOD=tfidf` and `OPENBLAS_NUM_THREADS=1`. In a local rehearsal with base dependencies only, the API used about 135 MB of working memory after a search and an analysis. One math thread cut its committed memory from 589 MB to 138 MB. Live Groq calls happen only if the user adds a `GROQ_API_KEY` secret on Render and sets `LLM_PROVIDER=groq`, capped at `GROQ_REQUESTS_PER_MINUTE=5` for the whole server. Render deploys `main` only after CI passes (`autoDeployTrigger: checksPass`). Accounts, settings and the first deploy are done by the user. Authentication, a database, paid monitoring and custom domains stay out of scope. If a free tier changes, the site stops; nothing switches to paid.

