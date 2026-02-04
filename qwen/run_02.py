# Qwen attempt 2 (weighted interval scheduling greedy) -- incorrect on some cases
# Strategy: enumerate all segments, sort by (value) and pick disjoint top-k by earliest end (greedy). Fails when overlapping interactions cause suboptimality.

def solve():
    import sys
    it = iter(sys.stdin.read().strip().split())
    n = int(next(it)); k = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    segs = []
    for l in range(n):
        s = 0
        for r in range(l, n):
            s += a[r]
            segs.append((-(s + (r-l+1)**2), r, l))
    segs.sort()
    taken = [False]*n
    total = 0
    cnt = 0
    for negv, r, l in segs:
        if cnt == k: break
        if any(taken[i] for i in range(l, r+1)): continue
        total += -negv
        for i in range(l, r+1): taken[i] = True
        cnt += 1
    print(total)

if __name__ == '__main__':
    solve()
