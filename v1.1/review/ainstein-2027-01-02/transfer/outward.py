from cluster import run
if __name__=='__main__':
    jobs=[(n,16,6,171.75,d,o) for n,d,o in [(128,.025,4),(96,.025,4),(64,.025,2),(64,.0125,4),(64,.025,4),(48,.025,4)]]
    jobs+=[(48,16,s,171.75,.025,4) for s in range(81,89)]
    run('outward',jobs,1.33)
    run('border',[(96,16,4,171.8,.025,4)],1.29)
