from candidates import *
if __name__=='__main__':
    with open('tune.csv') as f:
        jobs=[(N,16,int(r['seed']),171.90,float(r['nu']),dt,4,80) for r in csv.DictReader(f) if r['label']=='recovered' for N,dt in [(64,.03),(48,.015)]]
    batch('transfer',jobs)
