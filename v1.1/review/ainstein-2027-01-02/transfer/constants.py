"""Rational-arithmetic implication from stated background assumptions to uniform force bounds."""
from fractions import Fraction as F
import csv
def check(row,strong=False):
    a=F(int(row['a_up_1e4']),10000);H=F(int(row['H_up_1e5']),100000)
    assert 0<a<5 and 0<H<F(3,100)
    A=F(3,4*8101);k=F(817,1000)
    assert 181**2*A>3 and k*k>F(2,3)
    delta=181*H
    ca=F(6*113*90,200*8101)*delta
    acc=3*F(245,100)*H*H+2*A*delta*k*(91+delta)
    am=a/(1-a*H*(F(48,100) if strong else F(9,20)))
    G=am*am*(3*H*H+k*acc/2+ca)+F(151,1000)
    assert am<(F(45,10) if strong else F(445,100)) and ca<F(1,4) and G<(F(42,10) if strong else F(41,10))
    return float(am),float(G)
if __name__=='__main__':
    rows=list(csv.DictReader(open('envelope.csv')))
    assert len(rows)==22
    for x in [F(24,10),F(461,100)]:
        assert -4360-756*x+56*x*x < -5850
    print('a upper, G lower magnitude',list(map(max,zip(*[check(r) for r in rows]))))
    for x in [F(23,10),F(691,100)]:
        assert -4360-756*x+56*x*x < -5800
    print('Strong envelope',list(map(max,zip(*[check(r,True) for r in rows]))))
