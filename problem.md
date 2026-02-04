Title: Segment Bonuses (Div1/Div2)

Problem statement

You are given an integer array a of length n and an integer k. You may choose at most k disjoint subarrays (segments). For each chosen segment [l..r], you receive a reward equal to sum_{i=l..r} a[i] + (r-l+1)^2 (the ordinary sum plus the square of the segment length). Segments chosen must be pairwise disjoint. Your task is to maximize the total reward.

Input
- First line: two integers n and k (1 ≤ n ≤ 2e5, 0 ≤ k ≤ 200)
- Second line: n integers a1, a2, ..., an (|ai| ≤ 1e9)

Output
- A single integer: the maximum total reward you can obtain.

Notes
- It is allowed to choose fewer than k segments, including choosing none (in which case reward is 0).
- The answer fits in 64-bit signed integer arithmetic.

Example
Input
5 2
1 2 3 4 5

Output
40

Explanation: choose the whole array [1..5] with sum 15 and bonus 25, total 40.

Constraints & Complexity
- Expected solution runs in O(k * n) using Convex Hull Trick (amortized O(1) per transition).
- Time limit: 2 seconds. Memory: 256 MB.

Originality
This problem uses a segment selection with a quadratic length bonus that yields a DP transition optimizable with CHT. It is crafted to avoid direct repetition of known problems (e.g., classic k segment sum without quadratic bonus).