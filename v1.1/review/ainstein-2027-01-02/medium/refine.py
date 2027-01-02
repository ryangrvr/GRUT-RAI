from stress import *
if __name__=='__main__':
    jobs=[(7,'bare',.25,.006,64,.025,80,32),(7,'bare',.25,.006,48,.0125,140,64)]
    jobs += [(s,'bare',.25,.006,48,.025,80,32) for s in [2,3,4,5,6,8]]
    run('bare',jobs)
    jobs=[(s,m,u,64,.025) for s,u in [(1,40),(7,40),(7,30)] for m in ('wave','frozen')]
    with mp.get_context('fork').Pool(6) as pool:
        write('refine','seed kind nu N dt'+outcome,pool.imap_unordered(stress,jobs))
