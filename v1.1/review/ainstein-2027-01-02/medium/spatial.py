from response import run
if __name__=='__main__':
    jobs=[(i,'local',.25,.006,48,.025,80,32) for i in [2,3,4,5,6,8]]
    jobs += [(i,'local',.25,.006,64,.025,80,32) for i in (1,7)]
    run('spatial',jobs)
