from response import run
if __name__=='__main__':
    A=[(m,d) for m in (.25,1) for d in (.006,.012)]
    jobs=[(s,t,m,d,48,.025,80,32) for s in [2,3,4,5,6,8] for t,m,d in [('wave',*i) for i in A]+[('frozen',0,d) for d in (.006,.012)]+[('base',0,0)]]
    jobs+=[(s,t,m,d,48,.025,80,32) for s in [1,7] for t in ('matched','local') for m,d in A]
    jobs+=[(s,'wave',m,d,64,.025,80,32) for s in [1,7] for m,d in A]
    run('follow',jobs)
