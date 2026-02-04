# Qwen attempt 3 (incorrect DP - ignores prefix maxima)
# Strategy: simply do dp[i] = max over j<i of dp[j] + sum(j+1..i) + (i-j)^2, but dp is "end at j" only, so overlapping can be allowed incorrectly.

def solve():
    import sys
    it = iter(sys.stdin.read().strip().split())
    n = int(next(it)); k = int(next(it))
    a = [0]+[int(next(it)) for _ in range(n)]
    pref = [0]*(n+1)
    for i in range(1,n+1): pref[i]=pref[i-1]+a[i]
    dp = [0]*(n+1)
    for t in range(1,k+1):
        new = [0]*(n+1)
        for i in range(1,n+1):
            best = 0
            for j in range(0,i):
                best = max(best, dp[j] + (pref[i]-pref[j]) + (i-j)**2)
            new[i] = best
        dp = new
    print(max(dp))

if __name__ == '__main__':
    solve()
