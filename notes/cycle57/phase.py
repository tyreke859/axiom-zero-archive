
import numpy as np, csv, datetime as dt
np.random.seed(0)
R=list(csv.DictReader(open('usgs_m55_1973_2025.csv')))
def jd(s):
    t=dt.datetime.strptime(s[:19],'%Y-%m-%dT%H:%M:%S').replace(tzinfo=dt.timezone.utc)
    return t.timestamp()/86400+2440587.5
J=np.array([jd(r['time']) for r in R]); M=np.array([float(r['mag']) for r in R])
LA=np.radians([float(r['latitude']) for r in R]); LO=np.radians([float(r['longitude']) for r in R])
Z=np.array([float(r['depth'] or 0) for r in R])
d2r=np.pi/180
def elong(j):
    T=(j-2451545.0)/36525
    s=lambda a:np.sin(a*d2r)
    lm=218.32+481267.881*T+6.29*s(134.9+477198.85*T)-1.27*s(259.2-413335.38*T)+0.66*s(235.7+890534.23*T)+0.21*s(269.9+954397.70*T)-0.19*s(357.5+35999.05*T)-0.11*s(186.6+966404.05*T)
    g=357.529+35999.050*T; ls=280.459+36000.770*T+1.915*s(g)+0.020*s(2*g)
    return np.mod(lm-ls,360)
# validation against known lunations (UTC): new 2000-01-06 18:14, full 2024-01-25 17:54, new 2024-01-11 11:57, full 1977-03-04 10:13
for lab,s,exp in [('new 2000-01-06 18:14','2000-01-06T18:14:00',0),('new 2024-01-11 11:57','2024-01-11T11:57:00',0),('full 2024-01-25 17:54','2024-01-25T17:54:00',180),('full 1977-03-04 10:13','1977-03-04T10:13:00',180)]:
    e=elong(np.array([jd(s)]))[0]; print('check',lab,'elong %.2f (expect %d)'%(e,exp))
E=elong(J)*d2r
def schuster(th):
    N=len(th); C=np.cos(th).sum(); S=np.sin(th).sum(); D2=C*C+S*S
    a=2*np.sqrt(D2)/N; ph=np.degrees(np.arctan2(S,C))%360
    return N, np.exp(-D2/N), a, ph
# Gardner-Knopoff forward declustering
o=np.argsort(-M,kind='stable'); flag=np.zeros(len(M),bool)
ts=np.argsort(J); Js=J[ts]
def dist(i,idx):
    c=np.sin(LA[i])*np.sin(LA[idx])+np.cos(LA[i])*np.cos(LA[idx])*np.cos(LO[idx]-LO[i])
    return 6371*np.arccos(np.clip(c,-1,1))
for i in o:
    if flag[i]: continue
    m=M[i]; L=10**(0.1238*m+0.983); T=10**(0.032*m+2.7389) if m>=6.5 else 10**(0.5409*m-0.547)
    a=np.searchsorted(Js,J[i]-0.0); b=np.searchsorted(Js,J[i]+T)
    idx=ts[a:b]; idx=idx[(idx!=i)&(M[idx]<=m)]
    if len(idx): flag[idx[dist(i,idx)<=L]]=True
main=~flag
print('N all',len(M),' mainshocks (GK fwd)',main.sum())
def rep(lab,sel):
    for k,nm in [(1,'monthly(phase)'),(2,'fortnightly(2*phase)')]:
        N,p,a,ph=schuster(k*E[sel]); 
        print(f'{lab:28s} {nm:22s} N={N:6d} p={p:.3g} amp={a:.4f} (2sd null {2*np.sqrt(2/N):.4f}) peak={ph:.0f}')
rep('all M>=5.5',np.ones(len(M),bool))
rep('declustered M>=5.5',main)
for lo,hi in [(5.5,6),(6,7),(7,10)]:
    rep(f'decl {lo}-{hi}',main&(M>=lo)&(M<hi))
rep('decl shallow<70km',main&(Z<70))
rep('decl deep>=70km',main&(Z>=70))
# frequency of events in 2-day windows around syzygy vs expected
w=np.radians(15) # +-15 deg elongation ~ +-1.2 days
for lab,sel in [('all',np.ones(len(M),bool)),('decl',main),('decl M>=7',main&(M>=7))]:
    e=E[sel]; near=((np.abs(np.angle(np.exp(1j*e)))<w)|(np.abs(np.angle(np.exp(1j*(e-np.pi))))<w)).mean()
    print(f'{lab}: fraction within +-15deg of new/full {near:.4f} vs uniform {4*15/360:.4f}, N={sel.sum()}')
# clustering inflation check: Schuster p distribution under random time shifts of the whole catalog vs shuffled independent
def shiftp(sel,k,n=400):
    ps=[];ps2=[]
    for _ in range(n):
        sh=np.random.uniform(0,3650)
        ps.append(schuster(k*elong(J[sel]+sh)*d2r)[1])
    return np.array(ps)
for lab,sel in [('all',np.ones(len(M),bool)),('decl',main)]:
    ps=shiftp(sel,2,200)
    print(f'{lab}: fraction of random catalog time-shifts with fortnightly Schuster p<0.05: {(ps<0.05).mean():.3f}, p<0.01: {(ps<0.01).mean():.3f}')
np.save('main.npy',main)
