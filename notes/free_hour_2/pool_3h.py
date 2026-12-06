"""Pool gc_grow3h.out rows: success by whether the most polar founder sat in column A, and the most hydrophobic in U (E025)."""
import re
t=open('gc_grow3h.out').read().split('sim=KD')
for name,blk in zip(['PR','KD'],t):
    rows=re.findall(r"\('(\w)', '(\w)'\): [\d.]+ \((\d+)/(\d+)\)",blk)
    f=lambda L:(sum(a for a,b in L),sum(b for a,b in L),round(sum(a for a,b in L)/sum(b for a,b in L),4))
    g=lambda cond:[(int(s),int(n)) for lo,hi,s,n in rows if cond(lo,hi)]
    print(name,'polar-in-A',f(g(lambda lo,hi:hi=='A')),'polar-elsewhere',f(g(lambda lo,hi:hi!='A')),
          '| hydrophobic-in-U',f(g(lambda lo,hi:lo=='U')),'elsewhere',f(g(lambda lo,hi:lo!='U')))
