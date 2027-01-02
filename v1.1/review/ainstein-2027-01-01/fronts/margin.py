"""Exploratory follow-through at the disputed mass and side 32."""
from measure import batch
if __name__=='__main__':
    batch('margin',[(32,N,s,172.10,200,.02,4) for N in (64,96) for s in (1,3)],4)
