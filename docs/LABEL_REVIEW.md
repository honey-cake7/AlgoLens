# Relevance label review

**Status: approved by automated review on 2026-12-06 at the user's request (decision 029); not human-reviewed.** Every query in `backend/app/data/retrieval_queries.json` has `label_status: automated_review_user_delegated`. On the same day the catalog grew to 301 records and the query set to 150 (70 train, 25 dev, 55 test). Every new record was checked against all queries, and every new query was labelled against all records. Earlier history: reviewed for consistency on 2026-11-14 (58 records) and 2026-11-20 (14 Kattis records). The user delegated approval instead of signing off personally, so do not describe the benchmark as human-labeled. Because the same process wrote many records, queries and labels, held-out scores measure agreement with that process.

## Policy used

A catalog record is **relevant** to a query when a student who solved the record would **directly reuse its main idea** on the query.

- Variants that keep the same core method count. Examples: range maximum vs. range minimum with a sparse table; bottleneck vs. total-cost spanning tree; subset-sum feasibility vs. 0/1 value knapsack.
- **Hard negatives are not relevant**, even though they share a topic. These are near misses that need a different method. Examples: a static array vs. one with updates; weighted vs. unweighted interval selection; sorted vs. unsorted pair search; a general nonnegative-weight graph vs. the 0/1-weight special case.
- A method that merely *also works* is not counted when the query targets something simpler or different. For example, Bellman–Ford also solves nonnegative shortest paths, but those queries target Dijkstra.

## Changes made

| Query | Split | Change | Reason |
|---|---|---|---|
| `stateful_choices` | dev | Query **rewritten**; relevant set 6 → 9 records (every record whose main technique is dynamic programming or knapsack) | The old text listed the six records it was meant to find, which inflated scores. |
| `battery_paths`, `rising_noncontiguous`, `one_use_equipment` | dev | Category → `same_algorithm_different_story` | The old category names did not describe the queries. Categories are descriptive only and do not change metrics. |
| `one_use_equipment` | dev | + `exact_weight_check` | Same single-use item DP. Matches the existing `exact_parcel` → `rucksack_value` judgment. |
| `unique_streak` | test | + `distinct_badges` | Same character-count sliding window. This *lowers* the measured recall, so it is not a self-serving change. |
| `mixing_desk_levels` | test | + `scoreboard_bonuses` (new) | Fenwick point updates with range/prefix sums. |
| `cheapest_day_lookup` | test | + `tallest_wave_lookup` (new) | Same static range query (max vs. min). |
| `lake_regions` | test | + `paint_bucket` (new) | Counting regions is repeated flood fill. |
| `token_corridors` | test | + `wall_breaker` (new) | Zero/one edge-weight shortest path. |
| `rebate_loop` | test | + `arbitrage_alarm` (new) | Negative-cycle detection. |
| `pipeline_layout` | test | + `bottleneck_cables` (new) | Same spanning-tree method. |
| `pair_to_target` | test | + `price_gap_pairs` (new) | Hash-map complement lookup. |
| `org_chart_manager` | test | + `kth_ancestor_lookup` (new) | Binary-lifting ancestor jumps. |
| 6 new queries | test | Added with no relevant records | Out-of-catalog topics (string matching, primes, huge-N recurrence, impartial games, max flow, convex hull) for the "no close match" notice. Written before that rule existed. |
| `battery_paths`, `currency_paths` | dev | + `kattis_shortestpath1`, `kattis_getshorty` (Stage 6) | Nonnegative single-source shortest paths; Get Shorty is the multiplicative variant of the same method. Not added to `token_corridors` (0/1 weights target a simpler method). |
| `rising_noncontiguous` | dev | + `kattis_longincsubseq` (Stage 6) | Same longest increasing subsequence. |
| `one_use_equipment`, `stateful_choices` | dev | + `kattis_knapsack`; `stateful_choices` also + `kattis_pebblesolitaire` (Stage 6) | 0/1 knapsack; `stateful_choices` keeps its rule (every DP or knapsack record), now 11 records. |
| `rebate_loop` | test | + `kattis_shortestpath3` (Stage 6) | Negative weights with negative-cycle detection. |
| `pipeline_layout` | test | + `kattis_minspantree`, `kattis_lostmap` (Stage 6) | Spanning-tree method; Lost Map (tree from a distance matrix) is the most subjective call. |
| `merging_clubs`, `mixing_desk_levels`, `exact_parcel`, `lake_regions`, `dungeon_moves` | test | + `kattis_unionfind`, `kattis_fenwick`, `kattis_knapsack`, `kattis_countingstars`, `kattis_grid` (Stage 6) | Same main idea. Fenwick not added to static or offline range-sum queries (hard negatives); `kattis_bank` and `kattis_kastenlauf` matched no query. |
| `rainfall_intervals`, `audio_intervals` (dev); `frozen_price_totals`, `archive_page_sums` (test) | dev/test | + `rectangle_totals` (2026-12-06 approval) | 2D prefix sums reuse the same cumulative-sum idea, so they count as a variant under the policy. Adds a relevant record, which *lowers* measured recall. |

The cue weight was **not** changed after relabeling. The dev sweep is flat between 0.15 and 0.4 (within 0.02), and re-tuning on 14 queries would chase noise. See RETRIEVAL.md.

## Optional human spot check

The user delegated approval (decision 029), so no sign-off is required. [The review worksheet](LABEL_REVIEW_WORKSHEET.md) records the decision for every query. A human spot check would still make the benchmark stronger. Reading the most subjective calls is enough: `envelope_chain` for `rising_noncontiguous`, `kattis_lostmap` for `pipeline_layout`, `kattis_getshorty` for the shortest-path queries, and the new `rectangle_totals` links. To change a label, edit the JSON, run `python -m app.retrieval.catalog_check --strict`, and record the change in the table above. Never edit test-split labels after the Stage 7 test lock without recording it as a lock change.
