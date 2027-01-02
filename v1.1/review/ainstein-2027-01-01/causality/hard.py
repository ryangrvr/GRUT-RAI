"""Exploratory 3D impulses matching the radial interventions at the origin."""
from twins import batch
if __name__=='__main__':
    batch('hard',[(N,1,.02,eps,4) for N in (32,48,64) for eps in (-2.,-1.,1.)])
