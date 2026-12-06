# Relevance label sign-off worksheet

**Status: prepared for user review; no approvals recorded.**

This worksheet expands every query and its proposed relevant records from the current dataset. Check both whether listed matches are appropriate and whether a relevant catalog record is missing. The complete catalog is [practice_problems.json](../backend/app/data/practice_problems.json).

A match counts when a student could directly reuse the record's main idea on the query. Shared vocabulary alone is insufficient. Related variants may count under the policy in [LABEL_REVIEW.md](LABEL_REVIEW.md). The explanations below are existing assistant review notes, not user approvals.

Review six queries per batch. An explicit approval applies only to those six queries and their proposed match sets. For a correction, identify the query, the record to add or remove, and the reason. Approvals must be recorded only after the user gives them. A request for review is not sign-off.

Queries: 42. Catalog records: 58.

Query snapshot SHA-256: `8a061f5d9df1b6b46c2bdd3fe85eab8abca30dcd4fb734ff767303f5e487f05e`.

Catalog snapshot SHA-256: `95ee15be5a89c178be4172b3bd9c5a7b13ed901fa3e18824dd4052afb17ec365`.

These fingerprints identify the files used to prepare the worksheet. If query text, match sets, or catalog content changes, refresh the affected sections and review those changes before marking them approved. Updating review status alone also changes the file fingerprint; retain the original snapshot reference in the review history.

## Review completion

- [ ] All query match sets explicitly approved by the user.
- [ ] Any corrections documented and checked against the relevance policy.
- [ ] Dataset review statuses and the label-status regression check updated to reflect actual approval.
- [ ] Strict catalog check run; evaluation refreshed if labels or catalog contents changed. Preserve historical reports and distinguish results under revised labels.

## Batch 1

- [ ] User approved this batch.

### capacity_timetables (dev)

- [ ] User approved this query and its match set.

**Query:** A publisher must bind a sequence of manuscript volumes in order across at most seven daily batches. Volumes cannot be split and every daily batch is consecutive. What is the least daily page allowance that suffices?

**Normalized task:** Minimize the maximum sum of at most seven contiguous groups of a positive page-count sequence.

**Proposed matches:**

- **Smallest freight capacity** (`capacity_manifest`); main technique: `binary_search_answer`.
  Given positive ordered weights and a group limit D, minimize capacity so the sequence can be partitioned into at most D contiguous groups, each with sum at most capacity.

- **Balanced workshop shifts** (`split_workload`); main technique: `binary_search_answer`.
  Partition a positive duration array into exactly K nonempty contiguous groups and minimize the maximum group sum, where K does not exceed the array length.

**Existing review note:** Both records optimize the largest contiguous-group load with positive entries; exactly K and at-most K are related under K <= n.

**User decision / corrections:** Pending.

### capacity_music (dev)

- [ ] User approved this query and its match set.

**Query:** An album is divided into ordered tracks with different lengths. Put the tracks onto no more than K discs, preserving order, without breaking tracks. Determine the smallest disc duration that fits the whole album.

**Normalized task:** Minimize capacity for partitioning ordered positive lengths into at most K consecutive groups.

**Proposed matches:**

- **Smallest freight capacity** (`capacity_manifest`); main technique: `binary_search_answer`.
  Given positive ordered weights and a group limit D, minimize capacity so the sequence can be partitioned into at most D contiguous groups, each with sum at most capacity.

- **Balanced workshop shifts** (`split_workload`); main technique: `binary_search_answer`.
  Partition a positive duration array into exactly K nonempty contiguous groups and minimize the maximum group sum, where K does not exceed the array length.

**Existing review note:** Same positive contiguous partition objective as the publisher query; labels concern structure, not vocabulary.

**User decision / corrections:** Pending.

### rainfall_intervals (dev)

- [ ] User approved this query and its match set.

**Query:** A meteorologist stores signed daily rainfall corrections once and receives many questions about their total between two dates inclusive. Corrections are never updated.

**Normalized task:** Answer many inclusive interval sums on a fixed signed numeric sequence.

