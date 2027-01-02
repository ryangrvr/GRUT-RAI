"""Add read-only maxima of the separate momentum impulses to the original kernel."""
from pathlib import Path
import subprocess
def build():
    s=Path('swing.c').read_text()
    def patch(a,b):
        nonlocal s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    patch('double *row=out+4*t','double *row=out+9*t')
    patch('halo(Y,n,S,M);','double potential=0,metric=0,space=0,rem=0,vel=0;\n        halo(Y,n,S,M);')
    patch('}else{\n                    #pragma omp simd','}else{\n                    #pragma omp simd reduction(max:potential,metric,space,rem)')
    patch('q[v]+=kick*(speed', '''potential=fmax(potential,fabs(kick*eps*.25*r*sm*bx*Y[v]*a3));
                        metric=fmax(metric,fabs(kick*eps*.5*r*yx*mass[v]/Y[v]));
                        space=fmax(space,fabs(kick*eps*.25*kin*g*yx*grad[v]));
                        rem=fmax(rem,fabs(kick*a3*(du-2*A*K6*K6*(1+2*B*B-e*B)*z[v])));
                        q[v]+=kick*(speed''')
    patch('#pragma omp simd\n            for(int k=0;k<n;k++){\n                int v=o+k;double zh', '#pragma omp simd reduction(max:vel)\n            for(int k=0;k<n;k++){\n                int v=o+k;double zh')
    patch('pz[v]+=.5*kin', 'vel=fmax(vel,fabs(.5*kin*d*eps*yx*inv*inv*norm));\n                pz[v]+=.5*kin')
    patch('    }\n    free(mem);','        row[4]=potential;row[5]=metric;row[6]=space;row[7]=rem;row[8]=vel;\n    }\n    free(mem);')
    Path('observe.c').write_text(s)
    subprocess.run('gcc -O3 -fopenmp-simd -march=native -ffast-math -fPIC -shared -o observe.so observe.c -lm'.split(),check=True)
if __name__=='__main__':build()
