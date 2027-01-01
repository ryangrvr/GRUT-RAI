from path_test import *
best=19.34
for ts in (17.,16.75,17.25,16.5,17.5,16.25,17.75,18.,16.,29.,28.5,29.5,23.,23.5):
    for p in (.8,1.,1.2,.6,1.4):
        a=direction(ts,2.,p)
        r=bracket(a,best)
        if r:
            best=r[1]
            print('best',ts,p,r)
            np.save('refined.npy',a)
