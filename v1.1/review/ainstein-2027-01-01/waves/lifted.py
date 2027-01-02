from scan import *
if __name__=='__main__':
    jobs=[]
    for t in [1,2,3,4,5,6,8,10,12,14,16.75,18,20,22,24]:
        for s in ('lifted','curve'):
            try:d=direction(16,8,t,s)
            except ValueError:continue
            for nu in (12,16,18,19.27,20,22,25,30,35):
                jobs.append((16,8,t,s,nu*d[1] if nu!=19.27 else 0,.04))
    batch('lifted',jobs)
    batch('fine',[(16,8,t,'raw',22,d) for d in (.02,.01) for t in (.25,.5,1.,2.)])
