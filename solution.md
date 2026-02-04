Solution overview and proof of correctness

Observation and DP formulation
Let pref[i] denote the prefix sum of a up to index i (pref[0]=0).
Define best_{t}[i] as the maximum total reward achievable using at most t segments in the prefix of length i (indices 1..i).
We compute layer by layer where dp_end[i] is the best reward where a segment ends exactly at i (using exactly t segments) and best_t[i] = max(best_t[i-1], dp_end[i]).

Transition when the last segment is [j+1..i] (0 ≤ j < i):
- Segment sum = pref[i] - pref[j]
- Length = i - j
- Bonus = (i-j)^2
Hence
dp_end[i] = max_{0 ≤ j < i} (best_{t-1}[j] + (pref[i]-pref[j]) + (i-j)^2)
= pref[i] + i^2 + max_{j} (best_{t-1}[j] - pref[j] + j^2 - 2*j*i)

This is of form pref[i] + i^2 + max_j (m_j * i + b_j) where m_j = -2*j, b_j = best_{t-1}[j] - pref[j] + j^2.
So every j corresponds to a line y = m_j*x + b_j. We need to query the maximum for x = i.

Convex Hull Trick (CHT) usage
- Slopes m_j are strictly decreasing as j increases (m_{j+1} = -2*(j+1) < m_j)
- i is processed in increasing order, thus queries x are increasing. This allows a deque-based monotone CHT with integer arithmetic.
- We maintain lines in the deque; while the front of deque is worse than the next line for current x, pop it.
- When adding a new line, remove last line(s) that become unnecessary based on intersection points.

Complexity
- Each layer (for fixed t) we perform O(n) adds and O(n) queries. With monotone deque CHT this is amortized O(1) per operation.
- Total time O(k * n). For constraints n ≤ 2e5 and k ≤ 200 this is feasible in Python with optimized code.

Implementation details
- Use Python integers (no overflow concerns).
- Maintain best arrays of length n+1, indices from 0..n (j=0 allowed).
- Initialize best_{0}[i] = 0 for all i (using 0 segments yields zero reward).
- Answer is best_{≤k}[n] after processing up to k layers.

Correctness
- The algebraic transformation is exact; enumerating j covers all possible previous segment endpoints.
- Since we take maximum over all j and preserve prefix maxima for best_{t-1}[j], the DP is consistent with the non-overlapping requirement.
- CHT gives exact maxima as lines are manipulated using exact integer comparisons (no floating errors).
