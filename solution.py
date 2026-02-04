#!/usr/bin/env python3
import sys

# Convex Hull Trick for maximum queries with decreasing slopes and increasing x queries
class Line:
    __slots__ = ('m','b')
    def __init__(self, m, b):
        self.m = m
        self.b = b
    def val(self, x):
        return self.m * x + self.b

from fractions import Fraction

class MonotoneCHT:
    def __init__(self):
        # We invert slopes and x to ensure intersections are increasing.
        # Store lines as (m2, b, x_left) where m2 = -m (so m2 increases as j increases)
        # and x_left is the maximum x' (where x' = -x) for which this line is optimal
        self.hull = []

    def add_line(self, m, b):
        # store with inverted slope
        m2 = -m
        b2 = b
        if not self.hull:
            self.hull.append((m2, b2, Fraction(-10**30)))
            return
        while True:
            last_m2, last_b2, last_x = self.hull[-1]
            if last_m2 == m2:
                if b2 <= last_b2:
                    return
                else:
                    self.hull.pop()
                    if not self.hull:
                        self.hull.append((m2, b2, Fraction(-10**30)))
                        return
                    continue
            # intersection in x' coordinates
            x = Fraction(b2 - last_b2, last_m2 - m2)
            if x <= last_x:
                self.hull.pop()
                if not self.hull:
                    self.hull.append((m2, b2, Fraction(-10**30)))
                    return
                continue
            else:
                self.hull.append((m2, b2, x))
                return

    def query(self, x):
        # convert to x' = -x
        xq = -x
        if not self.hull:
            return 10**18
        lo = 0
        hi = len(self.hull) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.hull[mid][2] <= xq:
                lo = mid
            else:
                hi = mid - 1
        m2, b2, _ = self.hull[lo]
        # convert back to original value: (-m2)*x + b2
        return -m2 * x + b2


def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    k = int(next(it))
    a = [0] * (n+1)
    for i in range(1, n+1):
        a[i] = int(next(it))
    pref = [0] * (n+1)
    for i in range(1, n+1):
        pref[i] = pref[i-1] + a[i]

    # best_prev[j] = best using up to t-1 segments in prefix j
    best_prev = [0] * (n+1)  # for t=0 all zeros
    best_cur = [0] * (n+1)

    for t in range(1, k+1):
        cht = MonotoneCHT()
        # j=0 line
        # m_j = -2*j, b_j = best_prev[j] - pref[j] + j^2
        cht.add_line(0, best_prev[0] - pref[0] + 0)
        best_cur[0] = 0
        for i in range(1, n+1):
            # query for x = i
            best_line = cht.query(i)
            val_end = pref[i] + i*i + best_line
            # best_cur[i] is max between not taking any segment ending at i or previous best
            best_cur[i] = max(best_cur[i-1], val_end)
            # add line for j = i
            m_j = -2 * i
            b_j = best_prev[i] - pref[i] + i*i
            cht.add_line(m_j, b_j)
        best_prev, best_cur = best_cur, best_prev
    print(best_prev[n])

if __name__ == '__main__':
    solve()