**Proposed matches:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

**Existing review note:** Static one-dimensional range sums, rather than dynamic interval updates.

**User decision / corrections:** Pending.

### audio_intervals (dev)

- [ ] User approved this query and its match set.

**Query:** A fixed sound recording is represented by signed samples. For each requested consecutive sample slice, return the sum of its samples. There are many requests and the recording stays unchanged.

**Normalized task:** Compute inclusive contiguous-range totals repeatedly on an immutable signed array.

**Proposed matches:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

**Existing review note:** Rephrases the same fixed-array range-sum task without copying the catalog text.

**User decision / corrections:** Pending.

### battery_paths (dev)

- [ ] User approved this query and its match set.

**Query:** A robot travels through directed tunnels with nonnegative energy costs. From its base, find the least total energy needed to reach every chamber.

**Normalized task:** Compute minimum nonnegative weighted directed-graph path costs from one source to all vertices.

**Proposed matches:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

**Existing review note:** Weighted cheapest paths are related; unweighted maze steps and connectivity-only tasks are not primary matches.

**User decision / corrections:** Pending.

### currency_paths (dev)

- [ ] User approved this query and its match set.

**Query:** Each permitted currency conversion carries a nonnegative processing fee independent of amount. Find the minimum accumulated fees along conversions from a starting currency to all currencies.

**Normalized task:** Find single-source shortest total-cost paths in a directed graph with nonnegative edge weights.

**Proposed matches:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

**Existing review note:** Same nonnegative weighted shortest-path task as battery paths, in a different narrative.

**User decision / corrections:** Pending.

## Batch 2

- [ ] User approved this batch.

### signed_balance (dev)

- [ ] User approved this query and its match set.

**Query:** For a list of signed gains and losses, count every consecutive block with net change exactly zero, including overlapping blocks.

**Normalized task:** Count nonempty zero-sum contiguous subarrays of a signed array.

**Proposed matches:**

- **Count balanced ledger fragments** (`zero_sum_segments`); main technique: `frequency_counting`.
  Count the number of nonempty contiguous subarrays with sum zero in a signed integer array.

**Existing review note:** An array total appears, but the goal is counting zero-sum intervals rather than answering supplied range requests.

**User decision / corrections:** Pending.

### room_choices (dev)

- [ ] User approved this query and its match set.

**Query:** A studio has one room and receives start/end reservations. It can reject requests. Find the largest number it can accept without overlapping interiors.

**Normalized task:** Choose as many pairwise nonoverlapping half-open time intervals as possible.

**Proposed matches:**

- **Largest meeting selection** (`meeting_schedule`); main technique: `sorting_intervals`.
  Select a maximum cardinality subset of half-open intervals with no overlapping interiors.

**Existing review note:** Reservation vocabulary overlaps occupancy counting, but here a maximum subset is selected.

**User decision / corrections:** Pending.

### rising_noncontiguous (dev)

- [ ] User approved this query and its match set.

**Query:** From measurements written in their original order, delete any number so that what remains strictly increases. Maximize how many are kept.

**Normalized task:** Find a longest strictly increasing subsequence, permitting gaps between selected positions.

**Proposed matches:**

- **Longest rising readings** (`rising_readings`); main technique: `longest_increasing_subsequence`.
  Find the maximum length strictly increasing subsequence of a numeric sequence; chosen positions need not be contiguous.

- **Longest nesting chain** (`envelope_chain`); main technique: `longest_increasing_subsequence`.
  Find a longest chain of two-dimensional pairs with both coordinates strictly increasing; equal coordinates cannot nest.

**Existing review note:** Rising readings is direct; envelope nesting is a structurally related extension with an extra coordinate, a subjective broader relevance judgment.

**User decision / corrections:** Pending.

### prerequisites (dev)

- [ ] User approved this query and its match set.

**Query:** Some manufacturing steps require other steps first. List all steps in a valid execution order, or say that circular requirements make this impossible.

