
import numpy as np, itertools
rng=np.random.default_rng(1)
tab="""1 1755 2 14 1761 6 144.1
2 1766 6 18.6 1769 9 193
3 1775 6 12 1778 5 264.2
4 1784 9 15.9 1788 2 235.3
5 1798 4 5.3 1805 2 82
6 1810 7 0 1816 5 81.2
7 1823 5 0.1 1829 11 119.2
8 1833 11 12.2 1837 3 244.9
9 1843 7 17.6 1848 2 219.9
10 1855 12 6 1860 2 186.2
11 1867 3 9.9 1870 8 234
12 1878 12 3.7 1883 12 124.4
13 1890 3 8.3 1894 1 146.5
14 1902 1 4.5 1906 2 107.1
15 1913 7 2.5 1917 8 175.7
16 1923 8 9.3 1928 4 130.2
17 1933 9 5.8 1937 4 198.6
18 1944 2 12.9 1947 5 218.7
19 1954 4 5.1 1958 3 285
20 1964 10 14.3 1968 11 156.6
21 1976 3 17.8 1979 12 232.9
22 1986 9 13.5 1989 11 212.5
23 1996 8 11.2 2001 11 180.3
24 2008 12 2.2 2014 4 116.4
25 2019 12 1.8 2024 10 160.9"""
R=np.array([[float(x) for x in l.split()] for l in tab.splitlines()])
n=R[:,0]; tmin=R[:,1]+(R[:,2]-0.5)/12; tmax=R[:,4]+(R[:,5]-0.5)/12; A=R[:,6]; Smin=R[:,3]
T=tmax-tmin; rate=(A-Smin)/T
def perm_p(x,y,N=20000):
    r=np.corrcoef(x,y)[0,1]; c=np.array([np.corrcoef(x,rng.permutation(y))[0,1] for _ in range(N)])
    return r, np.mean(np.abs(c)>=abs(r))
def spear(x,y):
    rx=np.argsort(np.argsort(x)); ry=np.argsort(np.argsort(y)); return np.corrcoef(rx,ry)[0,1]
for lab,m in [("1-25",n>=1),("1-24",n<=24),("10-25",n>=10),("10-24",(n>=10)&(n<=24)),("12-25",n>=12)]:
    r1,p1=perm_p(T[m],A[m]); r2,p2=perm_p(rate[m],A[m])
    # null for WE2 if A and T independent: permute T, recompute rate
    Am=A[m];Tm=T[m];Sm=Smin[m]
    nul=[np.corrcoef((Am-Sm)/rng.permutation(Tm),Am)[0,1] for _ in range(20000)]
    print(f"{lab:6s} N={m.sum():2d} WE1 r(T,A)={r1:+.3f} perm p={p1:.4f} spearman={spear(T[m],A[m]):+.3f} | WE2 r(rate,A)={r2:+.3f}  null(indep T) mean={np.mean(nul):+.3f} 95%={np.quantile(nul,.95):+.3f} p={np.mean(np.array(nul)>=r2):.4f}")
# log form
m=(n>=10)
b=np.polyfit(np.log(A[m]),T[m],1); print("T vs lnA slope (10-25):",b)
print("T range", T.min().round(2), T.max().round(2), "per-cycle T:", dict(zip(n.astype(int),T.round(2))))
