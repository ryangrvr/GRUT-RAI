"""Draws the figures of the textbook from the numbers of the programs.   python draw.py <folder for the pages> [curve.json from sky_curve.py]   then each page is photographed with node shot.js <folder> <folder>"""
import json,sys,math
P='../../research/reality_framework/zero_and_one_20261230/';out=sys.argv[1];ink,sec,grid,bg='#191919','#5f5f5f','#e6e6e3','#ffffff';B,O,A,Y='#257de0','#f47230','#00b894','#f2a600'
css=f'<style>text{{font-family:Inter,"Helvetica Neue",Arial,sans-serif;fill:{ink};font-size:15px}}.s{{font-size:13.5px;fill:{sec}}}.b{{font-weight:600}}.w{{fill:#fff}}</style>'
def page(name,w,h,body):open(f'{out}/{name}.html','w').write(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{css}<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg></body>');print(name,w,h)
T=lambda x,y,s,c='',a='start':f'<text x="{x:.1f}" y="{y:.1f}" class="{c}" text-anchor="{a}">{s}</text>'
# 1. six looks -------------------------------------------------------------------------------------------------------------
rows=[(1,'','One','It is itself'),(2,'1','Plus and minus','It has an opposite'),(4,'2','Before and after','Order begins to matter'),(8,'3','Color','What belongs together'),(16,'4','Matter and its forces','Both halves of a family, the Higgs relation'),(32,'5','Spin, space and time','Two facts that differ'),(64,'6','Places','Room that grows')]
o='';y=26;W=1080
for n,k,a,b in rows:
    c=13;g=3;cols=min(n,32);r=math.ceil(n/32);x0=250
    for i in range(n):
        x=x0+(i%32)*(c+g);yy=y+(i//32)*(c+g);new=n>1 and i>=n//2;o+=f'<rect x="{x}" y="{yy}" width="{c}" height="{c}" rx="2.5" fill="{B if new else "#b9c3cf"}"/>'
    o+=T(20,y+12,'Look '+k if k else 'Before any look','b')+T(150,y+12,f'{n} part'+('s' if n>1 else ''),'s')+T(790,y+12,a,'b')+T(790,y+32,b,'s');y+=54
o+=f'<rect x="250" y="{y+4}" width="13" height="13" rx="2.5" fill="#b9c3cf"/>'+T(270,y+15,'there before','s')+f'<rect x="372" y="{y+4}" width="13" height="13" rx="2.5" fill="{B}"/>'+T(392,y+15,'new with this look: its mirror image','s');page('looks',W,y+34,o)
# 2. the map ---------------------------------------------------------------------------------------------------------------
m=json.load(open(P+'map_v1.json'));t={e['name']:e['t'] for e in m['events']};g=lambda s:next(v for k,v in t.items() if k.startswith(s));yr=3.15576e7;now=m['age']*yr
W,H,L,Rr,Tp=1180,640,300,40,64;TH=2e-28;X=lambda s:L+(math.log10(s)+39)/(math.log10(now)+39)*(W-L-Rr);o='';rh=46
R=[('Room, and gravity as its law','from the sixth look',[(1e-39,now)],[]),
('Swing of the turning','from the fifth look',[(1e-39,TH)],[(TH,'heat')]),
('Dark matter','from the sixth look, acts only by gravity',[(1e-39,now)],[(1.7e-7,'begins to swing')]),
('Kinds told apart','from the fourth look',[(TH,now)],[(g('told apart by its weight-to-be: electron'),'electron')]),
('Strong force','from the fourth look',[(TH,now)],[(g('color'),'protons'),(g('helium'),'helium')]),
('Electric force','from the fourth look',[(TH,now)],[(g('atoms'),'atoms')]),
('Weak force','from the fourth look',[(TH,g('weak force goes'))],[]),
('Weight','from the fourth look',[(g('things'),now)],[]),
('Gravity between things','from its law of room',[(g('heavy things'),now)],[(g('gravity holds'),'stars')]),
("Space's own growth",'from the sixth look',[(g("space's own"),now)],[]),
('Neutrino halves without force','from the fourth look',[],[])]
bot=Tp+len(R)*rh
for e,l in((-39,'10⁻³⁹ s'),(-30,'10⁻³⁰'),(-20,'10⁻²⁰'),(-10,'10⁻¹⁰'),(0,'1 second'),(math.log10(yr),'1 year'),(math.log10(now),'today')):x=X(10**e);o+=f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{Tp-8}" y2="{bot}" stroke="{grid}"/>'+T(x,Tp-18,l,'s','middle' if e>-39 and e<17 else ('start' if e<0 else 'end'))
for i,(a,b,bars,ev) in enumerate(R):
    y=Tp+i*rh+rh/2;o+=T(20,y-1,a,'b')+T(20,y+16,b,'s')
    for p,q in bars:o+=f'<rect x="{X(p):.1f}" y="{y-7}" width="{max(X(q)-X(p),5):.1f}" height="14" rx="4" fill="{B}"/>'
    if not bars:o+=f'<line x1="{L}" x2="{X(now):.1f}" y1="{y}" y2="{y}" stroke="{sec}" stroke-width="1.5" stroke-dasharray="2 6"/><rect x="{L+250}" y="{y-11}" width="282" height="22" fill="{bg}"/>'+T(L+391,y+5,'possible from the start, never reached','s','middle')
    for p,l in ev:o+=f'<circle cx="{X(p):.1f}" cy="{y}" r="5.5" fill="{bg}" stroke="{ink}" stroke-width="2"/>'+T(X(p),y+23,l,'s','middle')
    if a=='Weak force':o+=T(X(bars[0][1])+8,y+5,'too slow from here on, except in stars','s') if X(bars[0][1])+290<W else ''
o+=T(20,bot+34,'Bar: the part is in play. It acts at least once while the room doubles. Circle: something new is made with it.','s');page('map',W,bot+54,o)
# 3. what the world consists of ---------------------------------------------------------------------------------------------------
f=[r for r in m['fine'] if r[0]>=1e2];W,H,L,Rr,Tp,Bt=1080,470,70,150,48,70;x0,x1=2,math.log10(f[-1][0]);X=lambda y:L+(math.log10(y)-x0)/(x1-x0)*(W-L-Rr);Yv=lambda v:H-Bt-v*(H-Tp-Bt);o='';C=[B,O,A,Y];names=['Light and neutrinos','Ordinary matter','Dark matter','Space itself']
for v in(0,.25,.5,.75,1):o+=T(L-10,Yv(v)+5,f'{v*100:.0f} %','s','end')
for k in range(4):
    lo=[(X(r[0]),Yv(sum(r[1:1+k]))) for r in f];hi=[(X(r[0]),Yv(sum(r[1:2+k]))) for r in f];o+=f'<polygon fill="{C[k]}" stroke="{bg}" stroke-width="2" points="'+' '.join(f'{a:.1f},{b:.1f}' for a,b in lo+hi[::-1])+'"/>'
for e,l in((2,'100 years'),(3,'1,000'),(4,'10,000'),(5,'100,000'),(6,'1 million'),(7,'10 million'),(8,'100 million'),(9,'1,000 million')):o+=f'<line x1="{X(10**e):.1f}" x2="{X(10**e):.1f}" y1="{H-Bt}" y2="{H-Bt+6}" stroke="{sec}"/>'+T(X(10**e),H-Bt+22,l,'s','middle' if e>2 else 'start')
o+=T(W-Rr,H-Bt+40,'today','s','middle')
for i,n in enumerate(names):o+=f'<rect x="{L+i*195}" y="12" width="13" height="13" rx="2.5" fill="{C[i]}"/>'+T(L+20+i*195,24,n)
r=f[-1];cu=0
for k in range(4):
    mid=Yv(cu+r[1+k]/2);cu+=r[1+k]
    if k:o+=T(W-Rr+10,mid+5,'%.0f %% today'%(100*r[1+k]))
page('shares',W,H,o)
# 4. the oldest light --------------------------------------------------------------------------------------------------------------
if len(sys.argv)>2:
    c=json.load(open(sys.argv[2]));W,H,L,Rr,Tp,Bt=1080,500,84,26,44,74;X=lambda l:L+l/2500*(W-L-Rr);Yv=lambda v:H-Bt-v/6200*(H-Tp-Bt);o=''
    for v in range(0,6001,1000):o+=f'<line x1="{L}" x2="{W-Rr}" y1="{Yv(v):.1f}" y2="{Yv(v):.1f}" stroke="{grid}"/>'+T(L-10,Yv(v)+5,f'{v:,}','s','end')
    for d,l in((90,'2°'),(180,'1°'),(360,'0.5°'),(720,'0.25°'),(1200,'0.15°'),(1800,'0.1°'),(2400,'0.075°')):o+=f'<line x1="{X(d):.1f}" x2="{X(d):.1f}" y1="{H-Bt}" y2="{H-Bt+6}" stroke="{sec}"/>'+T(X(d),H-Bt+24,l,'s','middle')
    o+=T(L,20,'How strong the pattern is (millionths of a degree, squared)','s')+T((L+W-Rr)/2,H-Bt+48,'Size of the spots in the sky, from large to small','s','middle')
    o+=f'<polyline fill="none" stroke="{B}" stroke-width="2.5" points="'+' '.join(f'{X(i+2):.1f},{Yv(v):.1f}' for i,v in enumerate(c['cl']) if 28<=i<2496)+'"/>'
    for l,y,e in zip(c['l'],c['y'],c['e']):
        if l<=2500:o+=f'<line x1="{X(l):.1f}" x2="{X(l):.1f}" y1="{Yv(y-e):.1f}" y2="{Yv(y+e):.1f}" stroke="{ink}" stroke-width="1"/><circle cx="{X(l):.1f}" cy="{Yv(y):.1f}" r="2" fill="{ink}"/>'
    lx=W-Rr-330;o+=f'<circle cx="{lx}" cy="84" r="3" fill="{ink}"/>'+T(lx+14,89,'Measured by the Planck satellite','s')+f'<line x1="{lx-12}" x2="{lx+6}" y1="110" y2="110" stroke="{B}" stroke-width="2.5"/>'+T(lx+14,115,'Calculated with GRUT','s');page('sky',W,H,o)
# 5. the two figures of Part V: ripples against slant, and the number of neutrinos against k ----------------------------------------------------------
def axes(W,H,L,Rr,Tp,Bt,x0,x1,y0,y1,xt,yt,xl,yl,fx,fy):
    X=lambda v:L+(v-x0)/(x1-x0)*(W-L-Rr);Yv=lambda v:H-Bt-(v-y0)/(y1-y0)*(H-Tp-Bt);o=''
    for v in yt:o+=f'<line x1="{L}" x2="{W-Rr}" y1="{Yv(v):.1f}" y2="{Yv(v):.1f}" stroke="{grid}"/>'+T(L-10,Yv(v)+5,fy(v),'s','end')
    for v in xt:o+=f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{H-Bt}" y2="{H-Bt+6}" stroke="{sec}"/>'+T(X(v),H-Bt+22,fx(v),'s','middle')
    return X,Yv,o+f'<line x1="{L}" x2="{W-Rr}" y1="{H-Bt}" y2="{H-Bt}" stroke="{sec}"/>'+T((L+W-Rr)/2,H-10,xl,'','middle')+T(L-54,Tp-18,yl)
NR=[(.9630,.00395),(.9683,.00455),(.9705,.00482),(.9728,.00512),(.9747,.00540)]          # exact waves, k = 1.3 (Table V.2)
W,H=900,470;X,Yv,o=axes(W,H,84,30,46,62,.958,.980,.003,.0078,[.960,.965,.970,.975,.980],[.003,.004,.005,.006,.007],'slant of the first pattern','long ripples',lambda v:'%.3f'%v,lambda v:'%.3f'%v)
up=[(X(a),Yv(b+3e-4)) for a,b in NR];dn=[(X(a),Yv(b-3e-4)) for a,b in NR];o+=f'<polygon fill="{B}" opacity=".18" points="'+' '.join('%.1f,%.1f'%p for p in up+dn[::-1])+f'"/><polyline fill="none" stroke="{B}" stroke-width="3" points="'+' '.join('%.1f,%.1f'%(X(a),Yv(b)) for a,b in NR)+'"/>'+T(X(.9630)-10,Yv(.00395)+5,'GRUT','b','end')
for m_,s_,y_,n_ in((.9682,.0032,.0066,'measured: oldest light'),(.9728,.0029,.0073,'measured: with galaxies')):o+=f'<line x1="{X(m_-s_):.1f}" x2="{X(m_+s_):.1f}" y1="{Yv(y_):.1f}" y2="{Yv(y_):.1f}" stroke="{ink}" stroke-width="2"/><circle cx="{X(m_):.1f}" cy="{Yv(y_):.1f}" r="5" fill="{ink}"/>'+T(X(m_+s_)+10,Yv(y_)+5,n_,'s')
page('ns_r',W,H,o)
N_=lambda k:3.044+2.858/(1-6*k)**2;X,Yv,o=axes(W,H,84,30,46,62,1.0,2.3,3.03,3.17,[1.0,1.2,1.4,1.6,1.8,2.0,2.2],[3.04,3.06,3.08,3.10,3.12,3.14,3.16],'k: how strongly the Higgs relation meets the swing','kinds of neutrinos',lambda v:'%.1f'%v,lambda v:'%.2f'%v)
o=f'<rect x="{X(1.5):.1f}" y="46" width="{X(1.7)-X(1.5):.1f}" height="{H-62-46}" fill="#efefec"/><rect x="{X(1.7):.1f}" y="46" width="{X(2.3)-X(1.7):.1f}" height="{H-62-46}" fill="#dededa"/>'+o;ks=[1.0+i*.01 for i in range(131)]
P_=lambda a,b:' '.join('%.1f,%.1f'%(X(k),Yv(N_(k))) for k in ks if a-1e-9<=k<=b+1e-9 and N_(k)<=3.17)
o+=f'<line x1="{X(1.0)}" x2="{X(2.3)}" y1="{Yv(3.13):.1f}" y2="{Yv(3.13):.1f}" stroke="{ink}" stroke-width="1.5" stroke-dasharray="6 5"/><line x1="{X(1.0)}" x2="{X(2.3)}" y1="{Yv(3.044):.1f}" y2="{Yv(3.044):.1f}" stroke="{sec}" stroke-width="1.5" stroke-dasharray="2 4"/><polyline fill="none" stroke="{B}" stroke-width="2" points="{P_(1.0,2.3)}"/><polyline fill="none" stroke="{B}" stroke-width="6" stroke-linecap="round" points="{P_(1.13,1.5)}"/>'
o+=T(X(1.72),Yv(3.13)-9,'measured, upper end at 2 sigma')+T(X(1.02),Yv(3.044)-8,'the usual theory')+T(X(2.0),Yv(3.105),'the Higgs relation falls','','middle')+T(X(1.6),Yv(3.155),'edge','s','middle')+T(X(1.30)+14,Yv(3.112),'GRUT','b');page('neff_k',W,H,o)
