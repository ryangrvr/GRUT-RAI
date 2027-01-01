from path_test import rare, w, wt
b=rare.least(w,kmaxs=(1.5,2.),every=40,wt=wt)
print("branch benchmark",b,rare.count(b[0],b[4],rare.ALL))
