from recover import *
if __name__=='__main__':
    with open('fresh.csv') as f:
        seeds=[int(r['seed']) for r in csv.DictReader(f) if r['causal_state']!=r['fv_state'] or 'stop' in (r['causal_state'],r['fv_state'])]
    if seeds:batch('refined',[(s,.005,200,'normal',0,172.52,80) for s in seeds],4)
