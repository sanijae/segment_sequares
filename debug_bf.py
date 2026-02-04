#!/usr/bin/env python3
from itertools import combinations

def eval_segments(n, a, segs):
    total = 0
    for l,r in segs:
        total += sum(a[l-1:r]) + (r-l+1)**2
    return total


def brute_with_segs(n, k, a):
    best = -10**18
    best_segs = None
    def back(start, chosen):
        nonlocal best, best_segs
        val = eval_segments(n, a, chosen)
        if val > best:
            best = val
            best_segs = list(chosen)
        if len(chosen) == k:
            return
        for l in range(start, n):
            for r in range(l, n):
                chosen.append((l+1,r+1))
                back(r+1, chosen)
                chosen.pop()
    back(0, [])
    return best, best_segs

if __name__ == '__main__':
    n=4; k=2; a=[-3,-3,4,-1]
    best,best_segs = brute_with_segs(n,k,a)
    print('brute best=',best)
    print('segs=',best_segs)
