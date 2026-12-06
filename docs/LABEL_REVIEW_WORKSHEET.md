# Relevance label review worksheet

**Status: approved by automated review on 2026-12-06 at the user's request (decision 029). Not human-reviewed.**

This worksheet lists every query and its relevant records from the current dataset. A match counts when a student who solved the record could directly reuse its main idea on the query; shared vocabulary alone is not enough. The policy is in [LABEL_REVIEW.md](LABEL_REVIEW.md) and the full catalog in [practice_problems.json](../backend/app/data/practice_problems.json).

Each query was checked in both directions: that every listed record fits the policy, and that no other catalog record should be listed. Because the same automated process wrote many of these records, queries and labels, a later human spot check would make the benchmark stronger.

Queries: 150. Catalog records: 301.

Query snapshot SHA-256 (after review): `e71f8af464bb0958cc751862c2d8fd41a0ad90ade81bd870b74087b2dd0c1ad9`.

Catalog snapshot SHA-256: `f450437426babd3b6e9789e1ad352426a8254751f4073be32dd88e7a56debc6f`.

## Review completion

- [x] All query match sets approved by automated review (user-delegated).
- [x] Corrections documented and checked against the relevance policy (4 queries, below).
- [x] Dataset review statuses and the label-status regression check updated.
- [x] Strict catalog check run.

## Batch 1

### capacity_timetables (dev)

**Query:** A publisher must bind a sequence of manuscript volumes in order across at most seven daily batches. Volumes cannot be split and every daily batch is consecutive. What is the least daily page allowance that suffices?

**Normalized task:** Minimize the maximum sum of at most seven contiguous groups of a positive page-count sequence.

**Relevant records:**

- **Smallest freight capacity** (`capacity_manifest`); main technique: `binary_search_answer`.
  Given positive ordered weights and a group limit D, minimize capacity so the sequence can be partitioned into at most D contiguous groups, each with sum at most capacity.

- **Balanced workshop shifts** (`split_workload`); main technique: `binary_search_answer`.
  Partition a positive duration array into exactly K nonempty contiguous groups and minimize the maximum group sum, where K does not exceed the array length.

- **Board painters** (`board_painters`); main technique: `binary_search_answer`.
  Split an ordered positive array into at most K contiguous parts minimizing the maximum part sum.

**Review note:** Both records optimize the largest contiguous-group load with positive entries; exactly K and at-most K are related under K <= n. 2026-12-06 catalog expansion (automated review): + board_painters.

**Decision (automated review, 2026-12-06):** Approved as listed.

### capacity_music (dev)

**Query:** An album is divided into ordered tracks with different lengths. Put the tracks onto no more than K discs, preserving order, without breaking tracks. Determine the smallest disc duration that fits the whole album.

**Normalized task:** Minimize capacity for partitioning ordered positive lengths into at most K consecutive groups.

**Relevant records:**

- **Smallest freight capacity** (`capacity_manifest`); main technique: `binary_search_answer`.
  Given positive ordered weights and a group limit D, minimize capacity so the sequence can be partitioned into at most D contiguous groups, each with sum at most capacity.

- **Balanced workshop shifts** (`split_workload`); main technique: `binary_search_answer`.
  Partition a positive duration array into exactly K nonempty contiguous groups and minimize the maximum group sum, where K does not exceed the array length.

- **Board painters** (`board_painters`); main technique: `binary_search_answer`.
  Split an ordered positive array into at most K contiguous parts minimizing the maximum part sum.

**Review note:** Same positive contiguous partition objective as the publisher query; labels concern structure, not vocabulary. 2026-12-06 catalog expansion (automated review): + board_painters.

**Decision (automated review, 2026-12-06):** Approved as listed.

### rainfall_intervals (dev)

**Query:** A meteorologist stores signed daily rainfall corrections once and receives many questions about their total between two dates inclusive. Corrections are never updated.

**Normalized task:** Answer many inclusive interval sums on a fixed signed numeric sequence.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** Static one-dimensional range sums, rather than dynamic interval updates. 2026-12-06: + rectangle_totals (2D prefix sums reuse the same cumulative-sum idea). 2026-12-06 catalog expansion (automated review): + xor_span_queries, vowel_window_counts, average_rating_ranges, box_totals_3d.

**Decision (automated review, 2026-12-06):** Approved with correction: added `rectangle_totals`, because 2D prefix sums reuse the same cumulative-sum idea. This lowers measured recall.

### audio_intervals (dev)

**Query:** A fixed sound recording is represented by signed samples. For each requested consecutive sample slice, return the sum of its samples. There are many requests and the recording stays unchanged.

**Normalized task:** Compute inclusive contiguous-range totals repeatedly on an immutable signed array.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** Rephrases the same fixed-array range-sum task without copying the catalog text. 2026-12-06: + rectangle_totals (2D prefix sums reuse the same cumulative-sum idea). 2026-12-06 catalog expansion (automated review): + xor_span_queries, vowel_window_counts, average_rating_ranges, box_totals_3d.

**Decision (automated review, 2026-12-06):** Approved with correction: added `rectangle_totals`, because 2D prefix sums reuse the same cumulative-sum idea. This lowers measured recall.

### battery_paths (dev)

**Query:** A robot travels through directed tunnels with nonnegative energy costs. From its base, find the least total energy needed to reach every chamber.

**Normalized task:** Compute minimum nonnegative weighted directed-graph path costs from one source to all vertices.

**Relevant records:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

- **Single source shortest path, non-negative weights** (`kattis_shortestpath1`); main technique: `dijkstra`.
  Given a directed graph with non-negative integer edge weights and a source vertex, answer many queries for the minimum total weight path from the source to a target vertex, or report it unreachable.

- **Get Shorty** (`kattis_getshorty`); main technique: `dijkstra`.
  Given an undirected graph whose edges carry multiplicative factors in [0, 1], find the path from the first to the last vertex that maximizes the product of edge factors.

- **Nearest hospital** (`nearest_hospital`); main technique: `dijkstra`.
  Given an undirected graph with nonnegative edge weights and a set of source vertices, compute for every vertex the minimum path weight from any source.

- **Refuelling road trip** (`cheapest_refuel_trip`); main technique: `dijkstra`.
  Find a minimum-cost path in a state graph whose states are (vertex, fuel level) with nonnegative transition costs for buying one unit or traversing an edge, from a start state to any state at the target vertex.

- **Least effort hike** (`least_effort_hike`); main technique: `dijkstra`.
  On a grid with nonnegative cell entry costs and four-directional moves, find the minimum total cost path between two corner cells.

- **Counting fastest routes** (`count_fastest_routes`); main technique: `dijkstra`.
  In a directed graph with positive edge weights, compute the minimum path weight from a source to a target and the number of distinct minimum-weight paths modulo a given modulus.

- **One discount coupon** (`half_price_coupon`); main technique: `dijkstra`.
  In a directed graph with nonnegative weights, find a minimum-cost path from source to target where the weight of at most one chosen edge is halved, rounding down.

**Review note:** Weighted cheapest paths are related; unweighted maze steps and connectivity-only tasks are not primary matches. 2026-12-06 catalog expansion (automated review): + nearest_hospital, cheapest_refuel_trip, least_effort_hike, count_fastest_routes, half_price_coupon.

**Decision (automated review, 2026-12-06):** Approved as listed.

### currency_paths (dev)

**Query:** Each permitted currency conversion carries a nonnegative processing fee independent of amount. Find the minimum accumulated fees along conversions from a starting currency to all currencies.

**Normalized task:** Find single-source shortest total-cost paths in a directed graph with nonnegative edge weights.

**Relevant records:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

- **Single source shortest path, non-negative weights** (`kattis_shortestpath1`); main technique: `dijkstra`.
  Given a directed graph with non-negative integer edge weights and a source vertex, answer many queries for the minimum total weight path from the source to a target vertex, or report it unreachable.

- **Get Shorty** (`kattis_getshorty`); main technique: `dijkstra`.
  Given an undirected graph whose edges carry multiplicative factors in [0, 1], find the path from the first to the last vertex that maximizes the product of edge factors.

- **Nearest hospital** (`nearest_hospital`); main technique: `dijkstra`.
  Given an undirected graph with nonnegative edge weights and a set of source vertices, compute for every vertex the minimum path weight from any source.

- **Refuelling road trip** (`cheapest_refuel_trip`); main technique: `dijkstra`.
  Find a minimum-cost path in a state graph whose states are (vertex, fuel level) with nonnegative transition costs for buying one unit or traversing an edge, from a start state to any state at the target vertex.

- **Least effort hike** (`least_effort_hike`); main technique: `dijkstra`.
  On a grid with nonnegative cell entry costs and four-directional moves, find the minimum total cost path between two corner cells.

- **Counting fastest routes** (`count_fastest_routes`); main technique: `dijkstra`.
  In a directed graph with positive edge weights, compute the minimum path weight from a source to a target and the number of distinct minimum-weight paths modulo a given modulus.

- **One discount coupon** (`half_price_coupon`); main technique: `dijkstra`.
  In a directed graph with nonnegative weights, find a minimum-cost path from source to target where the weight of at most one chosen edge is halved, rounding down.

**Review note:** Same nonnegative weighted shortest-path task as battery paths, in a different narrative. 2026-12-06 catalog expansion (automated review): + nearest_hospital, cheapest_refuel_trip, least_effort_hike, count_fastest_routes, half_price_coupon.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 2

### signed_balance (dev)

**Query:** For a list of signed gains and losses, count every consecutive block with net change exactly zero, including overlapping blocks.

**Normalized task:** Count nonempty zero-sum contiguous subarrays of a signed array.

**Relevant records:**

- **Count balanced ledger fragments** (`zero_sum_segments`); main technique: `frequency_counting`.
  Count the number of nonempty contiguous subarrays with sum zero in a signed integer array.

- **Exact total segments** (`sum_k_segments`); main technique: `frequency_counting`.
  Count nonempty contiguous subarrays with sum exactly K in a signed integer array.

- **Divisible stretches** (`divisible_segments`); main technique: `frequency_counting`.
  Count nonempty contiguous subarrays whose sum is divisible by M.

- **Balanced stretch** (`even_split_stretch`); main technique: `frequency_counting`.
  Find the maximum length contiguous subarray of a binary array with equal counts of zeros and ones, using first occurrences of prefix balances.

**Review note:** An array total appears, but the goal is counting zero-sum intervals rather than answering supplied range requests. 2026-12-06 catalog expansion (automated review): + sum_k_segments, divisible_segments, even_split_stretch.

**Decision (automated review, 2026-12-06):** Approved as listed.

### room_choices (dev)

**Query:** A studio has one room and receives start/end reservations. It can reject requests. Find the largest number it can accept without overlapping interiors.

**Normalized task:** Choose as many pairwise nonoverlapping half-open time intervals as possible.

**Relevant records:**

- **Largest meeting selection** (`meeting_schedule`); main technique: `sorting_intervals`.
  Select a maximum cardinality subset of half-open intervals with no overlapping interiors.

- **Fewest arrows** (`fewest_arrows`); main technique: `sorting_intervals`.
  Find the minimum number of points such that every closed interval contains at least one point.

- **Clearing overlaps** (`remove_overlaps`); main technique: `sorting_intervals`.
  Find the minimum number of half-open intervals to delete so that the rest are pairwise nonoverlapping.

**Review note:** Reservation vocabulary overlaps occupancy counting, but here a maximum subset is selected. 2026-12-06 catalog expansion (automated review): + fewest_arrows, remove_overlaps.

**Decision (automated review, 2026-12-06):** Approved as listed.

### rising_noncontiguous (dev)

**Query:** From measurements written in their original order, delete any number so that what remains strictly increases. Maximize how many are kept.

**Normalized task:** Find a longest strictly increasing subsequence, permitting gaps between selected positions.

**Relevant records:**

- **Longest rising readings** (`rising_readings`); main technique: `longest_increasing_subsequence`.
  Find the maximum length strictly increasing subsequence of a numeric sequence; chosen positions need not be contiguous.

- **Longest nesting chain** (`envelope_chain`); main technique: `longest_increasing_subsequence`.
  Find a longest chain of two-dimensional pairs with both coordinates strictly increasing; equal coordinates cannot nest.

- **Longest Increasing Subsequence** (`kattis_longincsubseq`); main technique: `longest_increasing_subsequence`.
  Given an integer sequence, find the maximum length of a strictly increasing subsequence, not necessarily contiguous, and reconstruct the indices of one optimal subsequence.

- **Fewest removals** (`fewest_removals_sorted`); main technique: `longest_increasing_subsequence`.
  Compute the minimum number of deletions making a sequence strictly increasing, equal to its length minus the longest increasing subsequence length.

- **Counting best climbs** (`count_best_climbs`); main technique: `longest_increasing_subsequence`.
  Count the number of strictly increasing subsequences of maximum length, not necessarily contiguous.

- **Steady growth** (`non_decreasing_chain`); main technique: `longest_increasing_subsequence`.
  Find the maximum length non-decreasing subsequence of a sequence, not necessarily contiguous.

- **Mountain lineup** (`mountain_subsequence`); main technique: `longest_increasing_subsequence`.
  Find the longest subsequence that strictly increases and then strictly decreases, combining increasing subsequence lengths from both ends.

**Review note:** Rising readings is direct; envelope nesting is a structurally related extension with an extra coordinate, a subjective broader relevance judgment. 2026-12-06 catalog expansion (automated review): + fewest_removals_sorted, count_best_climbs, non_decreasing_chain, mountain_subsequence.

**Decision (automated review, 2026-12-06):** Approved as listed.

### prerequisites (dev)

**Query:** Some manufacturing steps require other steps first. List all steps in a valid execution order, or say that circular requirements make this impossible.

**Normalized task:** Find a vertex order respecting directed prerequisite edges, or detect a cycle.

**Relevant records:**

- **Valid build order** (`build_order`); main technique: `topological_sorting`.
  Given a directed prerequisite graph, produce a vertex ordering respecting every edge or report that no such ordering exists.

- **Minimum parallel semesters** (`course_layers`); main technique: `topological_sorting`.
  Given directed prerequisite edges and unit-duration vertices executable in parallel, minimize completion layers with prerequisites strictly earlier; detect cycles.

- **Smallest valid order** (`smallest_order`); main technique: `topological_sorting`.
  Output the lexicographically smallest ordering of vertices that respects all directed edges, or report that a cycle prevents any ordering.

- **Unknown alphabet** (`alien_dictionary`); main technique: `topological_sorting`.
  Derive precedence edges between symbols from adjacent words in a sorted list and find an ordering of symbols consistent with them, or detect a contradiction.

- **Longest project chain** (`longest_chain_dag`); main technique: `topological_sorting`.
  In a directed acyclic graph with vertex durations, compute the maximum total duration over all paths by processing vertices in dependency order.

- **Only one order?** (`unique_order`); main technique: `topological_sorting`.
  Decide whether a directed graph has no valid vertex ordering, exactly one, or more than one, by checking whether the zero in-degree queue ever holds two vertices.

- **Deadlock check** (`deadlock_check`); main technique: `topological_sorting`.
  Decide whether a directed graph contains a cycle.

**Review note:** Both use dependency ordering and cycle detection; layer minimization is a related extension. 2026-12-06 catalog expansion (automated review): + smallest_order, alien_dictionary, longest_chain_dag, unique_order, deadlock_check.

**Decision (automated review, 2026-12-06):** Approved as listed.

### one_use_equipment (dev)

**Query:** A diver has a weight allowance and indivisible tools with weights and usefulness scores. Each tool exists once. Maximize usefulness within the weight allowance.

**Normalized task:** Choose each weighted, valued item at most once to maximize total value under a capacity cap.

**Relevant records:**

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

- **Knapsack** (`kattis_knapsack`); main technique: `knapsack`.
  Given a capacity and items with integer weights and values, select a subset, each item at most once, with total weight at most the capacity maximizing total value, and output the chosen items.

- **Fair split** (`equal_halves`); main technique: `knapsack`.
  Decide whether a multiset of positive integers can be partitioned into two subsets of equal sum.

- **Plus or minus** (`plus_minus_target`); main technique: `knapsack`.
  Count assignments of signs to integers achieving a target sum, by counting subsets with a derived exact sum using each element at most once.

- **Weight and volume** (`two_limit_pack`); main technique: `knapsack`.
  Select a subset of items, each used at most once, maximizing value subject to two independent capacity limits.

**Review note:** One-use optimization differs from unlimited coin combination counting. 2026-12-06 catalog expansion (automated review): + equal_halves, plus_minus_target, two_limit_pack.

**Decision (automated review, 2026-12-06):** Approved as listed.

### batch_changes (dev)

**Query:** A lighting controller receives many commands adding brightness to every lamp in an index interval. Report all final brightness values only after the commands finish.

**Normalized task:** Apply offline additive interval updates and output final values at all positions.

**Relevant records:**

- **Batch irrigation increments** (`field_increments`); main technique: `difference_array`.
  Apply many additive interval updates to an initially zero array and report the complete array only after all updates; no intermediate queries occur.

- **Route occupancy** (`seat_reservations`); main technique: `difference_array`.
  Given half-open integer intervals, count how many intervals cover each adjacent-position segment after processing all intervals.

- **Poster layers** (`poster_layers`); main technique: `difference_array`.
  Apply many rectangle increments to an initially zero grid and output the final value of every cell, using a two-dimensional difference array.

- **Shuttle capacity** (`shuttle_capacity`); main technique: `difference_array`.
  Given intervals with positive loads, decide whether the total load at any point exceeds a capacity, by accumulating start and end changes and scanning once.

- **Adjust then report** (`adds_then_sums`); main technique: `difference_array`.
  Apply all additive interval updates to an array, then answer many inclusive range-sum queries on the final array; no query occurs before the last update.

- **Lamp toggles** (`lamp_toggles`); main technique: `difference_array`.
  Apply many interval parity flips to a zero array and output the final value of each position.

**Review note:** Direct interval increments plus the related interval occupancy accumulation pattern. 2026-12-06 catalog expansion (automated review): + poster_layers, shuttle_capacity, adds_then_sums, lamp_toggles.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 3

### stateful_choices (dev)

**Query:** I want practice problems where the best total, or the number of ways, is built up step by step because every choice depends on the choices made before it, over positions, strings, item sets, intervals or grids.

**Normalized task:** Practice tasks answered by combining optimal or counted results of smaller prefixes, subsets or subproblems.

**Relevant records:**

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

- **Knapsack** (`kattis_knapsack`); main technique: `knapsack`.
  Given a capacity and items with integer weights and values, select a subset, each item at most once, with total weight at most the capacity maximizing total value, and output the chosen items.

- **Pebble Solitaire** (`kattis_pebblesolitaire`); main technique: `dynamic_programming`.
  Given a length-12 binary row, a move replaces two adjacent occupied cells next to an empty cell by a single occupied cell on the far side; minimize the number of occupied cells reachable by any sequence of moves.

- **Quiet street** (`street_heist`); main technique: `dynamic_programming`.
  Choose a subset of array positions with no two adjacent maximizing the sum of chosen values.

- **Courier tour** (`courier_tour`); main technique: `dynamic_programming`.
  Find a minimum weight Hamiltonian cycle on a complete weighted graph with at most 16 vertices using subset-state dynamic programming.

- **Merging piles** (`pile_merging`); main technique: `dynamic_programming`.
  Minimize the total cost of repeatedly merging adjacent elements, where a merge costs the sum of the merged parts, using range dynamic programming.

- **Digit sum count** (`digit_sum_count`); main technique: `dynamic_programming`.
  Count integers in [1, N] whose decimal digit sum equals S using a digit-by-digit state over position, running sum and a tight flag.

- **Company party** (`party_invites`); main technique: `dynamic_programming`.
  Find a maximum weight set of vertices in a rooted tree containing no parent-child pair.

- **Message decodings** (`message_decodings`); main technique: `dynamic_programming`.
  Count ways to split a digit string into parts each representing an integer from 1 to 26 without leading zeros.

