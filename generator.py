#!/usr/bin/env python3
import random

def gen(n_max=20, k_max=5, t=10):
    out = []
    for _ in range(t):
        n = random.randint(1, n_max)
        k = random.randint(0, min(k_max, n))
        a = [random.randint(-10, 10) for _ in range(n)]
        out.append((n,k,a))
    return out

if __name__ == '__main__':
    cases = gen()
    for (n,k,a) in cases:
        print(n,k)
        print(' '.join(map(str,a)))
