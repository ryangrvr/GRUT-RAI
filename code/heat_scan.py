"""Question 1 of v1.1/HEAT.md: where is the edge with all carriers on the grid?   python heat_scan.py which(0|1) top [N L tend]   -> lines: k, seed, end"""
import sys,shake_all as s
w,top=int(sys.argv[1]),float(sys.argv[2]);N=int(sys.argv[3]) if len(sys.argv)>3 else 48;L=float(sys.argv[4]) if len(sys.argv)>4 else 16.;T=float(sys.argv[5]) if len(sys.argv)>5 else 60.
for k in (1.4,1.5,1.55,1.6,1.65,1.7,1.8):
    for seed in(1,2,3):
        rows,end=s.go(N,k,.55,.425*w,seed=seed,quiet=1,top=top,L=L,tend=T);print('electric %d top %.2f k %.2f seed %d: %s | largest h %.1f, last h %.2f'%(w,top,k,seed,end,rows[:,4].max(),rows[-1,3]),flush=True)
