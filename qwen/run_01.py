# Qwen attempt 1 (greedy by local positive segments) -- incorrect
# Strategy: pick up to k disjoint maximum sum segments (Kadane-like) greedily; ignore quadratic interaction.

def solve():
    import sys
    it = iter(sys.stdin.read().strip().split())
    n = int(next(it)); k = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    segs = []
    used = [False]*n
    def best_segment():
        best = (-10**30, -1, -1)
        for i in range(n):
            if used[i]: continue
            s = 0
            for j in range(i, n):
                if any(used[t] for t in range(i,j+1)): break
                s += a[j]
                val = s + (j-i+1)**2
                if val > best[0]: best = (val, i, j)
        return best

    total = 0
    for _ in range(k):
        val,i,j = best_segment()
        if val <= 0: break
        total += val
        for t in range(i, j+1): used[t] = True
    print(total)

if __name__ == '__main__':
    solve()
