
import numpy as np
T,V=np.load('/workspace/axiom-zero/notes/cycle48/merged.npy')
k=12; Vs=np.convolve(V,np.ones(k)/k,mode='same')
a=(T>=2009.8)&(T<2010.6); b=(T>=2011.0)&(T<2011.8)
print('4-mo smoothed max early 2010',Vs[a].max().round(2),'at',T[a][Vs[a].argmax()].round(2),'min 2011',Vs[b].min().round(2),'at',T[b][Vs[b].argmin()].round(2),'drop',(Vs[a].max()-Vs[b].min()).round(2))
c=(T>=2012.3)&(T<2013.0); print('rebound level late 2012',Vs[c].max().round(2))
