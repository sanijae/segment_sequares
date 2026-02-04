#!/usr/bin/env python3
import random
import subprocess
import sys
from itertools import combinations

# brute from solution_bf.py

def eval_segments(n, a, segs):
    total = 0
    for l,r in segs:
        total += sum(a[l-1:r]) + (r-l+1)**2
    return total

def brute(n, k, a):
    best = 0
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


def run_solution(n,k,a):
    inp = str(n) + " " + str(k) + "\n" + " ".join(map(str,a)) + "\n"
    p = subprocess.run([sys.executable, "solution.py"], input=inp.encode(), stdout=subprocess.PIPE)
    return int(p.stdout.decode().strip())


def main():
    # deterministic random
    random.seed(1)
    for t in range(200):
        n = random.randint(1,10)
        k = random.randint(0,n)
        a = [random.randint(-10,10) for _ in range(n)]
        ok = None
        sol = run_solution(n,k,a)
        bf = brute(n,k,a)
        if sol != bf:
            print("Mismatch on test:", n,k,a)
            print("solution:", sol)
            print("brute:", bf)
            return 2
    print("All tests passed (200 random small tests)")
    return 0

if __name__ == '__main__':
    sys.exit(main())
