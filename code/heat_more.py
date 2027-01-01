"""After the first results of v1.1/HEAT.md: the loss into top quarks as it is at each moment (3 y^2/16 pi = 0.0125 times the beat of the relation), and not as one number.   python heat_more.py what seed     what: std (the grid of the scan), fine (64, L = 20, the grid of Version 1), long (150 beats)"""
import sys,shake_all as s
what,seed=sys.argv[1],int(sys.argv[2])
J=dict(std=[(48,16.,60.,k) for k in(1.45,1.5,1.55,1.6,1.65,1.7)],fine=[(64,20.,60.,k) for k in(1.45,1.5,1.55,1.6)],long=[(48,16.,150.,k) for k in(1.4,1.45,1.5)])[what]
for N,L,T,k in J:
    rows,end=s.go(N,k,.55,.425,seed=seed,quiet=1,top=-.0125,L=L,tend=T);print('%s: grid %d L %.0f to %.0f, k %.2f seed %d: %s | largest h %.1f, last h %.2f'%(what,N,L,T,k,seed,end,rows[:,4].max(),rows[-1,3]),flush=True)
