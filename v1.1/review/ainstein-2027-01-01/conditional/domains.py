"""Exploratory follow-up after seeing the box-size dependence of the frozen mean."""
from box import batch
if __name__=='__main__':
    jobs=[(N,L,s,19.27,.05,32) for s in range(1,9) for N,L in ((48,24),(72,24),(64,32))]
    jobs += [(96,32,s,19.27,.05,32) for s in range(9)]
    batch(jobs,5)