**Normalized task:** Find a vertex order respecting directed prerequisite edges, or detect a cycle.

**Proposed matches:**

- **Valid build order** (`build_order`); main technique: `topological_sorting`.
  Given a directed prerequisite graph, produce a vertex ordering respecting every edge or report that no such ordering exists.

- **Minimum parallel semesters** (`course_layers`); main technique: `topological_sorting`.
  Given directed prerequisite edges and unit-duration vertices executable in parallel, minimize completion layers with prerequisites strictly earlier; detect cycles.

**Existing review note:** Both use dependency ordering and cycle detection; layer minimization is a related extension.

**User decision / corrections:** Pending.

### one_use_equipment (dev)

- [ ] User approved this query and its match set.

**Query:** A diver has a weight allowance and indivisible tools with weights and usefulness scores. Each tool exists once. Maximize usefulness within the weight allowance.

**Normalized task:** Choose each weighted, valued item at most once to maximize total value under a capacity cap.

**Proposed matches:**

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

**Existing review note:** One-use optimization differs from unlimited coin combination counting.

**User decision / corrections:** Pending.

### batch_changes (dev)

- [ ] User approved this query and its match set.

**Query:** A lighting controller receives many commands adding brightness to every lamp in an index interval. Report all final brightness values only after the commands finish.

**Normalized task:** Apply offline additive interval updates and output final values at all positions.

**Proposed matches:**

- **Batch irrigation increments** (`field_increments`); main technique: `difference_array`.
  Apply many additive interval updates to an initially zero array and report the complete array only after all updates; no intermediate queries occur.

- **Route occupancy** (`seat_reservations`); main technique: `difference_array`.
  Given half-open integer intervals, count how many intervals cover each adjacent-position segment after processing all intervals.

**Existing review note:** Direct interval increments plus the related interval occupancy accumulation pattern.

**User decision / corrections:** Pending.

## Batch 3

- [ ] User approved this batch.

### stateful_choices (dev)

- [ ] User approved this query and its match set.

**Query:** I want practice problems where the best total, or the number of ways, is built up step by step because every choice depends on the choices made before it, over positions, strings, item sets, intervals or grids.

**Normalized task:** Practice tasks answered by combining optimal or counted results of smaller prefixes, subsets or subproblems.

**Proposed matches:**

- **Cheapest stair ascent** (`stair_cost`); main technique: `dynamic_programming`.
  Find a minimum cost path through ordered positions when each move advances one or two positions and each visited position contributes its given cost.

- **Fewest text edits** (`edit_sequence`); main technique: `dynamic_programming`.
  Compute the minimum number of unit-cost insertions, deletions, and substitutions transforming one finite character sequence into another.

- **Best activity calendar** (`vacation_choices`); main technique: `dynamic_programming`.
  Select one state per day from three reward options, forbid equal states on adjacent days, and maximize the total reward.

- **Best one-way grid walk** (`grid_rewards`); main technique: `dynamic_programming`.
  Find a maximum weight path across a numeric matrix from top-left to bottom-right using only right and down steps, including endpoint values.

- **Most profitable bookings** (`paid_bookings`); main technique: `dynamic_programming`.
  Select pairwise nonoverlapping half-open intervals, each with a nonnegative value, maximizing the total value of the selected intervals.

- **Shared melody** (`shared_melody`); main technique: `dynamic_programming`.
  Compute the length of the longest common subsequence of two sequences; matched positions need not be contiguous.

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Unordered fare payments** (`coin_combinations`); main technique: `knapsack`.
  Count multisets of positive coin denominations whose weighted sum equals a target, with unlimited copies of each denomination and order ignored.

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

**Existing review note:** Broad practice request; relevant set is every record whose main technique is dynamic programming or knapsack (recall denominator 9). Rewritten 2026-11-14 so it no longer lists the records it should find.

**User decision / corrections:** Pending.

### circle_geometry (dev)

- [ ] User approved this query and its match set.

**Query:** Find the radius of the smallest circle enclosing all points in a two-dimensional plane, with real-valued coordinates.

