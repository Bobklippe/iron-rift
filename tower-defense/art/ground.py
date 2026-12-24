"""Nahtlose Bodentexturen: rissige Erde mit Kieseln und geschichteter Fels."""
from gtex import *
# Erde: Risse in Platten, Kiesel, feiner Sand
d1,d2,i1=voro(9,3,w1,w2); crack=1-st(d2-d1,.0,.09); zone=st(spec(1.7),.42,.62); crack*=zone
p1,p2,ip=voro(34,5,w1*.2,w2*.2); peb=np.where((ip>.8),np.sqrt(np.clip(1-(p1/(.1+.24*(ip-.8)/.2+1e-3))**2,0,1)),0); s1,_,is_=voro(80,8); grit=np.where(is_>.8,np.sqrt(np.clip(1-(s1/.36)**2,0,1)),0)
f=spec(1.35); g=spec(.7,20); rip=.5+.5*np.sin((X*14+ (spec(1.8)-.5)*5)*2*np.pi); 
h=.45+.35*(f-.5)+.05*g+.06*rip*(1-zone)-.22*crack+.13*peb*(.5+ip*.5)+.025*grit; h=np.clip(h,0,1)
t=.5+.55*(f-.5)+.25*(g-.5)-.42*crack*.9; t=t[...,None]*np.array([1.,.86,.74])+.0; pc=(.35+.5*ip)[...,None]*np.array([1.0,.93,.88]); m=st(peb,.1,.4)[...,None]; col=t*(1-m)+pc*m; col+=((grit*.12)*(is_-.7))[...,None]*2
ao=np.clip(1-(blur(h,8)-h)*2.6,.35,1.15); out('ground',h,col*ao[...,None]+.08,26)
# Fels: Schichtung + Kluefte
b=(spec(1.7)-.5); lay=Y*11+b*2.4; fr=lay%1; step=st(fr,.0,.75)*(1-st(fr,.86,1)); li=np.floor(lay)%11; rr=np.random.default_rng(2).random(11)
q1,q2,iq=voro(7,11,w1*1.4,w2*.6); cl=1-st(q2-q1,0,.07); r1=spec(1.15)
h=.25+.34*step*(.5+.5*rr[li.astype(int)])+.4*(r1-.5)+.16*iq-.3*cl; h=np.clip(h+.1,0,1); tone=.42+.35*rr[li.astype(int)]*.6+.45*(r1-.5)+.12*iq-.3*cl
col=tone[...,None]*np.array([1.,.84,.72]); ao=np.clip(1-(blur(h,10)-h)*2.4,.3,1.2); out('rock',h,col*ao[...,None]+.05,22)
# Metall-Feinstruktur: Kratzer, Dellen, Flecken (klein) und weiches Rauschen fuer Wolken, Dunst, Feuer
sc=np.zeros((N,N))
for i in range(60):
    a=rng.uniform(0,np.pi); k=rng.integers(3,22); fxn=int(round(np.cos(a)*k)); fyn=int(round(np.sin(a)*k)); ph=(X*fxn+Y*fyn+rng.random())%1; ln=st(spec(1.5),.6,.7) if i%12==0 else ln; sc+=np.exp(-(ph-.5)**2*3e5/max(1,k*k)*.02)*np.roll(ln,rng.integers(0,N),0)*rng.uniform(.2,1)
dent=spec(1.6,3,60); m=np.clip(.55+.4*(dent-.5)+.18*(spec(.5,60)-.5)-.12*np.clip(sc,0,1),0,1); a,b=nrm(m,9); kit.save('metal_n',np.stack([a,b,m],2).astype(np.float32),512)
kit.save('noise_n',np.stack([spec(1.5,1,60),spec(1.9,1,40),spec(1.2,2,120)],2).astype(np.float32),256)
print('ok')
