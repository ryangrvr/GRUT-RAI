"""Symbolic check of the nonlinear identity and of the force primitive."""
import sympy as s
b,e,k,q,t,u,L,I,xx,ff=s.symbols('beta e k eps t u lam I xx ff',real=True)
B=s.sqrt(s.Rational(2,3));C=s.sqrt(1+e**2)
def dx(f):return s.diff(f,b)*B*s.sqrt(1+b**2)
y=s.sqrt(1+b**2)/C
f=s.sqrt(y)
D=3*k*e*(e-b)/C**2
U=3*(b-e)**2/(4*C**2)
# t is sum F_i^2. Substitute it only after differentiating at fixed F.
V=U+q*(D*y*t+I)/2
Vx=dx(V)+q*L*u*dx(y)*t/2
R=xx+q*y*ff+4*V
boxX=Vx+q*dx(y)*ff/2
lhs=D+L*u+(dx(dx(f))*xx+dx(f)*boxX)/f-R/6
lead=(3*k-s.S.Half)*e*(e-b)/C**2+dx(s.atan(b))**2*xx/4
extra=-(y*ff+(D+L*u)*u)/(6*(1+b**2))-k*e**2*u/(2*C**2)+(L*u**2-2*I)/6
assert s.simplify((lhs-lead-L*u-q*extra).subs(t,u/y))==0
z,a,c0,c1,c2=s.symbols('z a c0 c1 c2',positive=True)
l=s.log(z)/2
J=z**2*(c0+c1*(l-s.S.One/4)+c2*(l*l-l/2+s.S.One/8))/2-a*z*(c0+c1*(l-s.S.Half)+c2*(l*l-l+s.S.Half))
assert s.expand(s.diff(J,z)-(z-a)*(c0+c1*l+c2*l*l))==0
print('Nonlinear trace identity and potential derivative both verified')
