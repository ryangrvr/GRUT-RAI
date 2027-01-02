from candidates import *
def bracket(args):
    N,s,mt,left,right,dt,order=args
    rows=[]
    def push(nu):
        r=trial((N,16,s,mt,nu,dt,order,42))
        rows.append(r)
        return r[8]=='stop'
    if not push(left) and push(right):
        for j in range(12):
            nu=(left+right)/2
            if push(nu):right=nu
            else:left=nu
    for r in list(rows):
        if r[8]=='screen' and r[10]>=20:rows.append(trial((*r[:7],80)))
    with open('log_'+'_'.join(map(str,args))+'.csv','w') as f:csv.writer(f).writerows(rows)
    return rows
def search(name,jobs):
    law(16)
    with mp.get_context('fork').Pool(6) as p:
        write(name,columns,(r for rows in p.imap_unordered(bracket,jobs) for r in rows))
    with open(name+'.csv') as fp:rows=list(csv.reader(fp))[1:]
    write(name,columns,sorted(rows))
if __name__=='__main__':
    search('tune',[(N,s,171.9,23.,26.,.03,4) for N in [32,48] for s in [0,4,6]])
