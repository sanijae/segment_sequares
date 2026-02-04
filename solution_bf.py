#!/usr/bin/env python3
# Brute force solution for testing small n (exhaustive choose non-overlapping segments)
from itertools import combinations

def eval_segments(n, a, segs):
    total = 0
    for l,r in segs:
        total += sum(a[l-1:r]) + (r-l+1)**2
    return total

def brute(n, k, a):
    best = 0
    segs = []
    # generate all possible segment combinations up to k using recursion/backtracking
    def back(start, chosen):
        nonlocal best
        best = max(best, eval_segments(n, a, chosen))
        if len(chosen) == k:
            return
        for l in range(start, n):
            for r in range(l, n):
                chosen.append((l+1,r+1))
                back(r+1, chosen)
                chosen.pop()
    back(0, [])
    return best

if __name__ == '__main__':
    # simple self test
    tests = [
        (5,2,[1,2,3,4,5]),
        (5,2,[-1,-2,-3,-4,-5]),
        (6,2,[5,-10,5,-10,5,-10]),
        (7,3,[1,2,-1,3,-2,4,1])
    ]
    for n,k,a in tests:
        print(brute(n,k,a))
