from sim import *
if __name__=='__main__':
    jobs=[(N,24,s,'light',.02,4,172.10) for N,seeds in [(128,(1,4)),(96,range(1,9))] for s in seeds]
    run('spatial',jobs,6)
