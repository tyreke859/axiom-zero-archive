# H38.1 held-out: cross-network duplicate shell just beyond the 100 km association radius
import sys, numpy as np
sys.argv=['x']; exec(open('s2_comcat.py').read().split("if __name__")[0])
def test(lab,E):
    P=pairs(E,tmax=64); out={}
    for kind in ('cross','same'):
        for lo,hi in [(0,50),(50,100),(100,150),(150,200),(200,300)]:
            for a,b in [(0,8),(16,32)]:
                n=0; eq=0
                for dt,d,i,j in P:
                    if not (a<=dt<b and lo<=d<hi): continue
                    x,y=E[int(i)],E[int(j)]
                    if (x[4]!=y[4])!=(kind=='cross'): continue
                    n+=1; eq+=abs(x[3]-y[3])<=0.2
                out[(kind,lo,a)]=(n,eq)
    print('==',lab,'events',len(E))
    for kind in ('cross','same'):
        print(kind,' '.join(f'{lo}-{hi}km dt<8:{out[(kind,lo,0)][0]}(eq{out[(kind,lo,0)][1]}) 16-32:{out[(kind,lo,16)][0]}' for lo,hi in [(0,50),(50,100),(100,150),(150,200),(200,300)]))
    c50=out[('cross',50,0)][0]; c100=out[('cross',100,0)][0]+out[('cross',150,0)][0]; e100=out[('cross',100,0)][1]+out[('cross',150,0)][1]
    s50=out[('same',50,0)][0]; s100=out[('same',100,0)][0]+out[('same',150,0)][0]
    print(f'(a) cross dt<8: 100-200 {c100} vs 50-100 {c50}  ratio {c100/max(c50,1e-9):.2f}   (b) same: {s100} vs {s50}  ratio {s100/max(s50,1e-9):.2f}   (c) eq share {e100}/{c100}={e100/max(c100,1):.2f}')
test('HELD-OUT 1975-1999 M>=4.5',load('old_*.csv'))
test('2000-2025 M>=4.5 (discovery set, post hoc)',load('glob_*.csv'))
