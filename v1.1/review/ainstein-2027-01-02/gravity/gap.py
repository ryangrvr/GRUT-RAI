"""Post-hoc test of the miss between two hits in the original no-loss control."""
from sphere import run,mp,csv
if __name__=='__main__':
    cases=[(15.,h,t,r,l) for h,t,r in [(.04,.005,32),(.02,.0025,32),(.04,.0025,32),(.04,.005,40)] for l in (1,0)]
    with mp.get_context('fork').Pool(7) as pool,open('gap.csv','w') as out:
        for i,row in enumerate(pool.imap(run,cases)):
            if not i:
                writer=csv.DictWriter(out,fieldnames=row.keys());writer.writeheader()
            writer.writerow(row);out.flush()
