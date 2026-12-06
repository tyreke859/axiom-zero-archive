"""Check Shaska's claim (arXiv 2607.20210) that the Alpöge map is equivariant for the grading wt(x,y,z)=(1,-1,-2)."""
import sympy as sp
x,y,z,t=sp.symbols('x y z t')
s=x*y; u=1+s
F=[u**3*z+y**2*u*(4+3*s), y+3*x*u**2*z+3*x*y**2*(4+3*s), 2*x-3*x**2*y-x**3*z]
sub={x:t*x,y:y/t,z:z/t**2}
for i,f in enumerate(F):
    g=sp.simplify(sp.expand(f.subs(sub,simultaneous=True))/sp.expand(f))
    print(f"F{i+1}: f(t·x, y/t, z/t²) / f = {g}")
