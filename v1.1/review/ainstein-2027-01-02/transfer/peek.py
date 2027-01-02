from focus import *
def var(t):
    x,v,N=w.bg(t);k=np.sqrt(2/3);q=k*(x+w.x0);a=np.exp(N)
    H=np.sqrt((v*v/2+w.A*(np.sinh(q)-w.e)**2)/3)
    D=H+.5*k*v*np.tanh(q)
    xdd=-3*H*v-2*w.A*(np.sinh(q)-w.e)*k*np.cosh(q)
    Dt=-v*v/2+.5*k*(xdd*np.tanh(q)+k*v*v/np.cosh(q)**2)
    return a,a*np.sqrt(w.y(t)),a*D,a*a*(D*D+H*D+Dt-w.cm(t)/w.y(t))-wt[np.floor(t/.25+1e-9).astype(int)]
