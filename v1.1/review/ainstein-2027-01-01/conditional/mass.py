"""Exploratory controls. At fixed k the linear initial modes and heating are identical.
Only the radial-law quartic changes in the branch's mass prescription."""
from box import rare,w,batch
import sys
if __name__=='__main__':
    mt=float(sys.argv[1])
    assert mt in (172.0,172.52)
    w.c=rare.hill(mt)
    batch([(N,16,s,19.27,.05,32) for N in (32,48) for s in range(9)]
          +[(72,24,s,19.27,.05,32) for s in range(3)],4)