- **Mirror subsequence** (`mirror_subsequence`); main technique: `dynamic_programming`.
  Compute the length of the longest palindromic subsequence of a string using a two-index table over the string and its reverse.

- **Delete to match** (`delete_to_match`); main technique: `dynamic_programming`.
  Compute the minimum total deletions making two strings equal, equal to the sum of lengths minus twice their longest common subsequence.

- **Shortest merged word** (`shortest_merge_word`); main technique: `dynamic_programming`.
  Compute the shortest common supersequence of two strings via a longest-common-subsequence table.

- **Freelance gigs** (`gig_schedule`); main technique: `dynamic_programming`.
  Choose a set of nonoverlapping weighted intervals maximizing total weight, sorting by end time and finding the latest compatible interval.

- **Fair split** (`equal_halves`); main technique: `knapsack`.
  Decide whether a multiset of positive integers can be partitioned into two subsets of equal sum.

- **Limited stock** (`bounded_stock_knapsack`); main technique: `knapsack`.
  Maximize total value under a weight limit where item type i may be chosen up to c_i times, using binary splitting of copies.

- **Fewest coins** (`fewest_coins`); main technique: `knapsack`.
  Find the minimum number of items from unlimited copies of given positive sizes summing exactly to a target, or report impossible.

- **Plus or minus** (`plus_minus_target`); main technique: `knapsack`.
  Count assignments of signs to integers achieving a target sum, by counting subsets with a derived exact sum using each element at most once.

- **Weight and volume** (`two_limit_pack`); main technique: `knapsack`.
  Select a subset of items, each used at most once, maximizing value subject to two independent capacity limits.

**Review note:** Broad practice request; relevant set is every record whose main technique is dynamic programming or knapsack (recall denominator 9). Rewritten 2026-11-14 so it no longer lists the records it should find. 2026-12-06 catalog expansion (automated review): + street_heist, courier_tour, pile_merging, digit_sum_count, party_invites, message_decodings, mirror_subsequence, delete_to_match, shortest_merge_word, gig_schedule, equal_halves, bounded_stock_knapsack, fewest_coins, plus_minus_target, two_limit_pack.

**Decision (automated review, 2026-12-06):** Approved as listed.

### circle_geometry (dev)

**Query:** Find the radius of the smallest circle enclosing all points in a two-dimensional plane, with real-valued coordinates.

**Normalized task:** Compute a minimum enclosing circle for arbitrary planar points.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** No computational-geometry record is present. Textual neighbors must not be treated as known algorithmic matches.

**Decision (automated review, 2026-12-06):** Approved as listed.

### mixing_desk_levels (test)

**Query:** A mixing desk has a row of channel levels. Engineers repeatedly either set one channel to a new level or ask for the combined level across a block of adjacent channels.

**Normalized task:** Support single-position assignments interleaved with contiguous range-sum queries on an array.

**Relevant records:**

- **Live sensor adjustments** (`sensor_adjustments`); main technique: `fenwick_tree`.
  Maintain a signed array under single-position assignments interleaved with inclusive contiguous range-sum queries; answer each query against the current values.

- **Scoreboard bonuses** (`scoreboard_bonuses`); main technique: `fenwick_tree`.
  Support point additions to an array interleaved with prefix-sum queries over the current values.

- **Fenwick Tree** (`kattis_fenwick`); main technique: `fenwick_tree`.
  Given an array of N zeros, process interleaved point additions and prefix-sum queries online, answering each prefix sum after the earlier updates.

- **Bulk raises, single reads** (`range_add_point_read`); main technique: `fenwick_tree`.
  Support interleaved range additions and single-position value queries on an array, answering each query against the current values.

- **Grid sensor totals** (`grid_sensor_totals`); main technique: `fenwick_tree`.
  Support single-cell additions and rectangle sum queries on a two-dimensional array, interleaved and answered online.

- **Reading room seats** (`seat_occupancy`); main technique: `fenwick_tree`.
  Maintain a binary array under single-position set or clear operations interleaved with inclusive range count queries.

- **Live meter totals** (`live_range_total`); main technique: `segment_tree`.
  Support single-position overwrites interleaved with inclusive range-sum queries, using a binary tree of segment totals.

**Review note:** Range sums with interleaved point changes; the static prefix-sum record is a deliberate near miss. 2026-12-06 catalog expansion (automated review): + range_add_point_read, grid_sensor_totals, seat_occupancy. 2026-12-06 catalog expansion (automated review): + live_range_total.

**Decision (automated review, 2026-12-06):** Approved as listed.

### frozen_price_totals (test)

**Query:** Yesterday's closing prices are final and will not change. Analysts send many requests, each asking for the sum of prices from one position to another inclusive.

**Normalized task:** Answer many inclusive range-sum queries on an array that is never modified.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** Static range sums; the point-update record is a deliberate near miss. 2026-12-06: + rectangle_totals (2D prefix sums reuse the same cumulative-sum idea). 2026-12-06 catalog expansion (automated review): + xor_span_queries, vowel_window_counts, average_rating_ranges, box_totals_3d.

**Decision (automated review, 2026-12-06):** Approved with correction: added `rectangle_totals`, because 2D prefix sums reuse the same cumulative-sum idea. This lowers measured recall.

### archive_page_sums (test)

**Query:** An archive stores word counts per page, fixed forever. Researchers repeatedly ask how many words appear from page a to page b, both included.

**Normalized task:** Repeated inclusive interval totals over an immutable count array.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** Same static range-sum task as frozen prices with another story. 2026-12-06: + rectangle_totals (2D prefix sums reuse the same cumulative-sum idea). 2026-12-06 catalog expansion (automated review): + xor_span_queries, vowel_window_counts, average_rating_ranges, box_totals_3d.

**Decision (automated review, 2026-12-06):** Approved with correction: added `rectangle_totals`, because 2D prefix sums reuse the same cumulative-sum idea. This lowers measured recall.

### cheapest_day_lookup (test)

**Query:** Ticket prices for every day of a season are published and never revised. For many date ranges, report the cheapest price within that range.

**Normalized task:** Answer many range-minimum queries on a fixed array.

**Relevant records:**

- **Coldest stretch lookups** (`lowest_reading_queries`); main technique: `sparse_table`.
  Given an immutable numeric array, answer many inclusive contiguous range-minimum queries.

- **Tallest wave lookups** (`tallest_wave_lookup`); main technique: `sparse_table`.
  For a list of measurements that is never edited, report the largest value inside each of many requested windows between two positions, both included.

- **Common divisor ranges** (`range_gcd_queries`); main technique: `sparse_table`.
  Answer many inclusive range greatest-common-divisor queries on an immutable positive integer array.

- **Where is the lowest** (`lowest_position_queries`); main technique: `sparse_table`.
  Answer many queries for the leftmost index of the minimum value inside an inclusive range of an immutable array.

- **Steady windows** (`steady_window_check`); main technique: `sparse_table`.
  For many inclusive ranges of an immutable array, decide whether the range maximum minus the range minimum is at most D.

- **Shared flags** (`range_and_queries`); main technique: `sparse_table`.
  Answer many inclusive range bitwise AND queries on an immutable integer array.

**Review note:** Minimum, not sum, over static ranges. 2026-12-06 catalog expansion (automated review): + range_gcd_queries, lowest_position_queries, steady_window_check, range_and_queries.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 4

### lecture_fees (test)

**Query:** A lecturer is offered talks, each with a start, an end and a payment. Talks cannot overlap. Which set of talks earns the most money in total?

**Normalized task:** Maximize total value of pairwise nonoverlapping weighted intervals.

**Relevant records:**

- **Most profitable bookings** (`paid_bookings`); main technique: `dynamic_programming`.
  Select pairwise nonoverlapping half-open intervals, each with a nonnegative value, maximizing the total value of the selected intervals.

- **Freelance gigs** (`gig_schedule`); main technique: `dynamic_programming`.
  Choose a set of nonoverlapping weighted intervals maximizing total weight, sorting by end time and finding the latest compatible interval.

**Review note:** Weighted selection; the unweighted maximum-count interval record is a deliberate near miss. 2026-12-06 catalog expansion (automated review): + gig_schedule.

**Decision (automated review, 2026-12-06):** Approved as listed.

### lake_regions (test)

**Query:** An aerial photo is split into a grid of water and dry pixels. Neighbouring water pixels up, down, left or right form one lake. How many lakes are there?

**Normalized task:** Count four-directionally connected regions of marked grid cells.

**Relevant records:**

- **Counting islands** (`island_count`); main technique: `flood_fill`.
  Count connected components of marked cells in a grid under four-directional adjacency.

- **Paint bucket** (`paint_bucket`); main technique: `flood_fill`.
  Recolour the connected region of equal-valued grid cells containing a start cell under four-directional adjacency.

- **Counting Stars** (`kattis_countingstars`); main technique: `flood_fill`.
  Given a character grid, count the connected components of one cell type under four-directional adjacency.

- **Largest oil field** (`largest_oil_field`); main technique: `flood_fill`.
  Find the largest connected component size among marked grid cells under eight-directional adjacency.

- **Capturing territory** (`surrounded_regions`); main technique: `flood_fill`.
  Mark every connected region of open grid cells that does not touch the border, under four-directional adjacency, by flood filling from border cells first.

- **Distinct island shapes** (`distinct_islands`); main technique: `flood_fill`.
  Count connected components of marked grid cells, under four-directional adjacency, that are distinct up to translation.

- **Colour patches** (`colour_patches`); main technique: `flood_fill`.
  Count maximal four-directionally connected groups of equal-valued cells in a grid where every cell has a value.

- **Inland lakes** (`inland_lakes`); main technique: `flood_fill`.
  Count four-directionally connected components of water cells that contain no border cell.

**Review note:** Grid connected components; unit-step grid shortest path is related vocabulary only. 2026-12-06 catalog expansion (automated review): + largest_oil_field, surrounded_regions, distinct_islands, colour_patches, inland_lakes.

**Decision (automated review, 2026-12-06):** Approved as listed.

### token_corridors (test)

**Query:** In a one-way metro network some transfers are free and the rest cost a single ticket. Find the minimum number of tickets from the start station to the goal.

**Normalized task:** Shortest path in a directed graph whose edge weights are only zero or one.

**Relevant records:**

