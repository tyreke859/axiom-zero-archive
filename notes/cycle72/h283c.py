
import numpy as np
from scipy.stats import spearmanr
R=np.loadtxt("h283b_windows.txt"); names=open("h283b_windows.txt").readline().split()[3:]
for drop in (0,2,4):
    X=R[drop:]
    print("drop first",drop,"windows (Lmax from %.2f):"%X[0,1], {n:(round(spearmanr(X[:,1],X[:,2+j])[0],2),round(spearmanr(X[:,1],X[:,2+j])[1],3)) for j,n in enumerate(names) if "@1000" in n or n=="s^2@100"})