**Normalized task:** Compute a minimum enclosing circle for arbitrary planar points.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** No computational-geometry record is present. Textual neighbors must not be treated as known algorithmic matches.

**User decision / corrections:** Pending.

### mixing_desk_levels (test)

- [ ] User approved this query and its match set.

**Query:** A mixing desk has a row of channel levels. Engineers repeatedly either set one channel to a new level or ask for the combined level across a block of adjacent channels.

**Normalized task:** Support single-position assignments interleaved with contiguous range-sum queries on an array.

**Proposed matches:**

- **Live sensor adjustments** (`sensor_adjustments`); main technique: `fenwick_tree`.
  Maintain a signed array under single-position assignments interleaved with inclusive contiguous range-sum queries; answer each query against the current values.

- **Scoreboard bonuses** (`scoreboard_bonuses`); main technique: `fenwick_tree`.
  Support point additions to an array interleaved with prefix-sum queries over the current values.

**Existing review note:** Range sums with interleaved point changes; the static prefix-sum record is a deliberate near miss.

**User decision / corrections:** Pending.

### frozen_price_totals (test)

- [ ] User approved this query and its match set.

**Query:** Yesterday's closing prices are final and will not change. Analysts send many requests, each asking for the sum of prices from one position to another inclusive.

**Normalized task:** Answer many inclusive range-sum queries on an array that is never modified.

**Proposed matches:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

**Existing review note:** Static range sums; the point-update record is a deliberate near miss.

**User decision / corrections:** Pending.

### archive_page_sums (test)

- [ ] User approved this query and its match set.

**Query:** An archive stores word counts per page, fixed forever. Researchers repeatedly ask how many words appear from page a to page b, both included.

**Normalized task:** Repeated inclusive interval totals over an immutable count array.

**Proposed matches:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

**Existing review note:** Same static range-sum task as frozen prices with another story.

**User decision / corrections:** Pending.

### cheapest_day_lookup (test)

- [ ] User approved this query and its match set.

**Query:** Ticket prices for every day of a season are published and never revised. For many date ranges, report the cheapest price within that range.

**Normalized task:** Answer many range-minimum queries on a fixed array.

**Proposed matches:**

- **Coldest stretch lookups** (`lowest_reading_queries`); main technique: `sparse_table`.
  Given an immutable numeric array, answer many inclusive contiguous range-minimum queries.

- **Tallest wave lookups** (`tallest_wave_lookup`); main technique: `sparse_table`.
  For a list of measurements that is never edited, report the largest value inside each of many requested windows between two positions, both included.

**Existing review note:** Minimum, not sum, over static ranges.

**User decision / corrections:** Pending.

## Batch 4

- [ ] User approved this batch.

### lecture_fees (test)

- [ ] User approved this query and its match set.

**Query:** A lecturer is offered talks, each with a start, an end and a payment. Talks cannot overlap. Which set of talks earns the most money in total?

**Normalized task:** Maximize total value of pairwise nonoverlapping weighted intervals.

**Proposed matches:**

- **Most profitable bookings** (`paid_bookings`); main technique: `dynamic_programming`.
  Select pairwise nonoverlapping half-open intervals, each with a nonnegative value, maximizing the total value of the selected intervals.

**Existing review note:** Weighted selection; the unweighted maximum-count interval record is a deliberate near miss.

**User decision / corrections:** Pending.

### lake_regions (test)

- [ ] User approved this query and its match set.

**Query:** An aerial photo is split into a grid of water and dry pixels. Neighbouring water pixels up, down, left or right form one lake. How many lakes are there?

**Normalized task:** Count four-directionally connected regions of marked grid cells.

**Proposed matches:**

- **Counting islands** (`island_count`); main technique: `flood_fill`.
  Count connected components of marked cells in a grid under four-directional adjacency.

- **Paint bucket** (`paint_bucket`); main technique: `flood_fill`.
  Recolour the connected region of equal-valued grid cells containing a start cell under four-directional adjacency.

