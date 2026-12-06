"""T01 Cycle 0: independent exact check of the claimed Alpöge–Fable (Claude Fable 5) Jacobian-conjecture counterexample,
map as transcribed in github.com/MMVFIRM/alpoge-fable-jacobian-counterexample README (third-party; cross-check vs original X post next cycle)."""
import sympy as sp
x,y,z=sp.symbols('x y z'); s=x*y; u=1+s
F=sp.Matrix([u**3*z+y**2*u*(4+3*s), y+3*x*u**2*z+3*x*y**2*(4+3*s), 2*x-3*x**2*y-x**3*z])
J=F.jacobian([x,y,z]); d=sp.expand(J.det())
print("det J =",d)
pts=[(0,0,sp.Rational(-1,4)),(1,sp.Rational(-3,2),sp.Rational(13,2)),(-1,sp.Rational(3,2),sp.Rational(13,2))]
imgs=[tuple(sp.nsimplify(e.subs({x:a,y:b,z:c})) for e in F) for a,b,c in pts]
for p,i in zip(pts,imgs): print(p,"->",i)
print("distinct inputs:",len(set(pts))==3,"| single image:",len(set(imgs))==1,"| total degree:",max(sp.Poly(e,x,y,z).total_degree() for e in F))
