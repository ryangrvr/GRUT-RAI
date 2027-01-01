"""Test 2 of SWAP_TEST.md, the one number: put one family, its forces and one Higgs relation in by hand. Which electric charges does the usual theory then allow?   python swap_charges.py"""
import sympy as sp
q,u,d,l,e,n,h=y=sp.symbols('q u d l e n h',real=True)                       # y of: quark pair, anti-up, anti-down, electron-neutrino pair, anti-electron, anti-neutrino, Higgs relation
ties=[q+u+h,q+d-h,l+e-h,l+n+h]                                            # every kind gets its weight from the relation (neutrinos too, and not by being their own opposite)
sums=dict(weak=3*q+l,color=2*q+u+d,gravity=6*q+3*u+3*d+2*l+e+n,cube=6*q**3+3*u**3+3*d**3+2*l**3+e**3+n**3)
def left(eqs):
    s=sp.solve(eqs,y,dict=True);return s
s=left(ties+[sums['weak'],sums['color'],sums['gravity']]);s=[{k:sp.factor(v) for k,v in a.items()} for a in s];print('with ties and the three simple sums:',s)
for a in s:
    c=sp.simplify(sums['cube'].subs(a));f=sorted(set().union(*[v.free_symbols for v in a.values()]),key=str);print('   the sum of the cubes is then',c,'by itself; free numbers left:',f)
# electric charge = weak part + y ; unit: the Higgs relation has y = 1/2, so that its quiet half is neutral
eps=sp.Symbol('eps',real=True);b=s[0];sol=sp.solve([b.get(h,h)-sp.Rational(1,2),b.get(n,n)+eps],list(set().union(*[v.free_symbols for v in b.values()])),dict=True)[0]
Y={k:sp.simplify(b.get(k,k).subs(sol)) for k in y};Q=dict(neutrino=Y[l]+sp.Rational(1,2),electron=Y[l]-sp.Rational(1,2),up=Y[q]+sp.Rational(1,2),down=Y[q]-sp.Rational(1,2));Q={k:sp.simplify(v) for k,v in Q.items()}
print('charges, with one number eps that nothing fixes:',Q);print('proton %s, neutron %s, hydrogen atom %s'%(sp.simplify(2*Q['up']+Q['down']),sp.simplify(Q['up']+2*Q['down']),sp.simplify(2*Q['up']+Q['down']+Q['electron'])))
print('all four kinds of weight still allowed:',[sp.simplify(t.subs(Y)) for t in ties],'; all sums still zero:',[sp.simplify(v.subs(Y)) for v in sums.values()])
maj=sp.solve(ties+[sums['weak'],2*n],y,dict=True);print('if the neutrino were its own opposite (2n = 0), the free numbers were',sorted(set().union(*[v.free_symbols for v in maj[0].values()]),key=str),'-> only the unit, and all charges exact')
