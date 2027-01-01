"""Step 2 of v1.1/SAFE.md: the same waves on finer grids and with half the time step.   python grid_match.py N cfl k seed      (waves drawn on a grid of 48, L = 16, all four carriers, loss with its condition and the charge on the books)"""
import sys,shake_all as s
N,cfl,k,seed=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4])
rows,end=s.go(N,k,.55,.425,seed=seed,quiet=1,top=-.0125,y2top=.21,L=16.,tend=60.,base=48,cfl=cfl);print('grid %d step %.2f k %.2f seed %d: %s | largest h %.1f, last h %.2f'%(N,cfl,k,seed,end,rows[:,4].max(),rows[-1,3]),flush=True)
