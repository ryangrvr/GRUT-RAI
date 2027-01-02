from sim import *
if __name__=='__main__':
    jobs=[(48,16,s,'fresh',.025,4,172.52) for s in range(73,81)]
    jobs+=[(72,24,s,'light',.02,4,172.10) for s in range(1,9)]
    run('fresh',jobs,6)
