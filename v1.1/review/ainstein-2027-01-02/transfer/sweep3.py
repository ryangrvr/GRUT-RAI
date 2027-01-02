from sweep import *
if __name__=='__main__':
    with open('sweep.csv') as f:
        picks=[(float(r['k']),int(r['seed']),float(r['mt'])) for r in csv.DictReader(f) if r['label']=='recovered']
    pick=picks[:1]+[p for p in picks[1:] if p[1]!=0][:3]
    print(pick,flush=True)
    jobs=[(k,n,s,m,.025,4) for k,s,m in pick for n in (48,64)]
    runfull('sweep3',jobs)
