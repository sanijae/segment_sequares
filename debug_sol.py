#!/usr/bin/env python3
import sys

# copy CHT and solve logic but print DP states
class Line:
    __slots__ = ('m','b')
    def __init__(self,m,b):
        self.m=m;self.b=b
    def val(self,x):
        return self.m*x + self.b

class MonotoneCHT:
    def __init__(self):
        self.deq=[]
    @staticmethod
    def _bad(l1,l2,l3):
        return (l2.b - l1.b) * (l2.m - l3.m) >= (l3.b - l2.b) * (l1.m - l2.m)
    def add_line(self,m,b):
        new=Line(m,b)
        deq=self.deq
        while len(deq)>=2 and MonotoneCHT._bad(deq[-2],deq[-1],new):
            deq.pop()
        deq.append(new)
    def query(self,x):
        deq=self.deq
        while len(deq)>=2 and deq[1].val(x) >= deq[0].val(x):
            deq.pop(0)
        return deq[0].val(x)


def solve_and_debug(n,k,a):
    pref=[0]*(n+1)
    for i in range(1,n+1): pref[i]=pref[i-1]+a[i-1]
    best_prev=[0]*(n+1)
    best_cur=[0]*(n+1)
    print('pref=',pref)
    for t in range(1,k+1):
        print('t=',t)
        cht=MonotoneCHT()
        cht.add_line(0, best_prev[0]-pref[0]+0)
        best_cur[0]=0
        for i in range(1,n+1):
            best_line = cht.query(i)
            val_end = pref[i] + i*i + best_line
            best_cur[i] = max(best_cur[i-1], val_end)
            print(f'i={i}, best_line={best_line}, val_end={val_end}, best_cur[{i}]={best_cur[i]}')
            m_j = -2*i
            b_j = best_prev[i] - pref[i] + i*i
            cht.add_line(m_j,b_j)
        print('best_cur after t=',best_cur)
        best_prev, best_cur = best_cur, best_prev
    print('final answer=',best_prev[n])

if __name__=='__main__':
    n=4; k=2; a=[-3,-3,4,-1]
    solve_and_debug(n,k,a)
