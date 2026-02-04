#!/usr/bin/env python3
import solution

def inspect(n,k,a):
    pref=[0]*(n+1)
    for i in range(1,n+1): pref[i]=pref[i-1]+a[i-1]
    best_prev=[0]*(n+1)
    best_cur=[0]*(n+1)
    for t in range(1,k+1):
        cht = solution.MonotoneCHT()
        cht.add_line(0, best_prev[0] - pref[0] + 0)
        print('t=',t,'initial hull=',getattr(cht,'hull',None))
        best_cur[0]=0
        for i in range(1,n+1):
            best_line = cht.query(i)
            val_end = pref[i] + i*i + best_line
            best_cur[i] = max(best_cur[i-1], val_end)
            print(f'i={i}, best_line={best_line}, val_end={val_end}, best_cur[{i}]={best_cur[i]}, hull={getattr(cht,"hull",None)}')
            m_j = -2 * i
            b_j = best_prev[i] - pref[i] + i*i
            cht.add_line(m_j, b_j)
        best_prev, best_cur = best_cur, best_prev
    print('final', best_prev[n])

if __name__=='__main__':
    n=7; k=6; a=[-5,1,7,1,-8,4,6]
    inspect(n,k,a)
