from boxrun import *
if __name__=='__main__':
    jobs=[(48,8,K,.25,'raw',0,s,.025) for K in (6,8,10,12) for s in (0,1,2)]
    jobs+=[(64,8,K,.25,'raw',0,1,.0125) for K in (8,10,12)]
    batch('cutoff',jobs)
