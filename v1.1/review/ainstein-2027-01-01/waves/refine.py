from bound import *
if __name__=='__main__':
    evolve_linear(16,8)
    jobs=[(t,0,1,d) for t in (20.5,21,21.5,22,22.5,23,23.5,24) for d in (.02,.01)]
    with mp.get_context('fork').Pool(4) as p:
        write('late','t lifted factor a local typical_curvature nu_height nu_joint curvature dr stop'+outcome,p.imap(test,jobs))