**Existing review note:** Grid connected components; unit-step grid shortest path is related vocabulary only.

**User decision / corrections:** Pending.

### token_corridors (test)

- [ ] User approved this query and its match set.

**Query:** In a one-way metro network some transfers are free and the rest cost a single ticket. Find the minimum number of tickets from the start station to the goal.

**Normalized task:** Shortest path in a directed graph whose edge weights are only zero or one.

**Proposed matches:**

- **Free and paid corridors** (`free_and_paid_links`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two vertices of a directed graph where every edge weight is either zero or one.

- **Wall breaker** (`wall_breaker`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two grid cells where entering an open cell costs zero and entering a blocked cell costs one.

**Existing review note:** General nonnegative-weight records would also be correct but are not the targeted specialization.

**User decision / corrections:** Pending.

### rebate_loop (test)

- [ ] User approved this query and its match set.

**Query:** Currency trades may cost or earn money, so some edges have negative values. From a home currency find the cheapest total to each currency, or detect a trading loop with unbounded gain.

**Normalized task:** Single-source shortest paths with possibly negative directed edge weights and negative-cycle detection.

**Proposed matches:**

- **Routes with rebates** (`rebate_routes`); main technique: `bellman_ford`.
  Compute single-source minimum path costs in a directed graph whose edge weights may be negative, or report a reachable negative-weight cycle.

- **Arbitrage alarm** (`arbitrage_alarm`); main technique: `bellman_ford`.
  Decide whether a directed graph with possibly negative edge weights contains a negative-weight cycle.

**Existing review note:** Negative weights rule out the nonnegative shortest-path records.

**User decision / corrections:** Pending.

### pipeline_layout (test)

- [ ] User approved this query and its match set.

**Query:** Every pair of oil wells can be joined by a pipe of known cost. Pick pipes so all wells are connected through the network while spending as little as possible.

**Normalized task:** Minimum total weight set of edges connecting all vertices of a weighted undirected graph.

**Proposed matches:**

- **Cheapest cable network** (`cable_network`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with minimum total edge weight.

- **Gentlest longest cable** (`bottleneck_cables`); main technique: `minimum_spanning_tree`.
  Connect all vertices of a weighted undirected graph while minimizing the maximum chosen edge weight.

**Existing review note:** Connect everything cheaply, not shortest paths from a source.

**User decision / corrections:** Pending.

### unique_streak (test)

- [ ] User approved this query and its match set.

**Query:** Read a password string and report the length of its longest consecutive piece where every character is different.

**Normalized task:** Longest contiguous substring with all distinct characters.

**Proposed matches:**

- **Longest fresh run** (`fresh_letters`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing no repeated character.

- **Shortest complete badge run** (`distinct_badges`); main technique: `sliding_window`.
  Find a minimum length contiguous sequence segment containing at least one occurrence of each required symbol; irrelevant and repeated symbols are allowed.

**Existing review note:** Sliding window over characters.

**User decision / corrections:** Pending.

## Batch 5

- [ ] User approved this batch.

### pair_to_target (test)

- [ ] User approved this query and its match set.

**Query:** A list of coupon values arrives unsorted. Find any two different coupons whose values add up to exactly the target amount.

**Normalized task:** Find two distinct indices in an unsorted array with values summing to a target.

**Proposed matches:**

- **Two receipts that match** (`matching_receipts`); main technique: `hash_map`.
  Given an unsorted integer array and a target, find two distinct positions whose values sum exactly to the target.

- **Pairs with a set price gap** (`price_gap_pairs`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values differ by exactly a given amount.

**Existing review note:** The sorted maximum-pair-under-limit record is a deliberate near miss.

**User decision / corrections:** Pending.

### common_genes (test)

- [ ] User approved this query and its match set.

**Query:** Two gene sequences are given as strings. Find how long the longest sequence of symbols is that appears in both, in order but possibly with gaps.

**Normalized task:** Longest common subsequence length of two strings.

**Proposed matches:**

- **Shared melody** (`shared_melody`); main technique: `dynamic_programming`.
  Compute the length of the longest common subsequence of two sequences; matched positions need not be contiguous.

- **Fewest text edits** (`edit_sequence`); main technique: `dynamic_programming`.
  Compute the minimum number of unit-cost insertions, deletions, and substitutions transforming one finite character sequence into another.

**Existing review note:** Edit distance is a closely related two-string DP; subjective broader relevance judgment.

**User decision / corrections:** Pending.

### exact_parcel (test)

- [ ] User approved this query and its match set.

**Query:** A courier holds parcels of known weights and must load some of them, each once, to reach an exact total weight. Is it possible?

**Normalized task:** Decide if a subset of positive integers sums exactly to a target, each used once.

**Proposed matches:**

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

**Existing review note:** 0/1 capacity optimization is a related single-use item DP.

**User decision / corrections:** Pending.

### bird_feeders (test)

- [ ] User approved this query and its match set.

**Query:** Feeders can be hung at given positions along a fence. Hang K of them so that the two closest feeders are as far apart as possible.

**Normalized task:** Maximize the minimum pairwise distance when choosing K points on a line.

**Proposed matches:**

- **Spread-out towers** (`spread_out_towers`); main technique: `binary_search_answer`.
  Choose K positions from given points on a line maximizing the minimum distance between any two chosen positions.

**Existing review note:** Maximize-the-minimum answer search.

**User decision / corrections:** Pending.

### org_chart_manager (test)

- [ ] User approved this query and its match set.

**Query:** A company hierarchy is a tree under the CEO. For many pairs of employees, report the lowest-ranked manager who oversees both.

**Normalized task:** Lowest common ancestor queries in a rooted tree.

**Proposed matches:**

- **Closest shared ancestor** (`family_meeting_point`); main technique: `binary_lifting`.
  Answer many lowest common ancestor queries for pairs of vertices in a rooted tree.

- **Climbing the family line** (`kth_ancestor_lookup`); main technique: `binary_lifting`.
  Answer many k-th ancestor queries in a rooted tree, reporting none when the depth is smaller than k.

**Existing review note:** Tree path queries rather than whole-subtree aggregation.

**User decision / corrections:** Pending.

### rival_dorms (test)

- [ ] User approved this query and its match set.

**Query:** Some students dislike each other. Can all students be put into two dormitories so that no two who dislike each other share a dormitory?

**Normalized task:** Check whether a conflict graph can be two-colored.

**Proposed matches:**

- **Two rival teams** (`two_team_split`); main technique: `bfs`.
  Decide whether an undirected graph is bipartite, two-coloring vertices so no edge joins equal colors.

**Existing review note:** Bipartiteness test.

**User decision / corrections:** Pending.

## Batch 6

- [ ] User approved this batch.

### dungeon_moves (test)

- [ ] User approved this query and its match set.

**Query:** A hero walks in a dungeon grid with walls, moving one square up, down, left or right per turn. What is the minimum number of turns to reach the treasure?

**Normalized task:** Unit-cost shortest path between two cells in an obstacle grid.

**Proposed matches:**

- **Fewest maze moves** (`maze_steps`); main technique: `bfs`.
  Find the shortest path length between two cells of a grid with obstacles and four unit-cost movement directions.

**Existing review note:** Grid BFS; counting regions is a related grid vocabulary near miss.

**User decision / corrections:** Pending.

### taller_ahead (test)

- [ ] User approved this query and its match set.

**Query:** People stand in a queue with given heights. For each person, how many places ahead is the first person who is strictly taller?

**Normalized task:** For every position find the distance to the next strictly greater value to its right.

**Proposed matches:**

- **Wait for a warmer reading** (`next_warmer`); main technique: `monotonic_stack`.
  For each sequence position, find the nearest later position with a strictly greater value and report the index distance.

**Existing review note:** Next greater element.

**User decision / corrections:** Pending.

### merging_clubs (test)

- [ ] User approved this query and its match set.

**Query:** Clubs start separate. Each announcement merges two clubs' memberships. After every announcement, report how many separate groups remain.

**Normalized task:** Track connected component count under union operations.

**Proposed matches:**

- **Online friendship groups** (`friend_components`); main technique: `disjoint_set_union`.
  Maintain the number of connected components of an undirected graph under edge insertions only, starting with isolated vertices.

- **Redundant cable count** (`road_redundancy`); main technique: `disjoint_set_union`.
  For each inserted undirected edge, determine whether its endpoints were in the same connected component before insertion; count redundant edges.

**Existing review note:** Incremental connectivity; redundant-edge detection uses the same structure.

**User decision / corrections:** Pending.

### fuel_planning (test)

- [ ] User approved this query and its match set.

**Query:** A truck crosses a desert road with fuel depots at known kilometre marks and can drive a fixed distance on a full tank. Minimize the number of refuelling stops.

**Normalized task:** Minimum refills to travel along a line with a fixed range per full tank and given stop positions.

**Proposed matches:**

- **Fewest supply stops** (`station_refills`); main technique: `greedy`.
  Given a destination, ordered station positions, and fixed travel range per full tank, minimize full-refill stops along the line.

**Existing review note:** Greedy refuelling.

**User decision / corrections:** Pending.

### payroll_subtrees (test)

- [ ] User approved this query and its match set.

**Query:** In a management tree each employee has a salary. For every manager, compute the total salary of themselves and everyone below them.

**Normalized task:** Subtree value sums for every vertex of a rooted tree.

**Proposed matches:**

- **Department team totals** (`subtree_totals`); main technique: `tree_traversal`.
  For every vertex of a rooted tree with signed vertex values, calculate the sum of all values in its subtree.

**Existing review note:** Subtree aggregation.

**User decision / corrections:** Pending.

### polygon_area (test)

- [ ] User approved this query and its match set.

**Query:** A plot of land is given as the corner points of a simple polygon in order. Compute its area exactly.

**Normalized task:** Compute the area of a simple polygon from its ordered vertices.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** No computational-geometry record exists; returned neighbors are failure evidence.

**User decision / corrections:** Pending.

## Batch 7

- [ ] User approved this batch.

### pattern_occurrences (test)

- [ ] User approved this query and its match set.

**Query:** A long DNA string and a short motif are given. Report every position where the motif occurs, including overlapping occurrences.

**Normalized task:** Find all occurrence positions of a pattern string inside a text string, overlaps included.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**User decision / corrections:** Pending.

### prime_census (test)

- [ ] User approved this query and its match set.

**Query:** Count how many prime numbers are at most N, for N up to ten million.

**Normalized task:** Count primes not exceeding N.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**User decision / corrections:** Pending.

### rabbit_generations (test)

- [ ] User approved this query and its match set.

**Query:** Rabbit pairs follow the rule that each month's count is the sum of the previous two months. Give the count after N months modulo a prime, where N can be up to ten to the eighteenth.

**Normalized task:** Compute the N-th term of a linear recurrence modulo a prime for very large N.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**User decision / corrections:** Pending.

### stone_game_winner (test)

- [ ] User approved this query and its match set.

**Query:** Two players alternately remove any positive number of stones from one of several piles; whoever cannot move loses. Decide who wins with perfect play.

**Normalized task:** Determine the winner of an impartial multi-pile removal game under optimal play.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**User decision / corrections:** Pending.

### pipe_throughput (test)

- [ ] User approved this query and its match set.

**Query:** Water flows from a reservoir to a city through pipes with capacity limits per hour. What is the most water per hour that can reach the city?

**Normalized task:** Compute the maximum flow from a source to a sink in a capacitated directed network.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**User decision / corrections:** Pending.

### fence_wrap (test)

- [ ] User approved this query and its match set.

**Query:** Trees stand at given points in a field. Find the shortest fence enclosing all of them.

**Normalized task:** Compute the perimeter of the convex hull of a planar point set.

**Proposed matches:**

No relevant record in the current catalog.

**Existing review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**User decision / corrections:** Pending.
