Idea development and refinements

Initial concept
- I wanted a Div1/Div2-level DP problem that requires a classic optimization technique (Convex Hull Trick) but framed around segment selection rather than long-known formulations.
- The quadratic bonus on segment length seemed promising: bonuses like length^2 make transitions contain squared index terms which are linear in i when rearranged, enabling CHT.

Rejected variants
- Using linear length bonus (just +L) makes the problem trivial with greedy or simple prefix tricks.
- Bonus of arbitrary convex functions was considered but risked losing monotonicity/linearity that enables an efficient solution.
- Allowing overlapping segments or costs made the problem devolve into NP-hard variants.

Final formulation rationale
- Each segment reward = sum(segment) + (len)^2. Using prefix sums, the DP transition becomes:
  dp_t[i] = pref[i] + i^2 + max_{j < i} (dp_{t-1} [j] - pref[j] + j^2 - 2*j*i)
  which is a max over lines of form m_j * x + b_j with m_j = -2*j and x = i.
- Slopes m_j are monotone (strictly decreasing) and queries x = i are increasing, so we can use a monotone deque-based CHT for O(1) amortized per query per layer.

Why this is a good CP problem
- It is original in combining k-segment selection with a quadratic length bonus.
- It forces recognizing algebraic transformation and using CHT correctly (including details like handling j=0 and maintaining prefix maxima between layers).
- It is performant but non-trivial to implement (careful integer transitions and monotone hull maintenance).

Development notes
- Early drafts used bonus len^3 (too hard and not linearizable).
- I tested sample and random small instances against brute-force DP to ensure correctness.
- Complexity chosen as k ≤ 200 to make O(k*n) feasible in Python for n up to 2e5.