- **Free and paid corridors** (`free_and_paid_links`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two vertices of a directed graph where every edge weight is either zero or one.

- **Wall breaker** (`wall_breaker`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two grid cells where entering an open cell costs zero and entering a blocked cell costs one.

- **Reversing one-way streets** (`reverse_to_reach`); main technique: `zero_one_bfs`.
  Given a directed graph, find the minimum number of edges to traverse against their direction on a path from vertex 1 to vertex N, using cost zero forward and cost one backward.

- **Arrow grid** (`arrow_grid`); main technique: `zero_one_bfs`.
  On a grid where each cell has a preferred direction, moving in that direction costs zero and any other four-directional move costs one; find the minimum cost between two corner cells.

- **Fewest line changes** (`line_changes`); main technique: `zero_one_bfs`.
  Model (station, line) states where moving along the same line costs zero and changing line at a station costs one; find the minimum cost between two stations.

- **Free doubling** (`double_or_increment`); main technique: `zero_one_bfs`.
  In an implicit graph on integers up to a bound, an edge from x to 2x costs zero and from x to x+1 costs one; find the minimum cost from S to T.

- **Free tunnels** (`free_tunnels`); main technique: `zero_one_bfs`.
  In an undirected graph whose edges have weight zero or one, find the minimum path weight between two vertices.

**Review note:** General nonnegative-weight records would also be correct but are not the targeted specialization. 2026-12-06 catalog expansion (automated review): + reverse_to_reach, arrow_grid, line_changes, double_or_increment, free_tunnels.

**Decision (automated review, 2026-12-06):** Approved as listed.

### rebate_loop (test)

**Query:** Currency trades may cost or earn money, so some edges have negative values. From a home currency find the cheapest total to each currency, or detect a trading loop with unbounded gain.

**Normalized task:** Single-source shortest paths with possibly negative directed edge weights and negative-cycle detection.

**Relevant records:**

- **Routes with rebates** (`rebate_routes`); main technique: `bellman_ford`.
  Compute single-source minimum path costs in a directed graph whose edge weights may be negative, or report a reachable negative-weight cycle.

- **Arbitrage alarm** (`arbitrage_alarm`); main technique: `bellman_ford`.
  Decide whether a directed graph with possibly negative edge weights contains a negative-weight cycle.

- **Single source shortest path, negative weights** (`kattis_shortestpath3`); main technique: `bellman_ford`.
  Given a directed graph with possibly negative edge weights and a source vertex, answer queries for the minimum path weight to a target, reporting unreachable targets and targets reachable through a negative-weight cycle as unbounded below.

- **Timing constraints** (`schedule_constraints`); main technique: `bellman_ford`.
  Given constraints x_j - x_i <= c with integer c possibly negative, decide feasibility by detecting a negative-weight cycle in the constraint graph and output a feasible assignment if one exists.

- **Exchange loop profit** (`exchange_loop`); main technique: `bellman_ford`.
  Given a directed graph with positive multiplicative edge rates, decide whether a cycle exists whose rate product exceeds one, equivalently a negative cycle under negated logarithmic weights.

- **Energy portals** (`energy_portals`); main technique: `bellman_ford`.
  Compute single-source minimum path weights in a directed graph with signed edge weights, labelling targets that can be reached through a negative-weight cycle as unbounded below.

- **Endless score** (`endless_score`); main technique: `bellman_ford`.
  In a directed graph with signed weights, find the maximum path weight from vertex 1 to vertex N, or report unbounded if a positive-weight cycle lies on some path between them.

**Review note:** Negative weights rule out the nonnegative shortest-path records. 2026-12-06 catalog expansion (automated review): + schedule_constraints, exchange_loop, energy_portals, endless_score.

**Decision (automated review, 2026-12-06):** Approved as listed.

### pipeline_layout (test)

**Query:** Every pair of oil wells can be joined by a pipe of known cost. Pick pipes so all wells are connected through the network while spending as little as possible.

**Normalized task:** Minimum total weight set of edges connecting all vertices of a weighted undirected graph.

**Relevant records:**

- **Cheapest cable network** (`cable_network`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with minimum total edge weight.

- **Gentlest longest cable** (`bottleneck_cables`); main technique: `minimum_spanning_tree`.
  Connect all vertices of a weighted undirected graph while minimizing the maximum chosen edge weight.

- **Minimum Spanning Tree** (`kattis_minspantree`); main technique: `minimum_spanning_tree`.
  Given an undirected graph with integer edge weights, choose edges connecting all vertices with minimum total weight and list them, or report that no connecting set exists.

- **Lost Map** (`kattis_lostmap`); main technique: `minimum_spanning_tree`.
  Given a symmetric matrix of pairwise path distances known to come from a weighted tree, output n−1 edges of a tree that reproduces all the distances.

- **Wells and pipes** (`wells_and_pipes`); main technique: `minimum_spanning_tree`.
  Minimize total cost to connect all vertices where each vertex may instead pay its own activation cost, by adding a virtual vertex with those costs as edges and taking a minimum spanning tree.

- **Wiring terminals** (`manhattan_wiring`); main technique: `minimum_spanning_tree`.
  Given integer grid coordinates of N terminals, find the minimum total Manhattan length of links forming a connected network over all terminals, using a dense-graph spanning tree.

- **Strongest backbone** (`strongest_backbone`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with maximum total weight.

- **Contracted links** (`must_use_links`); main technique: `minimum_spanning_tree`.
  Find a minimum total weight connected spanning subgraph of a weighted undirected graph that must contain a given set of edges.

- **Spacing clusters** (`k_clusters`); main technique: `minimum_spanning_tree`.
  Partition points into K nonempty clusters maximizing the minimum distance between points of different clusters, by stopping a Kruskal merge at K components.

**Review note:** Connect everything cheaply, not shortest paths from a source. 2026-12-06 catalog expansion (automated review): + wells_and_pipes, manhattan_wiring, strongest_backbone, must_use_links, k_clusters.

**Decision (automated review, 2026-12-06):** Approved as listed.

### unique_streak (test)

**Query:** Read a password string and report the length of its longest consecutive piece where every character is different.

**Normalized task:** Longest contiguous substring with all distinct characters.

**Relevant records:**

- **Longest fresh run** (`fresh_letters`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing no repeated character.

- **Shortest complete badge run** (`distinct_badges`); main technique: `sliding_window`.
  Find a minimum length contiguous sequence segment containing at least one occurrence of each required symbol; irrelevant and repeated symbols are allowed.

- **Few kinds in a row** (`few_kinds_streak`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing at most K distinct characters.

- **Repairing gaps** (`flip_k_zeros`); main technique: `sliding_window`.
  Find the maximum length contiguous subarray of a binary array containing at most K zeros.

**Review note:** Sliding window over characters. 2026-12-06 catalog expansion (automated review): + few_kinds_streak, flip_k_zeros.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 5

### pair_to_target (test)

**Query:** A list of coupon values arrives unsorted. Find any two different coupons whose values add up to exactly the target amount.

**Normalized task:** Find two distinct indices in an unsorted array with values summing to a target.

**Relevant records:**

- **Two receipts that match** (`matching_receipts`); main technique: `hash_map`.
  Given an unsorted integer array and a target, find two distinct positions whose values sum exactly to the target.

- **Pairs with a set price gap** (`price_gap_pairs`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values differ by exactly a given amount.

- **Matching ticket pairs** (`pairs_with_sum_count`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values sum to K.

- **Four-list zero sums** (`four_list_zero`); main technique: `hash_map`.
  Count quadruples with one element from each of four arrays summing to zero, by storing pairwise sums of two arrays and looking up complements.

**Review note:** The sorted maximum-pair-under-limit record is a deliberate near miss. 2026-12-06 catalog expansion (automated review): + pairs_with_sum_count, four_list_zero.

**Decision (automated review, 2026-12-06):** Approved as listed.

### common_genes (test)

**Query:** Two gene sequences are given as strings. Find how long the longest sequence of symbols is that appears in both, in order but possibly with gaps.

**Normalized task:** Longest common subsequence length of two strings.

**Relevant records:**

- **Shared melody** (`shared_melody`); main technique: `dynamic_programming`.
  Compute the length of the longest common subsequence of two sequences; matched positions need not be contiguous.

- **Fewest text edits** (`edit_sequence`); main technique: `dynamic_programming`.
  Compute the minimum number of unit-cost insertions, deletions, and substitutions transforming one finite character sequence into another.

- **Mirror subsequence** (`mirror_subsequence`); main technique: `dynamic_programming`.
  Compute the length of the longest palindromic subsequence of a string using a two-index table over the string and its reverse.

- **Delete to match** (`delete_to_match`); main technique: `dynamic_programming`.
  Compute the minimum total deletions making two strings equal, equal to the sum of lengths minus twice their longest common subsequence.

- **Shortest merged word** (`shortest_merge_word`); main technique: `dynamic_programming`.
  Compute the shortest common supersequence of two strings via a longest-common-subsequence table.

**Review note:** Edit distance is a closely related two-string DP; subjective broader relevance judgment. 2026-12-06 catalog expansion (automated review): + mirror_subsequence, delete_to_match, shortest_merge_word.

**Decision (automated review, 2026-12-06):** Approved as listed.

### exact_parcel (test)

**Query:** A courier holds parcels of known weights and must load some of them, each once, to reach an exact total weight. Is it possible?

**Normalized task:** Decide if a subset of positive integers sums exactly to a target, each used once.

**Relevant records:**

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Knapsack** (`kattis_knapsack`); main technique: `knapsack`.
  Given a capacity and items with integer weights and values, select a subset, each item at most once, with total weight at most the capacity maximizing total value, and output the chosen items.

- **Fair split** (`equal_halves`); main technique: `knapsack`.
  Decide whether a multiset of positive integers can be partitioned into two subsets of equal sum.

- **Plus or minus** (`plus_minus_target`); main technique: `knapsack`.
  Count assignments of signs to integers achieving a target sum, by counting subsets with a derived exact sum using each element at most once.

- **Weight and volume** (`two_limit_pack`); main technique: `knapsack`.
  Select a subset of items, each used at most once, maximizing value subject to two independent capacity limits.

**Review note:** 0/1 capacity optimization is a related single-use item DP. 2026-12-06 catalog expansion (automated review): + equal_halves, plus_minus_target, two_limit_pack.

**Decision (automated review, 2026-12-06):** Approved as listed.

### bird_feeders (test)

**Query:** Feeders can be hung at given positions along a fence. Hang K of them so that the two closest feeders are as far apart as possible.

**Normalized task:** Maximize the minimum pairwise distance when choosing K points on a line.

**Relevant records:**

- **Spread-out towers** (`spread_out_towers`); main technique: `binary_search_answer`.
  Choose K positions from given points on a line maximizing the minimum distance between any two chosen positions.

- **Spacing hens** (`hen_coops`); main technique: `binary_search_answer`.
  Select C of the given line positions maximizing the smallest gap between selected positions.

**Review note:** Maximize-the-minimum answer search. 2026-12-06 catalog expansion (automated review): + hen_coops.

**Decision (automated review, 2026-12-06):** Approved as listed.

### org_chart_manager (test)

**Query:** A company hierarchy is a tree under the CEO. For many pairs of employees, report the lowest-ranked manager who oversees both.

**Normalized task:** Lowest common ancestor queries in a rooted tree.

**Relevant records:**

- **Closest shared ancestor** (`family_meeting_point`); main technique: `binary_lifting`.
  Answer many lowest common ancestor queries for pairs of vertices in a rooted tree.

- **Climbing the family line** (`kth_ancestor_lookup`); main technique: `binary_lifting`.
  Answer many k-th ancestor queries in a rooted tree, reporting none when the depth is smaller than k.

- **Trail distances** (`tree_path_lengths`); main technique: `binary_lifting`.
  Answer many queries for the path weight between two vertices of a weighted tree using lowest common ancestors and root distances.

- **Teleport chains** (`k_step_teleports`); main technique: `binary_lifting`.
  In a functional graph, answer many queries for the vertex reached after K steps from a start vertex using doubling tables.

- **Weakest link** (`path_heaviest_edge`); main technique: `binary_lifting`.
  Answer many queries for the maximum edge weight on the path between two vertices of a weighted tree using ancestor doubling tables.

**Review note:** Tree path queries rather than whole-subtree aggregation. 2026-12-06 catalog expansion (automated review): + tree_path_lengths, k_step_teleports, path_heaviest_edge.

**Decision (automated review, 2026-12-06):** Approved as listed.

### rival_dorms (test)

**Query:** Some students dislike each other. Can all students be put into two dormitories so that no two who dislike each other share a dormitory?

**Normalized task:** Check whether a conflict graph can be two-colored.

**Relevant records:**

- **Two rival teams** (`two_team_split`); main technique: `bfs`.
  Decide whether an undirected graph is bipartite, two-coloring vertices so no edge joins equal colors.

- **Two banquet tables** (`two_tables`); main technique: `bfs`.
  Given an undirected graph, assign each vertex one of two labels so that every edge connects different labels, or report that no such labeling exists.

**Review note:** Bipartiteness test. 2026-12-06 catalog expansion (automated review): + two_tables.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 6

### dungeon_moves (test)

**Query:** A hero walks in a dungeon grid with walls, moving one square up, down, left or right per turn. What is the minimum number of turns to reach the treasure?

**Normalized task:** Unit-cost shortest path between two cells in an obstacle grid.

**Relevant records:**

- **Fewest maze moves** (`maze_steps`); main technique: `bfs`.
  Find the shortest path length between two cells of a grid with obstacles and four unit-cost movement directions.

- **Grid** (`kattis_grid`); main technique: `bfs`.
  Given a grid where each cell digit k allows a move exactly k cells up, down, left or right within bounds, find the minimum number of moves from the top-left to the bottom-right cell, or report impossible.

- **Knight crossing** (`knight_hops`); main technique: `bfs`.
  On an N by N board, find the minimum number of knight moves from a start square to a target square.

- **Spreading wildfire** (`wildfire_spread`); main technique: `bfs`.
  Given a grid with several source cells, compute for every passable cell the minimum number of four-directional unit steps from the nearest source, or report it unreachable.

**Review note:** Grid BFS; counting regions is a related grid vocabulary near miss. 2026-12-06 catalog expansion (automated review): + knight_hops, wildfire_spread.

**Decision (automated review, 2026-12-06):** Approved as listed.

### taller_ahead (test)

**Query:** People stand in a queue with given heights. For each person, how many places ahead is the first person who is strictly taller?

**Normalized task:** For every position find the distance to the next strictly greater value to its right.

**Relevant records:**

- **Wait for a warmer reading** (`next_warmer`); main technique: `monotonic_stack`.
  For each sequence position, find the nearest later position with a strictly greater value and report the index distance.

- **Previous shorter tree** (`previous_shorter`); main technique: `monotonic_stack`.
  For each position, find the nearest earlier position with a strictly smaller value.

- **Price span** (`price_span`); main technique: `monotonic_stack`.
  For each index, count the length of the maximal run of consecutive elements ending there with values at most the current value.

**Review note:** Next greater element. 2026-12-06 catalog expansion (automated review): + previous_shorter, price_span.

**Decision (automated review, 2026-12-06):** Approved as listed.

### merging_clubs (test)

**Query:** Clubs start separate. Each announcement merges two clubs' memberships. After every announcement, report how many separate groups remain.

**Normalized task:** Track connected component count under union operations.

**Relevant records:**

- **Online friendship groups** (`friend_components`); main technique: `disjoint_set_union`.
  Maintain the number of connected components of an undirected graph under edge insertions only, starting with isolated vertices.

- **Redundant cable count** (`road_redundancy`); main technique: `disjoint_set_union`.
  For each inserted undirected edge, determine whether its endpoints were in the same connected component before insertion; count redundant edges.

- **Union-Find** (`kattis_unionfind`); main technique: `disjoint_set_union`.
  Given N elements initially in singleton sets and an online sequence of operations, merge the sets containing two elements or answer whether two elements are in the same set.

- **Largest alliance** (`largest_alliance`); main technique: `disjoint_set_union`.
  Under online union operations on initially singleton sets, report the maximum set size after each union.

- **Closing bridges** (`bridge_closures`); main technique: `disjoint_set_union`.
  Given an undirected graph and an order in which all edges are deleted, report the number of connected components after each deletion by processing insertions in reverse with union-find.

- **Equal and unequal** (`equation_check`); main technique: `disjoint_set_union`.
  Given equality and inequality constraints between variables, decide satisfiability by merging equal variables and checking that no inequality joins two variables in the same set.

- **Parity claims** (`parity_claims`); main technique: `disjoint_set_union`.
  Process parity relations between prefix positions online with union-find storing parity to the root, and report the first relation inconsistent with previous ones.

- **Merging accounts** (`merge_accounts`); main technique: `disjoint_set_union`.
  Given lists of identifiers, merge lists that share an identifier transitively and count the resulting groups.

**Review note:** Incremental connectivity; redundant-edge detection uses the same structure. 2026-12-06 catalog expansion (automated review): + largest_alliance, bridge_closures, equation_check, parity_claims, merge_accounts.

**Decision (automated review, 2026-12-06):** Approved as listed.

### fuel_planning (test)

**Query:** A truck crosses a desert road with fuel depots at known kilometre marks and can drive a fixed distance on a full tank. Minimize the number of refuelling stops.

**Normalized task:** Minimum refills to travel along a line with a fixed range per full tank and given stop positions.

**Relevant records:**

- **Fewest supply stops** (`station_refills`); main technique: `greedy`.
  Given a destination, ordered station positions, and fixed travel range per full tank, minimize full-refill stops along the line.

- **Fewest jumps** (`fewest_jumps`); main technique: `greedy`.
  Given maximum forward jump lengths per index, find the minimum number of jumps from index 0 to the last index by extending the farthest reachable range level by level.

**Review note:** Greedy refuelling. 2026-12-06 catalog expansion (automated review): + fewest_jumps.

**Decision (automated review, 2026-12-06):** Approved as listed.

### payroll_subtrees (test)

**Query:** In a management tree each employee has a salary. For every manager, compute the total salary of themselves and everyone below them.

**Normalized task:** Subtree value sums for every vertex of a rooted tree.

**Relevant records:**

- **Department team totals** (`subtree_totals`); main technique: `tree_traversal`.
  For every vertex of a rooted tree with signed vertex values, calculate the sum of all values in its subtree.

- **Team sizes** (`subtree_headcount`); main technique: `tree_traversal`.
  For every vertex of a rooted tree, compute the number of vertices in its subtree.

- **Best branch** (`best_branch_total`); main technique: `tree_traversal`.
  Find the maximum subtree sum over all vertices of a rooted tree with signed vertex values.

- **Leaf counts** (`leaf_counts`); main technique: `tree_traversal`.
  For every vertex of a rooted tree, count the leaves in its subtree.

**Review note:** Subtree aggregation. 2026-12-06 catalog expansion (automated review): + subtree_headcount, best_branch_total, leaf_counts.

**Decision (automated review, 2026-12-06):** Approved as listed.

### polygon_area (test)

**Query:** A plot of land is given as the corner points of a simple polygon in order. Compute its area exactly.

**Normalized task:** Compute the area of a simple polygon from its ordered vertices.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** No computational-geometry record exists; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 7

### pattern_occurrences (test)

**Query:** A long DNA string and a short motif are given. Report every position where the motif occurs, including overlapping occurrences.

**Normalized task:** Find all occurrence positions of a pattern string inside a text string, overlaps included.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

### prime_census (test)

**Query:** Count how many prime numbers are at most N, for N up to ten million.

**Normalized task:** Count primes not exceeding N.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

### rabbit_generations (test)

**Query:** Rabbit pairs follow the rule that each month's count is the sum of the previous two months. Give the count after N months modulo a prime, where N can be up to ten to the eighteenth.

**Normalized task:** Compute the N-th term of a linear recurrence modulo a prime for very large N.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

### stone_game_winner (test)

**Query:** Two players alternately remove any positive number of stones from one of several piles; whoever cannot move loses. Decide who wins with perfect play.

**Normalized task:** Determine the winner of an impartial multi-pile removal game under optimal play.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

### pipe_throughput (test)

**Query:** Water flows from a reservoir to a city through pipes with capacity limits per hour. What is the most water per hour that can reach the city?

**Normalized task:** Compute the maximum flow from a source to a sink in a capacitated directed network.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

### fence_wrap (test)

**Query:** Trees stand at given points in a field. Find the shortest fence enclosing all of them.

**Normalized task:** Compute the perimeter of the convex hull of a planar point set.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Out-of-catalog topic written before the abstention rule; returned neighbors are failure evidence.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 8

### tr_truck_loading (train)

**Query:** Boxes leave a conveyor in a fixed order and must be packed into at most M trucks, each truck taking a consecutive run of boxes without splitting any box. What is the smallest truck capacity that makes this possible?

**Normalized task:** Smallest maximum group sum when splitting an ordered list of positive sizes into at most M consecutive groups.

**Relevant records:**

- **Smallest freight capacity** (`capacity_manifest`); main technique: `binary_search_answer`.
  Given positive ordered weights and a group limit D, minimize capacity so the sequence can be partitioned into at most D contiguous groups, each with sum at most capacity.

- **Balanced workshop shifts** (`split_workload`); main technique: `binary_search_answer`.
  Partition a positive duration array into exactly K nonempty contiguous groups and minimize the maximum group sum, where K does not exceed the array length.

- **Board painters** (`board_painters`); main technique: `binary_search_answer`.
  Split an ordered positive array into at most K contiguous parts minimizing the maximum part sum.

**Review note:** Same contiguous min-max partition. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_router_spacing (train)

**Query:** Houses stand at known positions along a street. Install K routers at some of the houses so that the two closest routers are as far apart as possible.

**Normalized task:** Choose K of the given positions on a line to maximize the smallest distance between chosen positions.

**Relevant records:**

- **Spread-out towers** (`spread_out_towers`); main technique: `binary_search_answer`.
  Choose K positions from given points on a line maximizing the minimum distance between any two chosen positions.

- **Spacing hens** (`hen_coops`); main technique: `binary_search_answer`.
  Select C of the given line positions maximizing the smallest gap between selected positions.

**Review note:** Max-min spacing on a line. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_frozen_payroll (train)

**Query:** The payroll list is frozen for the year. Auditors repeatedly ask for the total salary of employees numbered L through R.

**Normalized task:** Many inclusive range-sum queries over an unchanging array.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** Static range aggregate by cumulative sums. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_orchard_blocks (train)

**Query:** An orchard is a grid where each tree's apple count was recorded once and never changes. Answer many requests for the total apples inside a rectangular block of trees.

**Normalized task:** Many rectangle-sum queries over an unchanging two-dimensional grid.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** 2D variant counts under the policy. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_sprinkler_beds (train)

**Query:** Sprinklers each add a fixed amount of water to a range of garden beds. Only after every sprinkler has run, print how much water each bed received.

**Normalized task:** Apply many range additions to a zero array and output all final values once.

**Relevant records:**

- **Batch irrigation increments** (`field_increments`); main technique: `difference_array`.
  Apply many additive interval updates to an initially zero array and report the complete array only after all updates; no intermediate queries occur.

- **Route occupancy** (`seat_reservations`); main technique: `difference_array`.
  Given half-open integer intervals, count how many intervals cover each adjacent-position segment after processing all intervals.

- **Poster layers** (`poster_layers`); main technique: `difference_array`.
  Apply many rectangle increments to an initially zero grid and output the final value of every cell, using a two-dimensional difference array.

- **Shuttle capacity** (`shuttle_capacity`); main technique: `difference_array`.
  Given intervals with positive loads, decide whether the total load at any point exceeds a capacity, by accumulating start and end changes and scanning once.

- **Adjust then report** (`adds_then_sums`); main technique: `difference_array`.
  Apply all additive interval updates to an array, then answer many inclusive range-sum queries on the final array; no query occurs before the last update.

- **Lamp toggles** (`lamp_toggles`); main technique: `difference_array`.
  Apply many interval parity flips to a zero array and output the final value of each position.

**Review note:** Offline range additions. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_campaign_support (train)

**Query:** Each campaign raises support in a consecutive range of districts by some amount. After all campaigns finish, list the support of every district.

**Normalized task:** Output final values after all interval increments are applied to an initially zero array.

**Relevant records:**

- **Batch irrigation increments** (`field_increments`); main technique: `difference_array`.
  Apply many additive interval updates to an initially zero array and report the complete array only after all updates; no intermediate queries occur.

- **Route occupancy** (`seat_reservations`); main technique: `difference_array`.
  Given half-open integer intervals, count how many intervals cover each adjacent-position segment after processing all intervals.

- **Poster layers** (`poster_layers`); main technique: `difference_array`.
  Apply many rectangle increments to an initially zero grid and output the final value of every cell, using a two-dimensional difference array.

- **Shuttle capacity** (`shuttle_capacity`); main technique: `difference_array`.
  Given intervals with positive loads, decide whether the total load at any point exceeds a capacity, by accumulating start and end changes and scanning once.

- **Adjust then report** (`adds_then_sums`); main technique: `difference_array`.
  Apply all additive interval updates to an array, then answer many inclusive range-sum queries on the final array; no query occurs before the last update.

- **Lamp toggles** (`lamp_toggles`); main technique: `difference_array`.
  Apply many interval parity flips to a zero array and output the final value of each position.

**Review note:** Offline range additions. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 9

### tr_live_scores (train)

**Query:** Player scores change one at a time during a tournament. Between changes, a commentator asks for the combined score of players L to R.

**Normalized task:** Interleaved single-position changes and range-sum queries on an array.

**Relevant records:**

- **Live sensor adjustments** (`sensor_adjustments`); main technique: `fenwick_tree`.
  Maintain a signed array under single-position assignments interleaved with inclusive contiguous range-sum queries; answer each query against the current values.

- **Scoreboard bonuses** (`scoreboard_bonuses`); main technique: `fenwick_tree`.
  Support point additions to an array interleaved with prefix-sum queries over the current values.

- **Fenwick Tree** (`kattis_fenwick`); main technique: `fenwick_tree`.
  Given an array of N zeros, process interleaved point additions and prefix-sum queries online, answering each prefix sum after the earlier updates.

- **Bulk raises, single reads** (`range_add_point_read`); main technique: `fenwick_tree`.
  Support interleaved range additions and single-position value queries on an array, answering each query against the current values.

- **Grid sensor totals** (`grid_sensor_totals`); main technique: `fenwick_tree`.
  Support single-cell additions and rectangle sum queries on a two-dimensional array, interleaved and answered online.

- **Reading room seats** (`seat_occupancy`); main technique: `fenwick_tree`.
  Maintain a binary array under single-position set or clear operations interleaved with inclusive range count queries.

- **Live meter totals** (`live_range_total`); main technique: `segment_tree`.
  Support single-position overwrites interleaved with inclusive range-sum queries, using a binary tree of segment totals.

**Review note:** Point update with range sum. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_bin_counts (train)

**Query:** Items are added to or taken from individual warehouse bins. Between changes, managers ask how many items currently sit in bins 1 through k.

**Normalized task:** Interleaved point additions and prefix-sum queries on current values.

**Relevant records:**

- **Live sensor adjustments** (`sensor_adjustments`); main technique: `fenwick_tree`.
  Maintain a signed array under single-position assignments interleaved with inclusive contiguous range-sum queries; answer each query against the current values.

- **Scoreboard bonuses** (`scoreboard_bonuses`); main technique: `fenwick_tree`.
  Support point additions to an array interleaved with prefix-sum queries over the current values.

- **Fenwick Tree** (`kattis_fenwick`); main technique: `fenwick_tree`.
  Given an array of N zeros, process interleaved point additions and prefix-sum queries online, answering each prefix sum after the earlier updates.

- **Bulk raises, single reads** (`range_add_point_read`); main technique: `fenwick_tree`.
  Support interleaved range additions and single-position value queries on an array, answering each query against the current values.

- **Grid sensor totals** (`grid_sensor_totals`); main technique: `fenwick_tree`.
  Support single-cell additions and rectangle sum queries on a two-dimensional array, interleaved and answered online.

- **Reading room seats** (`seat_occupancy`); main technique: `fenwick_tree`.
  Maintain a binary array under single-position set or clear operations interleaved with inclusive range count queries.

- **Live meter totals** (`live_range_total`); main technique: `segment_tree`.
  Support single-position overwrites interleaved with inclusive range-sum queries, using a binary tree of segment totals.

**Review note:** Point update with prefix sum. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_mountain_peaks (train)

**Query:** A survey lists mountain heights along a ridge and is never revised. Many hikers ask for the highest mountain between positions L and R.

**Normalized task:** Many range-maximum queries on an unchanging array.

**Relevant records:**

- **Coldest stretch lookups** (`lowest_reading_queries`); main technique: `sparse_table`.
  Given an immutable numeric array, answer many inclusive contiguous range-minimum queries.

- **Tallest wave lookups** (`tallest_wave_lookup`); main technique: `sparse_table`.
  For a list of measurements that is never edited, report the largest value inside each of many requested windows between two positions, both included.

- **Common divisor ranges** (`range_gcd_queries`); main technique: `sparse_table`.
  Answer many inclusive range greatest-common-divisor queries on an immutable positive integer array.

- **Where is the lowest** (`lowest_position_queries`); main technique: `sparse_table`.
  Answer many queries for the leftmost index of the minimum value inside an inclusive range of an immutable array.

- **Steady windows** (`steady_window_check`); main technique: `sparse_table`.
  For many inclusive ranges of an immutable array, decide whether the range maximum minus the range minimum is at most D.

- **Shared flags** (`range_and_queries`); main technique: `sparse_table`.
  Answer many inclusive range bitwise AND queries on an immutable integer array.

**Review note:** Static idempotent range query. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_flag_union (train)

**Query:** Archived records each carry a bit mask of permissions. Many questions ask which permission bits appear in at least one record of a range.

**Normalized task:** Many range bitwise-OR queries on an unchanging integer array.

**Relevant records:**

- **Coldest stretch lookups** (`lowest_reading_queries`); main technique: `sparse_table`.
  Given an immutable numeric array, answer many inclusive contiguous range-minimum queries.

- **Tallest wave lookups** (`tallest_wave_lookup`); main technique: `sparse_table`.
  For a list of measurements that is never edited, report the largest value inside each of many requested windows between two positions, both included.

- **Common divisor ranges** (`range_gcd_queries`); main technique: `sparse_table`.
  Answer many inclusive range greatest-common-divisor queries on an immutable positive integer array.

- **Where is the lowest** (`lowest_position_queries`); main technique: `sparse_table`.
  Answer many queries for the leftmost index of the minimum value inside an inclusive range of an immutable array.

- **Steady windows** (`steady_window_check`); main technique: `sparse_table`.
  For many inclusive ranges of an immutable array, decide whether the range maximum minus the range minimum is at most D.

- **Shared flags** (`range_and_queries`); main technique: `sparse_table`.
  Answer many inclusive range bitwise AND queries on an immutable integer array.

**Review note:** OR is idempotent; same sparse-table idea. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_drone_energy (train)

**Query:** Drones fly between hubs along one-way corridors, each using a nonnegative amount of energy. Find the least energy needed to reach every hub from the base.

**Normalized task:** Single-source minimum path weights from one vertex in a directed graph with nonnegative weights.

**Relevant records:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

- **Single source shortest path, non-negative weights** (`kattis_shortestpath1`); main technique: `dijkstra`.
  Given a directed graph with non-negative integer edge weights and a source vertex, answer many queries for the minimum total weight path from the source to a target vertex, or report it unreachable.

- **Get Shorty** (`kattis_getshorty`); main technique: `dijkstra`.
  Given an undirected graph whose edges carry multiplicative factors in [0, 1], find the path from the first to the last vertex that maximizes the product of edge factors.

- **Nearest hospital** (`nearest_hospital`); main technique: `dijkstra`.
  Given an undirected graph with nonnegative edge weights and a set of source vertices, compute for every vertex the minimum path weight from any source.

- **Refuelling road trip** (`cheapest_refuel_trip`); main technique: `dijkstra`.
  Find a minimum-cost path in a state graph whose states are (vertex, fuel level) with nonnegative transition costs for buying one unit or traversing an edge, from a start state to any state at the target vertex.

- **Least effort hike** (`least_effort_hike`); main technique: `dijkstra`.
  On a grid with nonnegative cell entry costs and four-directional moves, find the minimum total cost path between two corner cells.

- **Counting fastest routes** (`count_fastest_routes`); main technique: `dijkstra`.
  In a directed graph with positive edge weights, compute the minimum path weight from a source to a target and the number of distinct minimum-weight paths modulo a given modulus.

- **One discount coupon** (`half_price_coupon`); main technique: `dijkstra`.
  In a directed graph with nonnegative weights, find a minimum-cost path from source to target where the weight of at most one chosen edge is halved, rounding down.

**Review note:** Nonnegative single-source shortest paths. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_terrain_crossing (train)

**Query:** Each cell of a terrain map has a nonnegative crossing time. Find the fastest way from the start cell to the goal cell moving to side neighbours.

**Normalized task:** Minimum total cost path between two cells of a grid with nonnegative per-cell costs.

**Relevant records:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

- **Single source shortest path, non-negative weights** (`kattis_shortestpath1`); main technique: `dijkstra`.
  Given a directed graph with non-negative integer edge weights and a source vertex, answer many queries for the minimum total weight path from the source to a target vertex, or report it unreachable.

- **Get Shorty** (`kattis_getshorty`); main technique: `dijkstra`.
  Given an undirected graph whose edges carry multiplicative factors in [0, 1], find the path from the first to the last vertex that maximizes the product of edge factors.

- **Nearest hospital** (`nearest_hospital`); main technique: `dijkstra`.
  Given an undirected graph with nonnegative edge weights and a set of source vertices, compute for every vertex the minimum path weight from any source.

- **Refuelling road trip** (`cheapest_refuel_trip`); main technique: `dijkstra`.
  Find a minimum-cost path in a state graph whose states are (vertex, fuel level) with nonnegative transition costs for buying one unit or traversing an edge, from a start state to any state at the target vertex.

- **Least effort hike** (`least_effort_hike`); main technique: `dijkstra`.
  On a grid with nonnegative cell entry costs and four-directional moves, find the minimum total cost path between two corner cells.

- **Counting fastest routes** (`count_fastest_routes`); main technique: `dijkstra`.
  In a directed graph with positive edge weights, compute the minimum path weight from a source to a target and the number of distinct minimum-weight paths modulo a given modulus.

- **One discount coupon** (`half_price_coupon`); main technique: `dijkstra`.
  In a directed graph with nonnegative weights, find a minimum-cost path from source to target where the weight of at most one chosen edge is halved, rounding down.

**Review note:** Grid Dijkstra variant. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 10

### tr_rebate_transfers (train)

**Query:** Moving money between accounts costs a fee, and some moves pay a rebate instead. Decide whether some loop of moves earns money without limit.

**Normalized task:** Detect a negative-weight cycle in a directed graph with signed edge weights.

**Relevant records:**

- **Routes with rebates** (`rebate_routes`); main technique: `bellman_ford`.
  Compute single-source minimum path costs in a directed graph whose edge weights may be negative, or report a reachable negative-weight cycle.

- **Arbitrage alarm** (`arbitrage_alarm`); main technique: `bellman_ford`.
  Decide whether a directed graph with possibly negative edge weights contains a negative-weight cycle.

- **Single source shortest path, negative weights** (`kattis_shortestpath3`); main technique: `bellman_ford`.
  Given a directed graph with possibly negative edge weights and a source vertex, answer queries for the minimum path weight to a target, reporting unreachable targets and targets reachable through a negative-weight cycle as unbounded below.

- **Timing constraints** (`schedule_constraints`); main technique: `bellman_ford`.
  Given constraints x_j - x_i <= c with integer c possibly negative, decide feasibility by detecting a negative-weight cycle in the constraint graph and output a feasible assignment if one exists.

- **Exchange loop profit** (`exchange_loop`); main technique: `bellman_ford`.
  Given a directed graph with positive multiplicative edge rates, decide whether a cycle exists whose rate product exceeds one, equivalently a negative cycle under negated logarithmic weights.

- **Energy portals** (`energy_portals`); main technique: `bellman_ford`.
  Compute single-source minimum path weights in a directed graph with signed edge weights, labelling targets that can be reached through a negative-weight cycle as unbounded below.

- **Endless score** (`endless_score`); main technique: `bellman_ford`.
  In a directed graph with signed weights, find the maximum path weight from vertex 1 to vertex N, or report unbounded if a positive-weight cycle lies on some path between them.

**Review note:** Negative cycle detection. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_ski_energy (train)

**Query:** Lifts cost energy and downhill runs give energy back. From the base station, find the least energy needed to reach each station, flagging stations where it is unbounded.

**Normalized task:** Single-source shortest paths with signed directed edge weights, reporting targets affected by negative cycles.

**Relevant records:**

- **Routes with rebates** (`rebate_routes`); main technique: `bellman_ford`.
  Compute single-source minimum path costs in a directed graph whose edge weights may be negative, or report a reachable negative-weight cycle.

- **Arbitrage alarm** (`arbitrage_alarm`); main technique: `bellman_ford`.
  Decide whether a directed graph with possibly negative edge weights contains a negative-weight cycle.

- **Single source shortest path, negative weights** (`kattis_shortestpath3`); main technique: `bellman_ford`.
  Given a directed graph with possibly negative edge weights and a source vertex, answer queries for the minimum path weight to a target, reporting unreachable targets and targets reachable through a negative-weight cycle as unbounded below.

- **Timing constraints** (`schedule_constraints`); main technique: `bellman_ford`.
  Given constraints x_j - x_i <= c with integer c possibly negative, decide feasibility by detecting a negative-weight cycle in the constraint graph and output a feasible assignment if one exists.

- **Exchange loop profit** (`exchange_loop`); main technique: `bellman_ford`.
  Given a directed graph with positive multiplicative edge rates, decide whether a cycle exists whose rate product exceeds one, equivalently a negative cycle under negated logarithmic weights.

- **Energy portals** (`energy_portals`); main technique: `bellman_ford`.
  Compute single-source minimum path weights in a directed graph with signed edge weights, labelling targets that can be reached through a negative-weight cycle as unbounded below.

- **Endless score** (`endless_score`); main technique: `bellman_ford`.
  In a directed graph with signed weights, find the maximum path weight from vertex 1 to vertex N, or report unbounded if a positive-weight cycle lies on some path between them.

**Review note:** Signed weights with unbounded targets. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_ferry_tolls (train)

**Query:** Roads between towns each charge one toll, but some links are free ferries. Find the fewest tolls from town A to town B.

**Normalized task:** Shortest path when every edge weight is zero or one.

**Relevant records:**

- **Free and paid corridors** (`free_and_paid_links`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two vertices of a directed graph where every edge weight is either zero or one.

- **Wall breaker** (`wall_breaker`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two grid cells where entering an open cell costs zero and entering a blocked cell costs one.

- **Reversing one-way streets** (`reverse_to_reach`); main technique: `zero_one_bfs`.
  Given a directed graph, find the minimum number of edges to traverse against their direction on a path from vertex 1 to vertex N, using cost zero forward and cost one backward.

- **Arrow grid** (`arrow_grid`); main technique: `zero_one_bfs`.
  On a grid where each cell has a preferred direction, moving in that direction costs zero and any other four-directional move costs one; find the minimum cost between two corner cells.

- **Fewest line changes** (`line_changes`); main technique: `zero_one_bfs`.
  Model (station, line) states where moving along the same line costs zero and changing line at a station costs one; find the minimum cost between two stations.

- **Free doubling** (`double_or_increment`); main technique: `zero_one_bfs`.
  In an implicit graph on integers up to a bound, an edge from x to 2x costs zero and from x to x+1 costs one; find the minimum cost from S to T.

- **Free tunnels** (`free_tunnels`); main technique: `zero_one_bfs`.
  In an undirected graph whose edges have weight zero or one, find the minimum path weight between two vertices.

**Review note:** 0/1 weights. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_locked_doors (train)

**Query:** In a maze, walking through open corridors is free but passing a locked door uses up one key. Find the fewest keys needed to reach the exit.

**Normalized task:** Minimum cost grid path where entering some cells costs one and others cost zero.

**Relevant records:**

- **Free and paid corridors** (`free_and_paid_links`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two vertices of a directed graph where every edge weight is either zero or one.

- **Wall breaker** (`wall_breaker`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two grid cells where entering an open cell costs zero and entering a blocked cell costs one.

- **Reversing one-way streets** (`reverse_to_reach`); main technique: `zero_one_bfs`.
  Given a directed graph, find the minimum number of edges to traverse against their direction on a path from vertex 1 to vertex N, using cost zero forward and cost one backward.

- **Arrow grid** (`arrow_grid`); main technique: `zero_one_bfs`.
  On a grid where each cell has a preferred direction, moving in that direction costs zero and any other four-directional move costs one; find the minimum cost between two corner cells.

- **Fewest line changes** (`line_changes`); main technique: `zero_one_bfs`.
  Model (station, line) states where moving along the same line costs zero and changing line at a station costs one; find the minimum cost between two stations.

- **Free doubling** (`double_or_increment`); main technique: `zero_one_bfs`.
  In an implicit graph on integers up to a bound, an edge from x to 2x costs zero and from x to x+1 costs one; find the minimum cost from S to T.

- **Free tunnels** (`free_tunnels`); main technique: `zero_one_bfs`.
  In an undirected graph whose edges have weight zero or one, find the minimum path weight between two vertices.

**Review note:** 0/1 weights on a grid. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_warehouse_robot (train)

**Query:** A robot moves one cell at a time in a warehouse grid where shelves block cells. Find the fewest moves to reach the charging dock.

**Normalized task:** Fewest unit moves between two cells of a grid with blocked cells.

**Relevant records:**

- **Fewest maze moves** (`maze_steps`); main technique: `bfs`.
  Find the shortest path length between two cells of a grid with obstacles and four unit-cost movement directions.

- **Grid** (`kattis_grid`); main technique: `bfs`.
  Given a grid where each cell digit k allows a move exactly k cells up, down, left or right within bounds, find the minimum number of moves from the top-left to the bottom-right cell, or report impossible.

- **Knight crossing** (`knight_hops`); main technique: `bfs`.
  On an N by N board, find the minimum number of knight moves from a start square to a target square.

- **Spreading wildfire** (`wildfire_spread`); main technique: `bfs`.
  Given a grid with several source cells, compute for every passable cell the minimum number of four-directional unit steps from the nearest source, or report it unreachable.

**Review note:** Unit-cost grid BFS. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_water_jugs (train)

**Query:** Two jugs of capacities A and B can be filled, emptied or poured into each other. Find the fewest operations to measure exactly C litres.

**Normalized task:** Fewest moves between states of an implicit unweighted state graph.

**Relevant records:**

- **Smallest spelling journey** (`word_transform`); main technique: `bfs`.
  Find a minimum number of edges between two vertices in an implicit unweighted graph where equal-length dictionary words are adjacent if one character differs.

- **Four-dial padlock** (`dial_lock`); main technique: `bfs`.
  States are four-digit strings; one step changes one digit by plus or minus one modulo ten; some states are forbidden. Find the minimum number of steps between two states or report impossible.

**Review note:** Implicit-state BFS. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 11

### tr_exam_sessions (train)

**Query:** Each exam goes into the morning or afternoon session, and pairs of exams sharing a student must be in different sessions. Decide whether this is possible.

**Normalized task:** Decide whether a conflict graph can be two-colored.

**Relevant records:**

- **Two rival teams** (`two_team_split`); main technique: `bfs`.
  Decide whether an undirected graph is bipartite, two-coloring vertices so no edge joins equal colors.

- **Two banquet tables** (`two_tables`); main technique: `bfs`.
  Given an undirected graph, assign each vertex one of two labels so that every edge connects different labels, or report that no such labeling exists.

**Review note:** Bipartite check. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_cable_networks (train)

**Query:** Cables are added between computers one at a time. After each cable, report how many separate networks exist.

**Normalized task:** Number of connected components after each edge insertion.

**Relevant records:**

- **Online friendship groups** (`friend_components`); main technique: `disjoint_set_union`.
  Maintain the number of connected components of an undirected graph under edge insertions only, starting with isolated vertices.

- **Redundant cable count** (`road_redundancy`); main technique: `disjoint_set_union`.
  For each inserted undirected edge, determine whether its endpoints were in the same connected component before insertion; count redundant edges.

- **Union-Find** (`kattis_unionfind`); main technique: `disjoint_set_union`.
  Given N elements initially in singleton sets and an online sequence of operations, merge the sets containing two elements or answer whether two elements are in the same set.

- **Largest alliance** (`largest_alliance`); main technique: `disjoint_set_union`.
  Under online union operations on initially singleton sets, report the maximum set size after each union.

- **Closing bridges** (`bridge_closures`); main technique: `disjoint_set_union`.
  Given an undirected graph and an order in which all edges are deleted, report the number of connected components after each deletion by processing insertions in reverse with union-find.

- **Equal and unequal** (`equation_check`); main technique: `disjoint_set_union`.
  Given equality and inequality constraints between variables, decide satisfiability by merging equal variables and checking that no inequality joins two variables in the same set.

- **Parity claims** (`parity_claims`); main technique: `disjoint_set_union`.
  Process parity relations between prefix positions online with union-find storing parity to the root, and report the first relation inconsistent with previous ones.

- **Merging accounts** (`merge_accounts`); main technique: `disjoint_set_union`.
  Given lists of identifiers, merge lists that share an identifier transitively and count the resulting groups.

**Review note:** Incremental components. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_redundant_requests (train)

**Query:** Friend requests are accepted in order. Count how many requests joined two people who were already linked through friends.

**Normalized task:** Count edge insertions whose endpoints were already connected.

**Relevant records:**

- **Online friendship groups** (`friend_components`); main technique: `disjoint_set_union`.
  Maintain the number of connected components of an undirected graph under edge insertions only, starting with isolated vertices.

- **Redundant cable count** (`road_redundancy`); main technique: `disjoint_set_union`.
  For each inserted undirected edge, determine whether its endpoints were in the same connected component before insertion; count redundant edges.

- **Union-Find** (`kattis_unionfind`); main technique: `disjoint_set_union`.
  Given N elements initially in singleton sets and an online sequence of operations, merge the sets containing two elements or answer whether two elements are in the same set.

- **Largest alliance** (`largest_alliance`); main technique: `disjoint_set_union`.
  Under online union operations on initially singleton sets, report the maximum set size after each union.

- **Closing bridges** (`bridge_closures`); main technique: `disjoint_set_union`.
  Given an undirected graph and an order in which all edges are deleted, report the number of connected components after each deletion by processing insertions in reverse with union-find.

- **Equal and unequal** (`equation_check`); main technique: `disjoint_set_union`.
  Given equality and inequality constraints between variables, decide satisfiability by merging equal variables and checking that no inequality joins two variables in the same set.

- **Parity claims** (`parity_claims`); main technique: `disjoint_set_union`.
  Process parity relations between prefix positions online with union-find storing parity to the root, and report the first relation inconsistent with previous ones.

- **Merging accounts** (`merge_accounts`); main technique: `disjoint_set_union`.
  Given lists of identifiers, merge lists that share an identifier transitively and count the resulting groups.

**Review note:** Redundant edges with union-find. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_village_roads (train)

**Query:** Roads can be built between pairs of villages at known costs. Connect all villages as cheaply as possible.

**Normalized task:** Minimum total weight edge set connecting all vertices of a weighted undirected graph.

**Relevant records:**

- **Cheapest cable network** (`cable_network`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with minimum total edge weight.

- **Gentlest longest cable** (`bottleneck_cables`); main technique: `minimum_spanning_tree`.
  Connect all vertices of a weighted undirected graph while minimizing the maximum chosen edge weight.

- **Minimum Spanning Tree** (`kattis_minspantree`); main technique: `minimum_spanning_tree`.
  Given an undirected graph with integer edge weights, choose edges connecting all vertices with minimum total weight and list them, or report that no connecting set exists.

- **Lost Map** (`kattis_lostmap`); main technique: `minimum_spanning_tree`.
  Given a symmetric matrix of pairwise path distances known to come from a weighted tree, output n−1 edges of a tree that reproduces all the distances.

- **Wells and pipes** (`wells_and_pipes`); main technique: `minimum_spanning_tree`.
  Minimize total cost to connect all vertices where each vertex may instead pay its own activation cost, by adding a virtual vertex with those costs as edges and taking a minimum spanning tree.

- **Wiring terminals** (`manhattan_wiring`); main technique: `minimum_spanning_tree`.
  Given integer grid coordinates of N terminals, find the minimum total Manhattan length of links forming a connected network over all terminals, using a dense-graph spanning tree.

- **Strongest backbone** (`strongest_backbone`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with maximum total weight.

- **Contracted links** (`must_use_links`); main technique: `minimum_spanning_tree`.
  Find a minimum total weight connected spanning subgraph of a weighted undirected graph that must contain a given set of edges.

- **Spacing clusters** (`k_clusters`); main technique: `minimum_spanning_tree`.
  Partition points into K nonempty clusters maximizing the minimum distance between points of different clusters, by stopping a Kruskal merge at K components.

**Review note:** Spanning tree. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_radio_links (train)

**Query:** Outposts are linked by radio, and longer links are less reliable. Connect all outposts while keeping the longest link used as short as possible.

**Normalized task:** Connect all vertices minimizing the maximum edge weight used.

**Relevant records:**

- **Cheapest cable network** (`cable_network`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with minimum total edge weight.

- **Gentlest longest cable** (`bottleneck_cables`); main technique: `minimum_spanning_tree`.
  Connect all vertices of a weighted undirected graph while minimizing the maximum chosen edge weight.

- **Minimum Spanning Tree** (`kattis_minspantree`); main technique: `minimum_spanning_tree`.
  Given an undirected graph with integer edge weights, choose edges connecting all vertices with minimum total weight and list them, or report that no connecting set exists.

- **Lost Map** (`kattis_lostmap`); main technique: `minimum_spanning_tree`.
  Given a symmetric matrix of pairwise path distances known to come from a weighted tree, output n−1 edges of a tree that reproduces all the distances.

- **Wells and pipes** (`wells_and_pipes`); main technique: `minimum_spanning_tree`.
  Minimize total cost to connect all vertices where each vertex may instead pay its own activation cost, by adding a virtual vertex with those costs as edges and taking a minimum spanning tree.

- **Wiring terminals** (`manhattan_wiring`); main technique: `minimum_spanning_tree`.
  Given integer grid coordinates of N terminals, find the minimum total Manhattan length of links forming a connected network over all terminals, using a dense-graph spanning tree.

- **Strongest backbone** (`strongest_backbone`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with maximum total weight.

- **Contracted links** (`must_use_links`); main technique: `minimum_spanning_tree`.
  Find a minimum total weight connected spanning subgraph of a weighted undirected graph that must contain a given set of edges.

- **Spacing clusters** (`k_clusters`); main technique: `minimum_spanning_tree`.
  Partition points into K nonempty clusters maximizing the minimum distance between points of different clusters, by stopping a Kruskal merge at K components.

**Review note:** Bottleneck spanning tree variant. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_recipe_steps (train)

**Query:** A recipe lists rules of the form 'step A must happen before step B'. Produce a valid order of steps or report that the rules are circular.

**Normalized task:** Order vertices so every directed edge goes forward, or detect a cycle.

**Relevant records:**

- **Valid build order** (`build_order`); main technique: `topological_sorting`.
  Given a directed prerequisite graph, produce a vertex ordering respecting every edge or report that no such ordering exists.

- **Minimum parallel semesters** (`course_layers`); main technique: `topological_sorting`.
  Given directed prerequisite edges and unit-duration vertices executable in parallel, minimize completion layers with prerequisites strictly earlier; detect cycles.

- **Smallest valid order** (`smallest_order`); main technique: `topological_sorting`.
  Output the lexicographically smallest ordering of vertices that respects all directed edges, or report that a cycle prevents any ordering.

- **Unknown alphabet** (`alien_dictionary`); main technique: `topological_sorting`.
  Derive precedence edges between symbols from adjacent words in a sorted list and find an ordering of symbols consistent with them, or detect a contradiction.

- **Longest project chain** (`longest_chain_dag`); main technique: `topological_sorting`.
  In a directed acyclic graph with vertex durations, compute the maximum total duration over all paths by processing vertices in dependency order.

- **Only one order?** (`unique_order`); main technique: `topological_sorting`.
  Decide whether a directed graph has no valid vertex ordering, exactly one, or more than one, by checking whether the zero in-degree queue ever holds two vertices.

- **Deadlock check** (`deadlock_check`); main technique: `topological_sorting`.
  Decide whether a directed graph contains a cycle.

**Review note:** Topological order. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 12

### tr_package_installs (train)

**Query:** Software packages depend on other packages. Find an installation order, or report a circular dependency.

**Normalized task:** Find an ordering respecting dependency edges, detecting cycles.

**Relevant records:**

- **Valid build order** (`build_order`); main technique: `topological_sorting`.
  Given a directed prerequisite graph, produce a vertex ordering respecting every edge or report that no such ordering exists.

- **Minimum parallel semesters** (`course_layers`); main technique: `topological_sorting`.
  Given directed prerequisite edges and unit-duration vertices executable in parallel, minimize completion layers with prerequisites strictly earlier; detect cycles.

- **Smallest valid order** (`smallest_order`); main technique: `topological_sorting`.
  Output the lexicographically smallest ordering of vertices that respects all directed edges, or report that a cycle prevents any ordering.

- **Unknown alphabet** (`alien_dictionary`); main technique: `topological_sorting`.
  Derive precedence edges between symbols from adjacent words in a sorted list and find an ordering of symbols consistent with them, or detect a contradiction.

- **Longest project chain** (`longest_chain_dag`); main technique: `topological_sorting`.
  In a directed acyclic graph with vertex durations, compute the maximum total duration over all paths by processing vertices in dependency order.

- **Only one order?** (`unique_order`); main technique: `topological_sorting`.
  Decide whether a directed graph has no valid vertex ordering, exactly one, or more than one, by checking whether the zero in-degree queue ever holds two vertices.

- **Deadlock check** (`deadlock_check`); main technique: `topological_sorting`.
  Decide whether a directed graph contains a cycle.

**Review note:** Topological order. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_forest_count (train)

**Query:** On a map, tree cells that touch side by side form one forest. Count the forests.

**Normalized task:** Count four-directionally connected components of marked cells.

**Relevant records:**

- **Counting islands** (`island_count`); main technique: `flood_fill`.
  Count connected components of marked cells in a grid under four-directional adjacency.

- **Paint bucket** (`paint_bucket`); main technique: `flood_fill`.
  Recolour the connected region of equal-valued grid cells containing a start cell under four-directional adjacency.

- **Counting Stars** (`kattis_countingstars`); main technique: `flood_fill`.
  Given a character grid, count the connected components of one cell type under four-directional adjacency.

- **Largest oil field** (`largest_oil_field`); main technique: `flood_fill`.
  Find the largest connected component size among marked grid cells under eight-directional adjacency.

- **Capturing territory** (`surrounded_regions`); main technique: `flood_fill`.
  Mark every connected region of open grid cells that does not touch the border, under four-directional adjacency, by flood filling from border cells first.

- **Distinct island shapes** (`distinct_islands`); main technique: `flood_fill`.
  Count connected components of marked grid cells, under four-directional adjacency, that are distinct up to translation.

- **Colour patches** (`colour_patches`); main technique: `flood_fill`.
  Count maximal four-directionally connected groups of equal-valued cells in a grid where every cell has a value.

- **Inland lakes** (`inland_lakes`); main technique: `flood_fill`.
  Count four-directionally connected components of water cells that contain no border cell.

**Review note:** Component counting on a grid. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_bucket_tool (train)

**Query:** Clicking a pixel recolours every pixel of the same colour connected to it through side neighbours. Simulate the click.

**Normalized task:** Recolour the four-directionally connected equal-value region containing a start cell.

**Relevant records:**

- **Counting islands** (`island_count`); main technique: `flood_fill`.
  Count connected components of marked cells in a grid under four-directional adjacency.

- **Paint bucket** (`paint_bucket`); main technique: `flood_fill`.
  Recolour the connected region of equal-valued grid cells containing a start cell under four-directional adjacency.

- **Counting Stars** (`kattis_countingstars`); main technique: `flood_fill`.
  Given a character grid, count the connected components of one cell type under four-directional adjacency.

- **Largest oil field** (`largest_oil_field`); main technique: `flood_fill`.
  Find the largest connected component size among marked grid cells under eight-directional adjacency.

- **Capturing territory** (`surrounded_regions`); main technique: `flood_fill`.
  Mark every connected region of open grid cells that does not touch the border, under four-directional adjacency, by flood filling from border cells first.

- **Distinct island shapes** (`distinct_islands`); main technique: `flood_fill`.
  Count connected components of marked grid cells, under four-directional adjacency, that are distinct up to translation.

- **Colour patches** (`colour_patches`); main technique: `flood_fill`.
  Count maximal four-directionally connected groups of equal-valued cells in a grid where every cell has a value.

- **Inland lakes** (`inland_lakes`); main technique: `flood_fill`.
  Count four-directionally connected components of water cells that contain no border cell.

**Review note:** Flood fill. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_improving_scores (train)

**Query:** A student's exam scores are listed in order. Find the longest selection of exams, in order but not necessarily consecutive, whose scores strictly improve.

**Normalized task:** Longest strictly increasing subsequence length.

**Relevant records:**

- **Longest rising readings** (`rising_readings`); main technique: `longest_increasing_subsequence`.
  Find the maximum length strictly increasing subsequence of a numeric sequence; chosen positions need not be contiguous.

- **Longest nesting chain** (`envelope_chain`); main technique: `longest_increasing_subsequence`.
  Find a longest chain of two-dimensional pairs with both coordinates strictly increasing; equal coordinates cannot nest.

- **Longest Increasing Subsequence** (`kattis_longincsubseq`); main technique: `longest_increasing_subsequence`.
  Given an integer sequence, find the maximum length of a strictly increasing subsequence, not necessarily contiguous, and reconstruct the indices of one optimal subsequence.

- **Fewest removals** (`fewest_removals_sorted`); main technique: `longest_increasing_subsequence`.
  Compute the minimum number of deletions making a sequence strictly increasing, equal to its length minus the longest increasing subsequence length.

- **Counting best climbs** (`count_best_climbs`); main technique: `longest_increasing_subsequence`.
  Count the number of strictly increasing subsequences of maximum length, not necessarily contiguous.

- **Steady growth** (`non_decreasing_chain`); main technique: `longest_increasing_subsequence`.
  Find the maximum length non-decreasing subsequence of a sequence, not necessarily contiguous.

- **Mountain lineup** (`mountain_subsequence`); main technique: `longest_increasing_subsequence`.
  Find the longest subsequence that strictly increases and then strictly decreases, combining increasing subsequence lengths from both ends.

**Review note:** LIS. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_shelf_removals (train)

**Query:** Remove the fewest books from a shelf so that the remaining heights strictly increase from left to right.

**Normalized task:** Minimum deletions leaving a strictly increasing sequence.

**Relevant records:**

- **Longest rising readings** (`rising_readings`); main technique: `longest_increasing_subsequence`.
  Find the maximum length strictly increasing subsequence of a numeric sequence; chosen positions need not be contiguous.

- **Longest nesting chain** (`envelope_chain`); main technique: `longest_increasing_subsequence`.
  Find a longest chain of two-dimensional pairs with both coordinates strictly increasing; equal coordinates cannot nest.

- **Longest Increasing Subsequence** (`kattis_longincsubseq`); main technique: `longest_increasing_subsequence`.
  Given an integer sequence, find the maximum length of a strictly increasing subsequence, not necessarily contiguous, and reconstruct the indices of one optimal subsequence.

- **Fewest removals** (`fewest_removals_sorted`); main technique: `longest_increasing_subsequence`.
  Compute the minimum number of deletions making a sequence strictly increasing, equal to its length minus the longest increasing subsequence length.

- **Counting best climbs** (`count_best_climbs`); main technique: `longest_increasing_subsequence`.
  Count the number of strictly increasing subsequences of maximum length, not necessarily contiguous.

- **Steady growth** (`non_decreasing_chain`); main technique: `longest_increasing_subsequence`.
  Find the maximum length non-decreasing subsequence of a sequence, not necessarily contiguous.

- **Mountain lineup** (`mountain_subsequence`); main technique: `longest_increasing_subsequence`.
  Find the longest subsequence that strictly increases and then strictly decreases, combining increasing subsequence lengths from both ends.

**Review note:** LIS complement. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_hiker_pack (train)

**Query:** A hiker chooses gear items, each at most once, with given weights and usefulness, without exceeding a weight limit. Maximize usefulness.

**Normalized task:** 0/1 selection maximizing value under a capacity.

**Relevant records:**

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

- **Knapsack** (`kattis_knapsack`); main technique: `knapsack`.
  Given a capacity and items with integer weights and values, select a subset, each item at most once, with total weight at most the capacity maximizing total value, and output the chosen items.

- **Fair split** (`equal_halves`); main technique: `knapsack`.
  Decide whether a multiset of positive integers can be partitioned into two subsets of equal sum.

- **Plus or minus** (`plus_minus_target`); main technique: `knapsack`.
  Count assignments of signs to integers achieving a target sum, by counting subsets with a derived exact sum using each element at most once.

- **Weight and volume** (`two_limit_pack`); main technique: `knapsack`.
  Select a subset of items, each used at most once, maximizing value subject to two independent capacity limits.

**Review note:** 0/1 knapsack. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 13

### tr_exact_gift_budget (train)

**Query:** Can a set of different gifts, each bought at most once, cost exactly the gift card amount?

**Normalized task:** Decide whether a subset of positive prices sums exactly to a target.

**Relevant records:**

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

- **Knapsack** (`kattis_knapsack`); main technique: `knapsack`.
  Given a capacity and items with integer weights and values, select a subset, each item at most once, with total weight at most the capacity maximizing total value, and output the chosen items.

- **Fair split** (`equal_halves`); main technique: `knapsack`.
  Decide whether a multiset of positive integers can be partitioned into two subsets of equal sum.

- **Plus or minus** (`plus_minus_target`); main technique: `knapsack`.
  Count assignments of signs to integers achieving a target sum, by counting subsets with a derived exact sum using each element at most once.

- **Weight and volume** (`two_limit_pack`); main technique: `knapsack`.
  Select a subset of items, each used at most once, maximizing value subject to two independent capacity limits.

**Review note:** Subset sum. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_merged_slogan (train)

**Query:** A designer wants the shortest slogan that still contains two given brand names as letter sequences in order, with other letters allowed in between.

**Normalized task:** Shortest string containing two given strings as subsequences.

**Relevant records:**

- **Shared melody** (`shared_melody`); main technique: `dynamic_programming`.
  Compute the length of the longest common subsequence of two sequences; matched positions need not be contiguous.

- **Fewest text edits** (`edit_sequence`); main technique: `dynamic_programming`.
  Compute the minimum number of unit-cost insertions, deletions, and substitutions transforming one finite character sequence into another.

- **Mirror subsequence** (`mirror_subsequence`); main technique: `dynamic_programming`.
  Compute the length of the longest palindromic subsequence of a string using a two-index table over the string and its reverse.

- **Delete to match** (`delete_to_match`); main technique: `dynamic_programming`.
  Compute the minimum total deletions making two strings equal, equal to the sum of lengths minus twice their longest common subsequence.

- **Shortest merged word** (`shortest_merge_word`); main technique: `dynamic_programming`.
  Compute the shortest common supersequence of two strings via a longest-common-subsequence table.

**Review note:** Shortest common supersequence uses the same two-sequence table. Rewritten from a draft that paraphrased the test query common_genes. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_typo_distance (train)

**Query:** Find the fewest single-letter insertions, deletions or replacements that turn one word into another.

**Normalized task:** Minimum edit operations between two strings.

**Relevant records:**

- **Shared melody** (`shared_melody`); main technique: `dynamic_programming`.
  Compute the length of the longest common subsequence of two sequences; matched positions need not be contiguous.

- **Fewest text edits** (`edit_sequence`); main technique: `dynamic_programming`.
  Compute the minimum number of unit-cost insertions, deletions, and substitutions transforming one finite character sequence into another.

- **Mirror subsequence** (`mirror_subsequence`); main technique: `dynamic_programming`.
  Compute the length of the longest palindromic subsequence of a string using a two-index table over the string and its reverse.

- **Delete to match** (`delete_to_match`); main technique: `dynamic_programming`.
  Compute the minimum total deletions making two strings equal, equal to the sum of lengths minus twice their longest common subsequence.

- **Shortest merged word** (`shortest_merge_word`); main technique: `dynamic_programming`.
  Compute the shortest common supersequence of two strings via a longest-common-subsequence table.

**Review note:** Edit distance is the same two-sequence table. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_hall_rentals (train)

**Query:** A concert hall receives rental requests with start, end and fee. Accept non-overlapping requests to maximize income.

**Normalized task:** Maximum total weight of pairwise nonoverlapping weighted intervals.

**Relevant records:**

- **Most profitable bookings** (`paid_bookings`); main technique: `dynamic_programming`.
  Select pairwise nonoverlapping half-open intervals, each with a nonnegative value, maximizing the total value of the selected intervals.

- **Freelance gigs** (`gig_schedule`); main technique: `dynamic_programming`.
  Choose a set of nonoverlapping weighted intervals maximizing total weight, sorting by end time and finding the latest compatible interval.

**Review note:** Weighted interval scheduling. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_conference_talks (train)

**Query:** Attend as many talks as possible at a conference where no two attended talks overlap.

**Normalized task:** Maximum number of pairwise nonoverlapping intervals.

**Relevant records:**

- **Largest meeting selection** (`meeting_schedule`); main technique: `sorting_intervals`.
  Select a maximum cardinality subset of half-open intervals with no overlapping interiors.

- **Fewest arrows** (`fewest_arrows`); main technique: `sorting_intervals`.
  Find the minimum number of points such that every closed interval contains at least one point.

- **Clearing overlaps** (`remove_overlaps`); main technique: `sorting_intervals`.
  Find the minimum number of half-open intervals to delete so that the rest are pairwise nonoverlapping.

**Review note:** Earliest-end greedy. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_vacation_merge (train)

**Query:** Employees submitted vacation periods that may overlap. Merge them into a clean sorted list of disjoint periods.

**Normalized task:** Merge overlapping intervals into their union.

**Relevant records:**

- **Compact painted coverage** (`merge_coverage`); main technique: `sorting_intervals`.
  Given closed intervals, merge all intersecting intervals and output their union as sorted disjoint intervals.

- **Insert a booking** (`insert_booking`); main technique: `sorting_intervals`.
  Insert one interval into a sorted list of disjoint intervals and merge overlapping intervals.

**Review note:** Interval merging. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 14

### tr_unique_playlist (train)

**Query:** Find the longest stretch of consecutive songs in a playlist with no song repeated.

**Normalized task:** Longest contiguous window with all distinct values.

**Relevant records:**

- **Longest fresh run** (`fresh_letters`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing no repeated character.

- **Shortest complete badge run** (`distinct_badges`); main technique: `sliding_window`.
  Find a minimum length contiguous sequence segment containing at least one occurrence of each required symbol; irrelevant and repeated symbols are allowed.

- **Few kinds in a row** (`few_kinds_streak`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing at most K distinct characters.

- **Repairing gaps** (`flip_k_zeros`); main technique: `sliding_window`.
  Find the maximum length contiguous subarray of a binary array containing at most K zeros.

**Review note:** Counting window. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_cost_budget_run (train)

**Query:** Daily costs are positive. Find the longest run of consecutive days whose total cost stays within a budget.

**Normalized task:** Longest contiguous subarray of positive values with sum at most a budget.

**Relevant records:**

- **Longest affordable visit streak** (`bounded_positive_segment`); main technique: `sliding_window`.
  Given positive array values and a budget, find the maximum length contiguous subarray with sum at most the budget.

- **Reach the quota** (`shortest_sum_reach`); main technique: `sliding_window`.
  Given positive array values and a threshold S, find the minimum length contiguous subarray with sum at least S, or report none.

**Review note:** Sum window. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_gift_card_pair (train)

**Query:** Item prices are listed in no particular order. Find two different items whose prices add up exactly to a gift card value.

**Normalized task:** Two distinct indices in an unsorted array summing to a target.

**Relevant records:**

- **Two receipts that match** (`matching_receipts`); main technique: `hash_map`.
  Given an unsorted integer array and a target, find two distinct positions whose values sum exactly to the target.

- **Pairs with a set price gap** (`price_gap_pairs`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values differ by exactly a given amount.

- **Matching ticket pairs** (`pairs_with_sum_count`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values sum to K.

- **Four-list zero sums** (`four_list_zero`); main technique: `hash_map`.
  Count quadruples with one element from each of four arrays summing to zero, by storing pairwise sums of two arrays and looking up complements.

**Review note:** Complement lookup. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_net_zero_days (train)

**Query:** Daily temperature changes are signed numbers. Count stretches of consecutive days with zero net change.

**Normalized task:** Count contiguous subarrays with sum zero.

**Relevant records:**

- **Count balanced ledger fragments** (`zero_sum_segments`); main technique: `frequency_counting`.
  Count the number of nonempty contiguous subarrays with sum zero in a signed integer array.

- **Exact total segments** (`sum_k_segments`); main technique: `frequency_counting`.
  Count nonempty contiguous subarrays with sum exactly K in a signed integer array.

- **Divisible stretches** (`divisible_segments`); main technique: `frequency_counting`.
  Count nonempty contiguous subarrays whose sum is divisible by M.

- **Balanced stretch** (`even_split_stretch`); main technique: `frequency_counting`.
  Find the maximum length contiguous subarray of a binary array with equal counts of zeros and ones, using first occurrences of prefix balances.

**Review note:** Prefix sums with a hash map. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_taller_skyline (train)

**Query:** For each building in a row, report how many buildings to the right you must pass to reach the next strictly taller one.

**Normalized task:** Distance to the next strictly greater element to the right.

**Relevant records:**

- **Wait for a warmer reading** (`next_warmer`); main technique: `monotonic_stack`.
  For each sequence position, find the nearest later position with a strictly greater value and report the index distance.

- **Previous shorter tree** (`previous_shorter`); main technique: `monotonic_stack`.
  For each position, find the nearest earlier position with a strictly smaller value.

- **Price span** (`price_span`); main technique: `monotonic_stack`.
  For each index, count the length of the maximal run of consecutive elements ending there with values at most the current value.

**Review note:** Monotonic stack. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_poster_bars (train)

**Query:** Bars of different heights stand side by side. Find the largest rectangular poster that fits under the bars.

**Normalized task:** Largest rectangle in a histogram.

**Relevant records:**

- **Largest skyline rectangle** (`skyline_rectangle`); main technique: `monotonic_stack`.
  Given nonnegative heights of adjacent unit-width histogram bars, maximize rectangle area contained under consecutive bars.

- **Largest clear plot** (`largest_clear_rectangle`); main technique: `monotonic_stack`.
  Find the maximum area all-ones rectangle in a binary matrix by treating each row as histogram heights.

**Review note:** Histogram stack. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 15

### tr_manager_budgets (train)

**Query:** In an organization tree, report each manager's total budget, including everyone below them.

**Normalized task:** Subtree sums in a rooted tree.

**Relevant records:**

- **Department team totals** (`subtree_totals`); main technique: `tree_traversal`.
  For every vertex of a rooted tree with signed vertex values, calculate the sum of all values in its subtree.

- **Team sizes** (`subtree_headcount`); main technique: `tree_traversal`.
  For every vertex of a rooted tree, compute the number of vertices in its subtree.

- **Best branch** (`best_branch_total`); main technique: `tree_traversal`.
  Find the maximum subtree sum over all vertices of a rooted tree with signed vertex values.

- **Leaf counts** (`leaf_counts`); main technique: `tree_traversal`.
  For every vertex of a rooted tree, count the leaves in its subtree.

**Review note:** Subtree aggregation. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_taxonomy_ancestor (train)

**Query:** Species form a taxonomy tree. Many questions ask for the most specific group containing two given species.

**Normalized task:** Lowest common ancestor queries.

**Relevant records:**

- **Closest shared ancestor** (`family_meeting_point`); main technique: `binary_lifting`.
  Answer many lowest common ancestor queries for pairs of vertices in a rooted tree.

- **Climbing the family line** (`kth_ancestor_lookup`); main technique: `binary_lifting`.
  Answer many k-th ancestor queries in a rooted tree, reporting none when the depth is smaller than k.

- **Trail distances** (`tree_path_lengths`); main technique: `binary_lifting`.
  Answer many queries for the path weight between two vertices of a weighted tree using lowest common ancestors and root distances.

- **Teleport chains** (`k_step_teleports`); main technique: `binary_lifting`.
  In a functional graph, answer many queries for the vertex reached after K steps from a start vertex using doubling tables.

- **Weakest link** (`path_heaviest_edge`); main technique: `binary_lifting`.
  Answer many queries for the maximum edge weight on the path between two vertices of a weighted tree using ancestor doubling tables.

**Review note:** LCA. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_ev_charging (train)

**Query:** An electric car drives along a highway with chargers at known positions and a fixed range per charge. Find the fewest charging stops.

**Normalized task:** Minimum refuelling stops along a line with fixed range.

**Relevant records:**

- **Fewest supply stops** (`station_refills`); main technique: `greedy`.
  Given a destination, ordered station positions, and fixed travel range per full tank, minimize full-refill stops along the line.

- **Fewest jumps** (`fewest_jumps`); main technique: `greedy`.
  Given maximum forward jump lengths per index, find the minimum number of jumps from index 0 to the last index by extending the farthest reachable range level by level.

**Review note:** Greedy farthest reach. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_deadline_profit (train)

**Query:** Unit-length jobs have deadlines and profits, and one job runs per time slot. Choose jobs to maximize profit.

**Normalized task:** Schedule unit jobs by deadlines maximizing profit.

**Relevant records:**

- **One-slot deadline jobs** (`deadline_jobs`); main technique: `greedy`.
  Select unit-duration jobs with deadlines and nonnegative profits to maximize reward while scheduling at most one job in each time slot.

- **Bank Queue** (`kattis_bank`); main technique: `greedy`.
  Given jobs with unit processing time, a deadline and a profit, schedule a subset so each chosen job finishes by its deadline, maximizing total profit.

**Review note:** Deadline greedy. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_sorted_two_items (train)

**Query:** Prices are sorted. Find the largest total of two different items that does not exceed a spending limit.

**Normalized task:** Max pair sum at most a limit in a sorted array.

**Relevant records:**

- **Closest gift pair** (`pair_budget`); main technique: `two_pointers`.
  Given sorted positive values, maximize the sum of two distinct positions subject to an upper sum limit.

- **Pairs under limit** (`pairs_under_limit`); main technique: `two_pointers`.
  Given a sorted array, count pairs of distinct positions whose values sum to strictly less than X.

**Review note:** Sorted two pointers. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_guest_lists (train)

**Query:** Two guest lists are each sorted by name. Combine them into one sorted list keeping duplicates.

**Normalized task:** Merge two sorted sequences.

**Relevant records:**

- **Merge timestamp feeds** (`merge_streams`); main technique: `two_pointers`.
  Merge two sorted sequences into a single nondecreasing sequence retaining all multiplicities.

**Review note:** Two-pointer merge. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 16

### tr_weekly_peaks (train)

**Query:** For every 7-day window of temperatures, report the highest temperature.

**Normalized task:** Maximum of every fixed-length window.

**Relevant records:**

- **Window maximums** (`window_maximums`); main technique: `monotonic_deque`.
  Report the maximum of every contiguous window of length K in linear time.

- **Window minimums** (`window_minimums`); main technique: `monotonic_deque`.
  Report the minimum of every contiguous window of length K in linear time.

**Review note:** Monotonic deque. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_best_season (train)

**Query:** Monthly profits are signed. Find the best total over a run of consecutive months.

**Normalized task:** Maximum sum contiguous subarray.

**Relevant records:**

- **Best profit stretch** (`best_profit_stretch`); main technique: `maximum_subarray`.
  Find the maximum sum of a nonempty contiguous subarray of a signed array.

- **Best stretch on a ring** (`circular_best_stretch`); main technique: `maximum_subarray`.
  Find the maximum nonempty contiguous subarray sum in a circular array.

- **Richest plot** (`best_rectangle_sum`); main technique: `maximum_subarray`.
  Find the maximum sum rectangle in a signed matrix by fixing row pairs and running a one-dimensional maximum subarray scan.

- **Skip one day** (`one_deletion_best`); main technique: `maximum_subarray`.
  Find the maximum contiguous subarray sum allowing deletion of at most one element, keeping the result nonempty.

- **Flip a stretch** (`flip_one_segment`); main technique: `maximum_subarray`.
  Maximize the count of ones after flipping one contiguous segment of a binary array, mapping bits to plus or minus one.

- **Single trade** (`stock_single_trade`); main technique: `maximum_subarray`.
  Find the maximum of a_j - a_i over i < j, or zero if negative.

- **Worst stretch** (`min_sum_stretch`); main technique: `maximum_subarray`.
  Find the minimum sum of a nonempty contiguous subarray.

**Review note:** Kadane family. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_html_tags (train)

**Query:** Decide whether a sequence of opening and closing tags of three kinds is properly nested.

**Normalized task:** Check balanced nesting of three bracket types.

**Relevant records:**

- **Bracket check** (`bracket_check`); main technique: `stack`.
  Decide whether a string over three bracket types is balanced.

- **Fixing brackets** (`min_add_balance`); main technique: `stack`.
  Find the minimum number of parentheses to insert to make a string balanced.

- **Longest valid stretch** (`longest_valid_brackets`); main technique: `stack`.
  Find the maximum length balanced contiguous substring of a parenthesis string.

**Review note:** Bracket stack. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_formula_eval (train)

**Query:** Evaluate a formula containing integers, the four operators and parentheses.

**Normalized task:** Evaluate an arithmetic expression with precedence.

**Relevant records:**

- **Calculator** (`expression_value`); main technique: `stack`.
  Evaluate an infix integer expression with standard operator precedence and parentheses.

- **Postfix calculator** (`postfix_value`); main technique: `stack`.
  Evaluate a postfix integer expression.

**Review note:** Expression stack. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_price_median (train)

**Query:** Prices arrive one by one. After each arrival, report the median price so far.

**Normalized task:** Median after every insertion into a stream.

**Relevant records:**

- **Running median** (`running_median`); main technique: `priority_queue`.
  Report the median after each insertion into a stream using two heaps.

**Review note:** Two heaps. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_sorted_files (train)

**Query:** Merge many already-sorted files of records into one sorted output.

**Normalized task:** K-way merge of sorted sequences.

**Relevant records:**

- **Merging sorted logs** (`merge_k_sorted`); main technique: `priority_queue`.
  Merge K sorted sequences into a single sorted sequence using a min-heap of current heads.

**Review note:** Heap merge. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 17

### tr_file_combining (train)

**Query:** Files are combined two at a time, costing the sum of their sizes. Minimize the total combining cost.

**Normalized task:** Repeatedly merge the two smallest values minimizing total cost.

**Relevant records:**

- **Joining ropes** (`rope_joining`); main technique: `priority_queue`.
  Repeatedly merge the two smallest values, paying their sum, and minimize the total paid.

**Review note:** Huffman-style heap greedy. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_contact_search (train)

**Query:** A phone stores contact names. As the user types, report how many contacts start with the letters typed so far.

**Normalized task:** Count stored strings sharing a given prefix.

**Relevant records:**

- **Autocomplete counts** (`prefix_counts`); main technique: `trie`.
  Insert strings and answer queries for the number of stored strings having a given prefix.

- **Consistent phone list** (`phone_list_consistency`); main technique: `trie`.
  Decide whether some string in a set is a prefix of another string in the set.

- **Shortest unique prefix** (`shortest_unique_prefix`); main technique: `trie`.
  For each string in a set, find its shortest prefix not shared as a prefix by any other string.

- **Shortening words** (`replace_with_roots`); main technique: `trie`.
  For each word, replace it by the shortest dictionary string that is a prefix of it.

**Review note:** Prefix tree. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_id_xor (train)

**Query:** Among a list of numeric IDs, find two whose bitwise XOR is largest.

**Normalized task:** Maximum XOR of two array elements.

**Relevant records:**

- **Most different pair** (`max_xor_pair`); main technique: `trie`.
  Find the maximum XOR of two elements of an integer array using a binary prefix tree over bits.

- **Brightest stretch** (`max_xor_subarray`); main technique: `trie`.
  Find the maximum XOR over all contiguous subarrays using prefix XOR values stored in a binary prefix tree.

- **Pairs under XOR limit** (`xor_below_limit`); main technique: `trie`.
  Count unordered pairs of array elements with XOR less than K using a binary prefix tree with subtree counts.

**Review note:** Binary trie. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_event_times (train)

**Query:** Event timestamps are sorted. Many queries ask for the first event at or after a given time.

**Normalized task:** Lower-bound queries on a sorted array.

**Relevant records:**

- **First large enough** (`first_at_least`); main technique: `binary_search`.
  Answer many lower-bound queries on a sorted array.

- **Readings in range** (`count_in_value_range`); main technique: `binary_search`.
  Answer many queries counting elements of a sorted array within a value interval [L, R].

**Review note:** Binary search. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_rotated_ids (train)

**Query:** A sorted list of IDs was rotated at an unknown position. Find where a given ID sits.

**Normalized task:** Search a rotated sorted array.

**Relevant records:**

- **Rotated shelf** (`rotated_lookup`); main technique: `binary_search`.
  Find the index of a target in a rotated sorted array of distinct values in logarithmic time.

**Review note:** Rotated binary search. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_rook_queens (train)

**Query:** Count the ways to place N queens on an N by N board with no two attacking each other.

**Normalized task:** Count non-attacking queen placements by search.

**Relevant records:**

- **Peaceful queens** (`queen_placements`); main technique: `backtracking`.
  Count placements of N non-attacking queens on an N by N board by depth-first search with pruning.

- **Number grid fill** (`sudoku_fill`); main technique: `backtracking`.
  Complete a partially filled 9 by 9 grid satisfying row, column and box all-different constraints by search with backtracking.

- **Map colouring** (`graph_colouring_small`); main technique: `backtracking`.
  Decide whether a graph with at most 20 vertices has a proper vertex coloring with K colors by search with pruning.

**Review note:** Constraint search. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 18

### tr_coin_subsets (train)

**Query:** List every combination of distinct coins from a small purse that adds up to a price.

**Normalized task:** Enumerate subsets with a given sum.

**Relevant records:**

- **Listing combinations** (`subsets_to_target`); main technique: `backtracking`.
  Enumerate all subsets of at most 20 distinct integers with a given sum.

**Review note:** Enumeration. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_mutual_cities (train)

**Query:** Group cities so that within a group every city can reach every other along one-way roads.

**Normalized task:** Strongly connected components of a directed graph.

**Relevant records:**

- **Mutual reach groups** (`mutual_reach_groups`); main technique: `strongly_connected_components`.
  Partition the vertices of a directed graph into maximal sets in which every vertex reaches every other.

- **All reachable?** (`one_way_check`); main technique: `strongly_connected_components`.
  Decide whether a directed graph is strongly connected.

- **On some loop** (`cycle_membership`); main technique: `strongly_connected_components`.
  For every vertex of a directed graph, decide whether it lies on a directed cycle.

**Review note:** SCC. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_pizza_wishes (train)

**Query:** Each friend wants topping X on or topping Y off, and at least one wish per friend must hold. Decide whether some topping choice satisfies everyone.

**Normalized task:** Two-literal clause satisfiability.

**Relevant records:**

- **Either-or wishes** (`two_choice_clauses`); main technique: `strongly_connected_components`.
  Decide satisfiability of a conjunction of two-literal clauses by computing strongly connected components of the implication graph.

**Review note:** 2-SAT via SCC. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_fragile_roads (train)

**Query:** Find every road whose closure would split the road network into disconnected parts.

**Normalized task:** List the edges whose removal disconnects an undirected graph.

**Relevant records:**

- **Critical links** (`critical_links`); main technique: `bridges_articulation`.
  Find all bridges of an undirected graph.

- **Robust clusters** (`two_edge_groups`); main technique: `bridges_articulation`.
  Find the two-edge-connected components of an undirected graph by removing its bridges.

- **Orienting streets** (`orient_streets`); main technique: `bridges_articulation`.
  Orient every edge of a connected undirected graph to obtain a strongly connected directed graph; possible exactly when the graph has no bridge.

- **Unavoidable roads** (`bridge_on_path`); main technique: `bridges_articulation`.
  Count edges that lie on every path between two vertices of an undirected graph, which are bridges separating them.

**Review note:** Bridges. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_key_hubs (train)

**Query:** Find every airport hub whose closure would disconnect some remaining airports.

**Normalized task:** Find all articulation points.

**Relevant records:**

- **Critical routers** (`critical_routers`); main technique: `bridges_articulation`.
  Find all articulation points of an undirected graph.

- **Safe closures** (`safe_removal_count`); main technique: `bridges_articulation`.
  Count vertices of a connected undirected graph that are not articulation points.

- **Biconnected blocks** (`biconnected_blocks`); main technique: `bridges_articulation`.
  Find the biconnected components of an undirected graph.

**Review note:** Articulation points. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_station_table (train)

**Query:** Print the shortest travel time between every pair of stations in a small rail network.

**Normalized task:** All-pairs shortest paths.

**Relevant records:**

- **Distance table** (`all_city_distances`); main technique: `floyd_warshall`.
  Compute shortest path weights between all ordered vertex pairs of a weighted directed graph with no negative cycles.

- **Best meeting town** (`best_meeting_town`); main technique: `floyd_warshall`.
  Using all-pairs shortest paths, find the vertex with the fewest other vertices within distance D, ties broken by largest index.

- **Opening new roads** (`added_roads_effect`); main technique: `floyd_warshall`.
  Maintain all-pairs shortest path weights under edge insertions, relaxing through the endpoints of each new edge.

**Review note:** Floyd-Warshall. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 19

### tr_reporting_lines (train)

**Query:** For every pair of employees, decide whether the first can pass a message up to the second through a chain of one-way reports.

**Normalized task:** Transitive closure of a directed graph.

**Relevant records:**

- **Who can reach whom** (`reachability_closure`); main technique: `floyd_warshall`.
  Compute the transitive closure of a directed graph with up to a few hundred vertices.

- **Ranks from matches** (`ranking_from_matches`); main technique: `floyd_warshall`.
  Using the transitive closure of a win relation, count players whose number of known winners plus known losers equals n minus one.

**Review note:** Closure. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_repair_zones (train)

**Query:** Repair crews each close a stretch of highway. Find the total length of highway closed by at least one crew.

**Normalized task:** Total length of the union of intervals.

**Relevant records:**

- **Painted length** (`union_length_static`); main technique: `sweep_line`.
  Compute the total length of the union of closed intervals on a line by sorting endpoint events.

- **Compact painted coverage** (`merge_coverage`); main technique: `sorting_intervals`.
  Given closed intervals, merge all intersecting intervals and output their union as sorted disjoint intervals.

**Review note:** Union length. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_train_tickets (train)

**Query:** Use every train ticket exactly once, starting from home, to plan one trip.

**Normalized task:** Euler trail through a directed multigraph.

**Relevant records:**

- **Using all tickets** (`ticket_itinerary`); main technique: `eulerian_path`.
  Find the lexicographically smallest directed trail from a start vertex using every edge exactly once.

- **Domino chain** (`domino_chain`); main technique: `eulerian_path`.
  Find a path using every edge of an undirected multigraph exactly once, or report none.

- **Reconstructing a sequence** (`reconstruct_from_pairs`); main technique: `eulerian_path`.
  Reconstruct a sequence from the multiset of its adjacent ordered pairs via an Euler trail.

- **Mail route check** (`mail_route_check`); main technique: `eulerian_path`.
  Decide whether a directed graph has an Euler trail using in-degree and out-degree conditions and connectivity.

**Review note:** Euler trail. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### tr_postman_loop (train)

**Query:** Can a postman walk every street exactly once and finish where he started?

**Normalized task:** Decide whether an undirected graph has an Euler circuit.

**Relevant records:**

- **Street sweeper** (`street_sweeper`); main technique: `eulerian_path`.
  Decide whether a connected undirected graph has an Euler circuit by checking that every degree is even.

- **Word ring** (`word_ring`); main technique: `eulerian_path`.
  Decide whether a directed multigraph over letters, with each word as an edge, has an Euler circuit.

**Review note:** Euler circuit. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_projectors (dev)

**Query:** Lectures have start and end times. Find the fewest projectors needed so every lecture has one.

**Normalized task:** Maximum number of intervals overlapping at one point.

**Relevant records:**

- **Rooms needed** (`rooms_needed`); main technique: `sorting_intervals`.
  Find the maximum number of half-open intervals covering a single point, equal to the minimum number of resources needed.

- **Peak power draw** (`peak_load_time`); main technique: `sweep_line`.
  Find the point of maximum total weight over weighted intervals by processing endpoint events.

**Review note:** Point-overlap maximum. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_two_fruits (dev)

**Query:** Trees in a row each bear one fruit kind. With two baskets, each holding one kind, find the longest run of consecutive trees you can pick.

**Normalized task:** Longest contiguous window with at most two distinct values.

**Relevant records:**

- **Longest fresh run** (`fresh_letters`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing no repeated character.

- **Shortest complete badge run** (`distinct_badges`); main technique: `sliding_window`.
  Find a minimum length contiguous sequence segment containing at least one occurrence of each required symbol; irrelevant and repeated symbols are allowed.

- **Few kinds in a row** (`few_kinds_streak`); main technique: `sliding_window`.
  Find the maximum length contiguous substring containing at most K distinct characters.

- **Repairing gaps** (`flip_k_zeros`); main technique: `sliding_window`.
  Find the maximum length contiguous subarray of a binary array containing at most K zeros.

**Review note:** Counting window. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 20

### dev_equal_unequal (dev)

**Query:** Constraints say some pairs of variables are equal and others differ. Decide whether all constraints can hold.

**Normalized task:** Satisfiability of equality and inequality constraints.

**Relevant records:**

- **Online friendship groups** (`friend_components`); main technique: `disjoint_set_union`.
  Maintain the number of connected components of an undirected graph under edge insertions only, starting with isolated vertices.

- **Redundant cable count** (`road_redundancy`); main technique: `disjoint_set_union`.
  For each inserted undirected edge, determine whether its endpoints were in the same connected component before insertion; count redundant edges.

- **Union-Find** (`kattis_unionfind`); main technique: `disjoint_set_union`.
  Given N elements initially in singleton sets and an online sequence of operations, merge the sets containing two elements or answer whether two elements are in the same set.

- **Largest alliance** (`largest_alliance`); main technique: `disjoint_set_union`.
  Under online union operations on initially singleton sets, report the maximum set size after each union.

- **Closing bridges** (`bridge_closures`); main technique: `disjoint_set_union`.
  Given an undirected graph and an order in which all edges are deleted, report the number of connected components after each deletion by processing insertions in reverse with union-find.

- **Equal and unequal** (`equation_check`); main technique: `disjoint_set_union`.
  Given equality and inequality constraints between variables, decide satisfiability by merging equal variables and checking that no inequality joins two variables in the same set.

- **Parity claims** (`parity_claims`); main technique: `disjoint_set_union`.
  Process parity relations between prefix positions online with union-find storing parity to the root, and report the first relation inconsistent with previous ones.

- **Merging accounts** (`merge_accounts`); main technique: `disjoint_set_union`.
  Given lists of identifiers, merge lists that share an identifier transitively and count the resulting groups.

**Review note:** Union-find. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_fastest_count (dev)

**Query:** Count how many different fastest routes lead from the depot to the market in a road network with positive travel times.

**Normalized task:** Number of minimum-weight paths between two vertices.

**Relevant records:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

- **Single source shortest path, non-negative weights** (`kattis_shortestpath1`); main technique: `dijkstra`.
  Given a directed graph with non-negative integer edge weights and a source vertex, answer many queries for the minimum total weight path from the source to a target vertex, or report it unreachable.

- **Get Shorty** (`kattis_getshorty`); main technique: `dijkstra`.
  Given an undirected graph whose edges carry multiplicative factors in [0, 1], find the path from the first to the last vertex that maximizes the product of edge factors.

- **Nearest hospital** (`nearest_hospital`); main technique: `dijkstra`.
  Given an undirected graph with nonnegative edge weights and a set of source vertices, compute for every vertex the minimum path weight from any source.

- **Refuelling road trip** (`cheapest_refuel_trip`); main technique: `dijkstra`.
  Find a minimum-cost path in a state graph whose states are (vertex, fuel level) with nonnegative transition costs for buying one unit or traversing an edge, from a start state to any state at the target vertex.

- **Least effort hike** (`least_effort_hike`); main technique: `dijkstra`.
  On a grid with nonnegative cell entry costs and four-directional moves, find the minimum total cost path between two corner cells.

- **Counting fastest routes** (`count_fastest_routes`); main technique: `dijkstra`.
  In a directed graph with positive edge weights, compute the minimum path weight from a source to a target and the number of distinct minimum-weight paths modulo a given modulus.

- **One discount coupon** (`half_price_coupon`); main technique: `dijkstra`.
  In a directed graph with nonnegative weights, find a minimum-cost path from source to target where the weight of at most one chosen edge is halved, rounding down.

**Review note:** Dijkstra with counting. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_range_means (dev)

**Query:** An archive of daily rainfall never changes. Many questions ask for the average rainfall over a range of days.

**Normalized task:** Many range-average queries on an unchanging array.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** Static cumulative sums. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_landmark_tour (dev)

**Query:** A tourist must visit 12 landmarks exactly once each and return to the hotel, with known travel times between every pair. Find the shortest tour.

**Normalized task:** Minimum Hamiltonian cycle for a small complete graph.

**Relevant records:**

- **Courier tour** (`courier_tour`); main technique: `dynamic_programming`.
  Find a minimum weight Hamiltonian cycle on a complete weighted graph with at most 16 vertices using subset-state dynamic programming.

**Review note:** Subset-state DP. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_slime_merge (dev)

**Query:** Slimes stand in a row and only neighbours can merge, costing their combined size. Find the cheapest way to merge them all.

**Normalized task:** Minimum cost to merge adjacent elements into one.

**Relevant records:**

- **Merging piles** (`pile_merging`); main technique: `dynamic_programming`.
  Minimize the total cost of repeatedly merging adjacent elements, where a merge costs the sum of the merged parts, using range dynamic programming.

**Review note:** Interval DP. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_gossip_seeds (dev)

**Query:** Messages spread along one-way follow links. Find the fewest accounts to message so that everyone eventually hears.

**Normalized task:** Number of source components in the condensation of a directed graph.

**Relevant records:**

- **Rumour seeds** (`rumour_seeds`); main technique: `strongly_connected_components`.
  Count the components with zero in-degree in the condensation of a directed graph.

- **Adding one-way roads** (`make_strongly_connected`); main technique: `strongly_connected_components`.
  Compute the minimum number of edges to add to make a directed graph strongly connected, from source and sink counts of its condensation.

- **Choosing a capital** (`capital_choice`); main technique: `strongly_connected_components`.
  Find all vertices from which every vertex of a directed graph is reachable, via the unique source component of the condensation if it exists.

- **Coin collector** (`coin_collector_dag`); main technique: `strongly_connected_components`.
  Find the maximum total vertex weight collectable along a walk in a directed graph by condensing components and running a longest path over the resulting acyclic graph.

**Review note:** Condensation. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 21

### dev_kth_score (dev)

**Query:** Scores arrive one at a time. After each, report the K-th highest so far.

**Normalized task:** K-th largest element after each insertion.

**Relevant records:**

- **K-th highest score** (`kth_largest_stream`); main technique: `priority_queue`.
  Report the K-th largest element of a stream after each insertion using a size-K min-heap.

- **Closest stores** (`k_closest_points`); main technique: `priority_queue`.
  Return the K points with the smallest Euclidean distance to the origin.

**Review note:** Size-K heap. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_low_toll_pairs (dev)

**Query:** For every pair of cities, find the route whose most expensive toll booth is as cheap as possible.

**Normalized task:** All-pairs minimax path values.

**Relevant records:**

- **Lowest peak route** (`minimax_paths`); main technique: `floyd_warshall`.
  For all vertex pairs, compute the minimum over paths of the maximum edge weight on the path.

**Review note:** Minimax all-pairs. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### dev_spanning_count (dev)

**Query:** Count how many different spanning trees a given undirected graph has.

**Normalized task:** Count the spanning trees of a graph.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Needs the matrix-tree theorem; no catalog record counts spanning trees. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_shipping_days (test)

**Query:** Parcels must be shipped in their given order within D days, each day taking a consecutive group of parcels. Find the smallest daily weight limit that ships all parcels in time.

**Normalized task:** Minimize the largest consecutive group sum when an ordered list is split into at most D groups.

**Relevant records:**

- **Smallest freight capacity** (`capacity_manifest`); main technique: `binary_search_answer`.
  Given positive ordered weights and a group limit D, minimize capacity so the sequence can be partitioned into at most D contiguous groups, each with sum at most capacity.

- **Balanced workshop shifts** (`split_workload`); main technique: `binary_search_answer`.
  Partition a positive duration array into exactly K nonempty contiguous groups and minimize the maximum group sum, where K does not exceed the array length.

- **Board painters** (`board_painters`); main technique: `binary_search_answer`.
  Split an ordered positive array into at most K contiguous parts minimizing the maximum part sum.

**Review note:** Min-max partition. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_lamp_posts (test)

**Query:** Street lamps can only go at certain marked spots along a road. Place K lamps so that the nearest two are as far apart as possible.

**Normalized task:** Maximize the minimum gap among K selected positions on a line.

**Relevant records:**

- **Spread-out towers** (`spread_out_towers`); main technique: `binary_search_answer`.
  Choose K positions from given points on a line maximizing the minimum distance between any two chosen positions.

- **Spacing hens** (`hen_coops`); main technique: `binary_search_answer`.
  Select C of the given line positions maximizing the smallest gap between selected positions.

**Review note:** Max-min spacing. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_elevation_blocks (test)

**Query:** An elevation grid was measured once. Answer many questions about the total elevation inside rectangular regions.

**Normalized task:** Many rectangle sums over a fixed 2D array.

**Relevant records:**

- **Static ledger totals** (`ledger_ranges`); main technique: `prefix_sums`.
  Given an immutable signed integer array, answer many sum queries over inclusive contiguous index ranges.

- **Garden rectangle totals** (`rectangle_totals`); main technique: `prefix_sums`.
  Given a fixed numeric matrix, answer many rectangle sum queries using inclusive row and column boundaries.

- **Checksum spans** (`xor_span_queries`); main technique: `prefix_sums`.
  Given an immutable integer array, answer many queries for the bitwise XOR of elements over an inclusive index range.

- **Vowel counts** (`vowel_window_counts`); main technique: `prefix_sums`.
  Given a fixed string, answer many queries for the number of characters from a given set inside an inclusive index range.

- **Average rating ranges** (`average_rating_ranges`); main technique: `prefix_sums`.
  Given a fixed integer array, answer many queries for the floor of the mean of elements over an inclusive index range.

- **Warehouse box totals** (`box_totals_3d`); main technique: `prefix_sums`.
  Given an immutable three-dimensional integer array, answer many inclusive axis-aligned box sum queries by inclusion-exclusion over cumulative sums.

**Review note:** 2D cumulative sums. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 22

### test_hotel_nights (test)

**Query:** Reservations each cover a range of nights. After reading all reservations, report how many rooms are booked on each night.

**Normalized task:** Final per-position counts after all interval increments.

**Relevant records:**

- **Batch irrigation increments** (`field_increments`); main technique: `difference_array`.
  Apply many additive interval updates to an initially zero array and report the complete array only after all updates; no intermediate queries occur.

- **Route occupancy** (`seat_reservations`); main technique: `difference_array`.
  Given half-open integer intervals, count how many intervals cover each adjacent-position segment after processing all intervals.

- **Poster layers** (`poster_layers`); main technique: `difference_array`.
  Apply many rectangle increments to an initially zero grid and output the final value of every cell, using a two-dimensional difference array.

- **Shuttle capacity** (`shuttle_capacity`); main technique: `difference_array`.
  Given intervals with positive loads, decide whether the total load at any point exceeds a capacity, by accumulating start and end changes and scanning once.

- **Adjust then report** (`adds_then_sums`); main technique: `difference_array`.
  Apply all additive interval updates to an array, then answer many inclusive range-sum queries on the final array; no query occurs before the last update.

- **Lamp toggles** (`lamp_toggles`); main technique: `difference_array`.
  Apply many interval parity flips to a zero array and output the final value of each position.

**Review note:** Difference array. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_parking_counts (test)

**Query:** Parking spaces become free or occupied one at a time, and between changes attendants ask how many spaces in a range are taken.

**Normalized task:** Interleaved point changes and range counts on a binary array.

**Relevant records:**

- **Live sensor adjustments** (`sensor_adjustments`); main technique: `fenwick_tree`.
  Maintain a signed array under single-position assignments interleaved with inclusive contiguous range-sum queries; answer each query against the current values.

- **Scoreboard bonuses** (`scoreboard_bonuses`); main technique: `fenwick_tree`.
  Support point additions to an array interleaved with prefix-sum queries over the current values.

- **Fenwick Tree** (`kattis_fenwick`); main technique: `fenwick_tree`.
  Given an array of N zeros, process interleaved point additions and prefix-sum queries online, answering each prefix sum after the earlier updates.

- **Bulk raises, single reads** (`range_add_point_read`); main technique: `fenwick_tree`.
  Support interleaved range additions and single-position value queries on an array, answering each query against the current values.

- **Grid sensor totals** (`grid_sensor_totals`); main technique: `fenwick_tree`.
  Support single-cell additions and rectangle sum queries on a two-dimensional array, interleaved and answered online.

- **Reading room seats** (`seat_occupancy`); main technique: `fenwick_tree`.
  Maintain a binary array under single-position set or clear operations interleaved with inclusive range count queries.

- **Live meter totals** (`live_range_total`); main technique: `segment_tree`.
  Support single-position overwrites interleaved with inclusive range-sum queries, using a binary tree of segment totals.

**Review note:** Dynamic range sum. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_lowest_station (test)

**Query:** A finished log of pressures never changes. Many questions ask at which position the lowest pressure occurs within a range.

**Normalized task:** Many range-argmin queries on an unchanging array.

**Relevant records:**

- **Coldest stretch lookups** (`lowest_reading_queries`); main technique: `sparse_table`.
  Given an immutable numeric array, answer many inclusive contiguous range-minimum queries.

- **Tallest wave lookups** (`tallest_wave_lookup`); main technique: `sparse_table`.
  For a list of measurements that is never edited, report the largest value inside each of many requested windows between two positions, both included.

- **Common divisor ranges** (`range_gcd_queries`); main technique: `sparse_table`.
  Answer many inclusive range greatest-common-divisor queries on an immutable positive integer array.

- **Where is the lowest** (`lowest_position_queries`); main technique: `sparse_table`.
  Answer many queries for the leftmost index of the minimum value inside an inclusive range of an immutable array.

- **Steady windows** (`steady_window_check`); main technique: `sparse_table`.
  For many inclusive ranges of an immutable array, decide whether the range maximum minus the range minimum is at most D.

- **Shared flags** (`range_and_queries`); main technique: `sparse_table`.
  Answer many inclusive range bitwise AND queries on an immutable integer array.

**Review note:** Static idempotent queries. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_raise_and_min (test)

**Query:** Whole ranges of shelves get extra stock added, and between additions managers ask for the smallest stock in a range.

**Normalized task:** Interleaved range additions and range-minimum queries.

**Relevant records:**

- **Raise and inspect** (`lazy_raise_minimum`); main technique: `segment_tree`.
  Support interleaved range additions and inclusive range-minimum queries on an array, answered online with lazy propagation.

**Review note:** Needs lazy range updates; point-update records excluded as simpler. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_closest_clinic (test)

**Query:** Several towns have clinics. Roads have nonnegative travel times. For every town, report the travel time to the nearest clinic.

**Normalized task:** Multi-source nonnegative shortest distances.

**Relevant records:**

- **Cheapest road journey** (`toll_routes`); main technique: `dijkstra`.
  Find a minimum total edge weight path from one source to a target in a directed graph with nonnegative weights.

- **Courier travel times** (`delivery_distances`); main technique: `dijkstra`.
  Find shortest distances from one source to all vertices in a graph with nonnegative edge weights; mark unreachable vertices.

- **Single source shortest path, non-negative weights** (`kattis_shortestpath1`); main technique: `dijkstra`.
  Given a directed graph with non-negative integer edge weights and a source vertex, answer many queries for the minimum total weight path from the source to a target vertex, or report it unreachable.

- **Get Shorty** (`kattis_getshorty`); main technique: `dijkstra`.
  Given an undirected graph whose edges carry multiplicative factors in [0, 1], find the path from the first to the last vertex that maximizes the product of edge factors.

- **Nearest hospital** (`nearest_hospital`); main technique: `dijkstra`.
  Given an undirected graph with nonnegative edge weights and a set of source vertices, compute for every vertex the minimum path weight from any source.

- **Refuelling road trip** (`cheapest_refuel_trip`); main technique: `dijkstra`.
  Find a minimum-cost path in a state graph whose states are (vertex, fuel level) with nonnegative transition costs for buying one unit or traversing an edge, from a start state to any state at the target vertex.

- **Least effort hike** (`least_effort_hike`); main technique: `dijkstra`.
  On a grid with nonnegative cell entry costs and four-directional moves, find the minimum total cost path between two corner cells.

- **Counting fastest routes** (`count_fastest_routes`); main technique: `dijkstra`.
  In a directed graph with positive edge weights, compute the minimum path weight from a source to a target and the number of distinct minimum-weight paths modulo a given modulus.

- **One discount coupon** (`half_price_coupon`); main technique: `dijkstra`.
  In a directed graph with nonnegative weights, find a minimum-cost path from source to target where the weight of at most one chosen edge is halved, rounding down.

**Review note:** Dijkstra. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_timing_rules (test)

**Query:** Rules say 'task B starts at most c minutes after task A', with c possibly negative. Decide whether a consistent schedule exists.

**Normalized task:** Feasibility of difference constraints.

**Relevant records:**

- **Routes with rebates** (`rebate_routes`); main technique: `bellman_ford`.
  Compute single-source minimum path costs in a directed graph whose edge weights may be negative, or report a reachable negative-weight cycle.

- **Arbitrage alarm** (`arbitrage_alarm`); main technique: `bellman_ford`.
  Decide whether a directed graph with possibly negative edge weights contains a negative-weight cycle.

- **Single source shortest path, negative weights** (`kattis_shortestpath3`); main technique: `bellman_ford`.
  Given a directed graph with possibly negative edge weights and a source vertex, answer queries for the minimum path weight to a target, reporting unreachable targets and targets reachable through a negative-weight cycle as unbounded below.

- **Timing constraints** (`schedule_constraints`); main technique: `bellman_ford`.
  Given constraints x_j - x_i <= c with integer c possibly negative, decide feasibility by detecting a negative-weight cycle in the constraint graph and output a feasible assignment if one exists.

- **Exchange loop profit** (`exchange_loop`); main technique: `bellman_ford`.
  Given a directed graph with positive multiplicative edge rates, decide whether a cycle exists whose rate product exceeds one, equivalently a negative cycle under negated logarithmic weights.

- **Energy portals** (`energy_portals`); main technique: `bellman_ford`.
  Compute single-source minimum path weights in a directed graph with signed edge weights, labelling targets that can be reached through a negative-weight cycle as unbounded below.

- **Endless score** (`endless_score`); main technique: `bellman_ford`.
  In a directed graph with signed weights, find the maximum path weight from vertex 1 to vertex N, or report unbounded if a positive-weight cycle lies on some path between them.

**Review note:** Negative cycle on a constraint graph. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 23

### test_free_shortcuts (test)

**Query:** Walking between neighbouring rooms costs one minute, but some rooms are linked by instant elevators. Find the fewest minutes between two rooms.

**Normalized task:** Shortest path with zero and one edge weights.

**Relevant records:**

- **Free and paid corridors** (`free_and_paid_links`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two vertices of a directed graph where every edge weight is either zero or one.

- **Wall breaker** (`wall_breaker`); main technique: `zero_one_bfs`.
  Find a minimum-cost path between two grid cells where entering an open cell costs zero and entering a blocked cell costs one.

- **Reversing one-way streets** (`reverse_to_reach`); main technique: `zero_one_bfs`.
  Given a directed graph, find the minimum number of edges to traverse against their direction on a path from vertex 1 to vertex N, using cost zero forward and cost one backward.

- **Arrow grid** (`arrow_grid`); main technique: `zero_one_bfs`.
  On a grid where each cell has a preferred direction, moving in that direction costs zero and any other four-directional move costs one; find the minimum cost between two corner cells.

- **Fewest line changes** (`line_changes`); main technique: `zero_one_bfs`.
  Model (station, line) states where moving along the same line costs zero and changing line at a station costs one; find the minimum cost between two stations.

- **Free doubling** (`double_or_increment`); main technique: `zero_one_bfs`.
  In an implicit graph on integers up to a bound, an edge from x to 2x costs zero and from x to x+1 costs one; find the minimum cost from S to T.

- **Free tunnels** (`free_tunnels`); main technique: `zero_one_bfs`.
  In an undirected graph whose edges have weight zero or one, find the minimum path weight between two vertices.

**Review note:** 0/1 BFS. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_knight_tour_steps (test)

**Query:** How many knight moves does it take to go from one square of a chessboard to another?

**Normalized task:** Minimum knight moves between two squares.

**Relevant records:**

- **Fewest maze moves** (`maze_steps`); main technique: `bfs`.
  Find the shortest path length between two cells of a grid with obstacles and four unit-cost movement directions.

- **Grid** (`kattis_grid`); main technique: `bfs`.
  Given a grid where each cell digit k allows a move exactly k cells up, down, left or right within bounds, find the minimum number of moves from the top-left to the bottom-right cell, or report impossible.

- **Knight crossing** (`knight_hops`); main technique: `bfs`.
  On an N by N board, find the minimum number of knight moves from a start square to a target square.

- **Spreading wildfire** (`wildfire_spread`); main technique: `bfs`.
  Given a grid with several source cells, compute for every passable cell the minimum number of four-directional unit steps from the nearest source, or report it unreachable.

**Review note:** BFS. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_biggest_bloc (test)

**Query:** Companies merge in a sequence of deals. After each deal, report the size of the largest merged company.

**Normalized task:** Largest set size after each union.

**Relevant records:**

- **Online friendship groups** (`friend_components`); main technique: `disjoint_set_union`.
  Maintain the number of connected components of an undirected graph under edge insertions only, starting with isolated vertices.

- **Redundant cable count** (`road_redundancy`); main technique: `disjoint_set_union`.
  For each inserted undirected edge, determine whether its endpoints were in the same connected component before insertion; count redundant edges.

- **Union-Find** (`kattis_unionfind`); main technique: `disjoint_set_union`.
  Given N elements initially in singleton sets and an online sequence of operations, merge the sets containing two elements or answer whether two elements are in the same set.

- **Largest alliance** (`largest_alliance`); main technique: `disjoint_set_union`.
  Under online union operations on initially singleton sets, report the maximum set size after each union.

- **Closing bridges** (`bridge_closures`); main technique: `disjoint_set_union`.
  Given an undirected graph and an order in which all edges are deleted, report the number of connected components after each deletion by processing insertions in reverse with union-find.

- **Equal and unequal** (`equation_check`); main technique: `disjoint_set_union`.
  Given equality and inequality constraints between variables, decide satisfiability by merging equal variables and checking that no inequality joins two variables in the same set.

- **Parity claims** (`parity_claims`); main technique: `disjoint_set_union`.
  Process parity relations between prefix positions online with union-find storing parity to the root, and report the first relation inconsistent with previous ones.

- **Merging accounts** (`merge_accounts`); main technique: `disjoint_set_union`.
  Given lists of identifiers, merge lists that share an identifier transitively and count the resulting groups.

**Review note:** Union-find with sizes. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_water_supply (test)

**Query:** Each farm can dig its own well at a cost or be piped to another farm at a cost. Supply all farms with water as cheaply as possible.

**Normalized task:** Spanning tree with optional per-vertex activation costs.

**Relevant records:**

- **Cheapest cable network** (`cable_network`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with minimum total edge weight.

- **Gentlest longest cable** (`bottleneck_cables`); main technique: `minimum_spanning_tree`.
  Connect all vertices of a weighted undirected graph while minimizing the maximum chosen edge weight.

- **Minimum Spanning Tree** (`kattis_minspantree`); main technique: `minimum_spanning_tree`.
  Given an undirected graph with integer edge weights, choose edges connecting all vertices with minimum total weight and list them, or report that no connecting set exists.

- **Lost Map** (`kattis_lostmap`); main technique: `minimum_spanning_tree`.
  Given a symmetric matrix of pairwise path distances known to come from a weighted tree, output n−1 edges of a tree that reproduces all the distances.

- **Wells and pipes** (`wells_and_pipes`); main technique: `minimum_spanning_tree`.
  Minimize total cost to connect all vertices where each vertex may instead pay its own activation cost, by adding a virtual vertex with those costs as edges and taking a minimum spanning tree.

- **Wiring terminals** (`manhattan_wiring`); main technique: `minimum_spanning_tree`.
  Given integer grid coordinates of N terminals, find the minimum total Manhattan length of links forming a connected network over all terminals, using a dense-graph spanning tree.

- **Strongest backbone** (`strongest_backbone`); main technique: `minimum_spanning_tree`.
  Select edges of a weighted undirected graph that connect all vertices with maximum total weight.

- **Contracted links** (`must_use_links`); main technique: `minimum_spanning_tree`.
  Find a minimum total weight connected spanning subgraph of a weighted undirected graph that must contain a given set of edges.

- **Spacing clusters** (`k_clusters`); main technique: `minimum_spanning_tree`.
  Partition points into K nonempty clusters maximizing the minimum distance between points of different clusters, by stopping a Kruskal merge at K components.

**Review note:** Virtual-vertex MST. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_single_ranking (test)

**Query:** Given which team beat which, decide whether exactly one full ranking fits all results.

**Normalized task:** Decide whether a directed graph has a unique topological order.

**Relevant records:**

- **Valid build order** (`build_order`); main technique: `topological_sorting`.
  Given a directed prerequisite graph, produce a vertex ordering respecting every edge or report that no such ordering exists.

- **Minimum parallel semesters** (`course_layers`); main technique: `topological_sorting`.
  Given directed prerequisite edges and unit-duration vertices executable in parallel, minimize completion layers with prerequisites strictly earlier; detect cycles.

- **Smallest valid order** (`smallest_order`); main technique: `topological_sorting`.
  Output the lexicographically smallest ordering of vertices that respects all directed edges, or report that a cycle prevents any ordering.

- **Unknown alphabet** (`alien_dictionary`); main technique: `topological_sorting`.
  Derive precedence edges between symbols from adjacent words in a sorted list and find an ordering of symbols consistent with them, or detect a contradiction.

- **Longest project chain** (`longest_chain_dag`); main technique: `topological_sorting`.
  In a directed acyclic graph with vertex durations, compute the maximum total duration over all paths by processing vertices in dependency order.

- **Only one order?** (`unique_order`); main technique: `topological_sorting`.
  Decide whether a directed graph has no valid vertex ordering, exactly one, or more than one, by checking whether the zero in-degree queue ever holds two vertices.

- **Deadlock check** (`deadlock_check`); main technique: `topological_sorting`.
  Decide whether a directed graph contains a cycle.

**Review note:** Unique topological order. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_sealed_ponds (test)

**Query:** Water cells connected to the map edge drain away. Count the ponds fully enclosed by land.

**Normalized task:** Count water components not touching the border.

**Relevant records:**

- **Counting islands** (`island_count`); main technique: `flood_fill`.
  Count connected components of marked cells in a grid under four-directional adjacency.

- **Paint bucket** (`paint_bucket`); main technique: `flood_fill`.
  Recolour the connected region of equal-valued grid cells containing a start cell under four-directional adjacency.

- **Counting Stars** (`kattis_countingstars`); main technique: `flood_fill`.
  Given a character grid, count the connected components of one cell type under four-directional adjacency.

- **Largest oil field** (`largest_oil_field`); main technique: `flood_fill`.
  Find the largest connected component size among marked grid cells under eight-directional adjacency.

- **Capturing territory** (`surrounded_regions`); main technique: `flood_fill`.
  Mark every connected region of open grid cells that does not touch the border, under four-directional adjacency, by flood filling from border cells first.

- **Distinct island shapes** (`distinct_islands`); main technique: `flood_fill`.
  Count connected components of marked grid cells, under four-directional adjacency, that are distinct up to translation.

- **Colour patches** (`colour_patches`); main technique: `flood_fill`.
  Count maximal four-directionally connected groups of equal-valued cells in a grid where every cell has a value.

- **Inland lakes** (`inland_lakes`); main technique: `flood_fill`.
  Count four-directionally connected components of water cells that contain no border cell.

**Review note:** Flood fill. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 24

### test_hill_profile (test)

**Query:** Keep a subsequence of trail heights, in order, that strictly rises and then strictly falls, as long as possible.

**Normalized task:** Longest bitonic subsequence.

**Relevant records:**

- **Longest rising readings** (`rising_readings`); main technique: `longest_increasing_subsequence`.
  Find the maximum length strictly increasing subsequence of a numeric sequence; chosen positions need not be contiguous.

- **Longest nesting chain** (`envelope_chain`); main technique: `longest_increasing_subsequence`.
  Find a longest chain of two-dimensional pairs with both coordinates strictly increasing; equal coordinates cannot nest.

- **Longest Increasing Subsequence** (`kattis_longincsubseq`); main technique: `longest_increasing_subsequence`.
  Given an integer sequence, find the maximum length of a strictly increasing subsequence, not necessarily contiguous, and reconstruct the indices of one optimal subsequence.

- **Fewest removals** (`fewest_removals_sorted`); main technique: `longest_increasing_subsequence`.
  Compute the minimum number of deletions making a sequence strictly increasing, equal to its length minus the longest increasing subsequence length.

- **Counting best climbs** (`count_best_climbs`); main technique: `longest_increasing_subsequence`.
  Count the number of strictly increasing subsequences of maximum length, not necessarily contiguous.

- **Steady growth** (`non_decreasing_chain`); main technique: `longest_increasing_subsequence`.
  Find the maximum length non-decreasing subsequence of a sequence, not necessarily contiguous.

- **Mountain lineup** (`mountain_subsequence`); main technique: `longest_increasing_subsequence`.
  Find the longest subsequence that strictly increases and then strictly decreases, combining increasing subsequence lengths from both ends.

**Review note:** LIS from both sides. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_fair_inheritance (test)

**Query:** Divide a collection of items between two siblings so both get exactly the same total value.

**Normalized task:** Partition into two equal-sum subsets.

**Relevant records:**

- **Best expedition load** (`rucksack_value`); main technique: `knapsack`.
  Choose a subset of indivisible items with integer weights and values to maximize total value subject to an upper total weight limit.

- **Exact weight check** (`exact_weight_check`); main technique: `knapsack`.
  Decide whether some subset of positive integers, each used at most once, sums exactly to a target.

- **Knapsack** (`kattis_knapsack`); main technique: `knapsack`.
  Given a capacity and items with integer weights and values, select a subset, each item at most once, with total weight at most the capacity maximizing total value, and output the chosen items.

- **Fair split** (`equal_halves`); main technique: `knapsack`.
  Decide whether a multiset of positive integers can be partitioned into two subsets of equal sum.

- **Plus or minus** (`plus_minus_target`); main technique: `knapsack`.
  Count assignments of signs to integers achieving a target sum, by counting subsets with a derived exact sum using each element at most once.

- **Weight and volume** (`two_limit_pack`); main technique: `knapsack`.
  Select a subset of items, each used at most once, maximizing value subject to two independent capacity limits.

**Review note:** Subset sum. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_palindrome_keep (test)

**Query:** Delete letters from a word to leave the longest palindrome possible, keeping the order.

**Normalized task:** Longest palindromic subsequence.

**Relevant records:**

- **Shared melody** (`shared_melody`); main technique: `dynamic_programming`.
  Compute the length of the longest common subsequence of two sequences; matched positions need not be contiguous.

- **Fewest text edits** (`edit_sequence`); main technique: `dynamic_programming`.
  Compute the minimum number of unit-cost insertions, deletions, and substitutions transforming one finite character sequence into another.

- **Mirror subsequence** (`mirror_subsequence`); main technique: `dynamic_programming`.
  Compute the length of the longest palindromic subsequence of a string using a two-index table over the string and its reverse.

- **Delete to match** (`delete_to_match`); main technique: `dynamic_programming`.
  Compute the minimum total deletions making two strings equal, equal to the sum of lengths minus twice their longest common subsequence.

- **Shortest merged word** (`shortest_merge_word`); main technique: `dynamic_programming`.
  Compute the shortest common supersequence of two strings via a longest-common-subsequence table.

**Review note:** Two-sequence DP. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_balloon_pins (test)

**Query:** Each banner hangs over a range of positions. Find the fewest pins so that every banner has a pin inside its range.

**Normalized task:** Minimum points stabbing all intervals.

**Relevant records:**

- **Largest meeting selection** (`meeting_schedule`); main technique: `sorting_intervals`.
  Select a maximum cardinality subset of half-open intervals with no overlapping interiors.

- **Fewest arrows** (`fewest_arrows`); main technique: `sorting_intervals`.
  Find the minimum number of points such that every closed interval contains at least one point.

- **Clearing overlaps** (`remove_overlaps`); main technique: `sorting_intervals`.
  Find the minimum number of half-open intervals to delete so that the rest are pairwise nonoverlapping.

**Review note:** Earliest-end greedy. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_pair_count_k (test)

**Query:** Count pairs of different tickets in an unsorted pile whose numbers add up to K.

**Normalized task:** Count index pairs with a given sum in an unsorted array.

**Relevant records:**

- **Two receipts that match** (`matching_receipts`); main technique: `hash_map`.
  Given an unsorted integer array and a target, find two distinct positions whose values sum exactly to the target.

- **Pairs with a set price gap** (`price_gap_pairs`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values differ by exactly a given amount.

- **Matching ticket pairs** (`pairs_with_sum_count`); main technique: `hash_map`.
  Count unordered pairs of distinct positions in an unsorted integer array whose values sum to K.

- **Four-list zero sums** (`four_list_zero`); main technique: `hash_map`.
  Count quadruples with one element from each of four arrays summing to zero, by storing pairwise sums of two arrays and looking up complements.

**Review note:** Complement counting. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_divisible_runs (test)

**Query:** Count runs of consecutive sales whose total is a multiple of M.

**Normalized task:** Count subarrays with sum divisible by M.

**Relevant records:**

- **Count balanced ledger fragments** (`zero_sum_segments`); main technique: `frequency_counting`.
  Count the number of nonempty contiguous subarrays with sum zero in a signed integer array.

- **Exact total segments** (`sum_k_segments`); main technique: `frequency_counting`.
  Count nonempty contiguous subarrays with sum exactly K in a signed integer array.

- **Divisible stretches** (`divisible_segments`); main technique: `frequency_counting`.
  Count nonempty contiguous subarrays whose sum is divisible by M.

- **Balanced stretch** (`even_split_stretch`); main technique: `frequency_counting`.
  Find the maximum length contiguous subarray of a binary array with equal counts of zeros and ones, using first occurrences of prefix balances.

**Review note:** Prefix remainders. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

## Batch 25

### test_dial_prefixes (test)

**Query:** A phone book is consistent if no number is the beginning of another number. Check a phone book.

**Normalized task:** Decide whether a string set is prefix-free.

**Relevant records:**

- **Autocomplete counts** (`prefix_counts`); main technique: `trie`.
  Insert strings and answer queries for the number of stored strings having a given prefix.

- **Consistent phone list** (`phone_list_consistency`); main technique: `trie`.
  Decide whether some string in a set is a prefix of another string in the set.

- **Shortest unique prefix** (`shortest_unique_prefix`); main technique: `trie`.
  For each string in a set, find its shortest prefix not shared as a prefix by any other string.

- **Shortening words** (`replace_with_roots`); main technique: `trie`.
  For each word, replace it by the shortest dictionary string that is a prefix of it.

**Review note:** Prefix tree. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_domino_line (test)

**Query:** Lay all dominoes in one line so that touching halves show the same number.

**Normalized task:** Euler path in an undirected multigraph.

**Relevant records:**

- **Using all tickets** (`ticket_itinerary`); main technique: `eulerian_path`.
  Find the lexicographically smallest directed trail from a start vertex using every edge exactly once.

- **Domino chain** (`domino_chain`); main technique: `eulerian_path`.
  Find a path using every edge of an undirected multigraph exactly once, or report none.

- **Reconstructing a sequence** (`reconstruct_from_pairs`); main technique: `eulerian_path`.
  Reconstruct a sequence from the multiset of its adjacent ordered pairs via an Euler trail.

- **Mail route check** (`mail_route_check`); main technique: `eulerian_path`.
  Decide whether a directed graph has an Euler trail using in-degree and out-degree conditions and connectivity.

**Review note:** Euler trail. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_cut_cables (test)

**Query:** Which single cables, if cut, would disconnect part of the network?

**Normalized task:** Bridges of an undirected graph.

**Relevant records:**

- **Critical links** (`critical_links`); main technique: `bridges_articulation`.
  Find all bridges of an undirected graph.

- **Robust clusters** (`two_edge_groups`); main technique: `bridges_articulation`.
  Find the two-edge-connected components of an undirected graph by removing its bridges.

- **Orienting streets** (`orient_streets`); main technique: `bridges_articulation`.
  Orient every edge of a connected undirected graph to obtain a strongly connected directed graph; possible exactly when the graph has no bridge.

- **Unavoidable roads** (`bridge_on_path`); main technique: `bridges_articulation`.
  Count edges that lie on every path between two vertices of an undirected graph, which are bridges separating them.

**Review note:** Bridges. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_ring_profit (test)

**Query:** Stalls stand around a circular market with signed daily profits. Find the best total over consecutive stalls, possibly wrapping around.

**Normalized task:** Maximum circular subarray sum.

**Relevant records:**

- **Best profit stretch** (`best_profit_stretch`); main technique: `maximum_subarray`.
  Find the maximum sum of a nonempty contiguous subarray of a signed array.

- **Best stretch on a ring** (`circular_best_stretch`); main technique: `maximum_subarray`.
  Find the maximum nonempty contiguous subarray sum in a circular array.

- **Richest plot** (`best_rectangle_sum`); main technique: `maximum_subarray`.
  Find the maximum sum rectangle in a signed matrix by fixing row pairs and running a one-dimensional maximum subarray scan.

- **Skip one day** (`one_deletion_best`); main technique: `maximum_subarray`.
  Find the maximum contiguous subarray sum allowing deletion of at most one element, keeping the result nonempty.

- **Flip a stretch** (`flip_one_segment`); main technique: `maximum_subarray`.
  Maximize the count of ones after flipping one contiguous segment of a binary array, mapping bits to plus or minus one.

- **Single trade** (`stock_single_trade`); main technique: `maximum_subarray`.
  Find the maximum of a_j - a_i over i < j, or zero if negative.

- **Worst stretch** (`min_sum_stretch`); main technique: `maximum_subarray`.
  Find the minimum sum of a nonempty contiguous subarray.

**Review note:** Kadane variant. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_polynomial_product (test)

**Query:** Multiply two polynomials with a hundred thousand coefficients each and print the product coefficients.

**Normalized task:** Fast polynomial multiplication.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Needs FFT/NTT; outside the catalog. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.

### test_job_assignment (test)

**Query:** Assign N workers to N jobs one-to-one, minimizing the total cost from a cost table.

**Normalized task:** Minimum-cost perfect assignment.

**Relevant records:**

- None. Out-of-catalog topic; checked that no record covers it.

**Review note:** Needs the Hungarian method or min-cost flow; outside the catalog. Labelled 2026-12-06 by automated review against all 301 records.

**Decision (automated review, 2026-12-06):** Approved as listed.
