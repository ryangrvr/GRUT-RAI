"""Finer grid, spatial stencil and low-mass comparisons. Selected after the first 200-floor cases."""
from measure import batch
if __name__=='__main__':
    jobs=[(16,64,1,172.52,B,4/B,4) for B in (200,400)]
    jobs+=[(16,N,1,172.52,200,.02,2) for N in (32,48,64)]
    jobs+=[(16,48,s,172.10,200,.02,4) for s in (1,6)]
    jobs+=[(16,96,1,172.52,200,.02,4)]
    batch('extend',jobs,5)
