from candidates import listcases
from edge import test,header,write,mp
jobs=[(L,s,m,nu,d) for L,s,m,nu in listcases() for d in (.02,.01,.005)]
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p:write('finer',header,p.imap(test,jobs))
