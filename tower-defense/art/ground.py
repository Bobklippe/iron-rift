"""Nahtlose Bodentexturen: rissige Erde mit Kieseln und geschichteter Fels. RG = Normale, B = Hoehe, Farbe separat."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit, numpy as np
N=1024; rng=np.random.default_rng(7); fx=np.fft.fftfreq(N)[:,None]*N; fy=np.fft.fftfreq(N)[None,:]*N
def spec(beta,lo=1,hi=400,ax=1,ay=1):
    k=np.hypot(fx*ax,fy*ay); a=np.where((k>=lo)&(k<=hi),np.maximum(k,1e-6)**-beta,0); f=np.fft.ifft2(np.fft.fft2(rng.standard_normal((N,N)))*a).real; f-=f.min(); return f/f.max()
def st(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
Y,X=np.mgrid[0:N,0:N]/N
def voro(n,seed,wx=0,wy=0):
    r=np.random.default_rng(seed); P=r.random((n*n,2)); gx=(np.arange(n*n)%n+P[:,0])/n; gy=(np.arange(n*n)//n+P[:,1])/n; x=(X+wx)%1; y=(Y+wy)%1; d1=np.full((N,N),9.); d2=d1.copy(); idc=np.zeros((N,N)); cx=np.floor(x*n).astype(int); cy=np.floor(y*n).astype(int); val=r.random(n*n)
    for j in(-2,-1,0,1,2):
        for i in(-2,-1,0,1,2):
            q=((cy+j)%n)*n+(cx+i)%n; dx=np.abs(x-gx[q]); dx=np.minimum(dx,1-dx); dy=np.abs(y-gy[q]); dy=np.minimum(dy,1-dy); d=np.hypot(dx,dy)*n; m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); idc=np.where(m,val[q],idc); d1=np.where(m,d,d1)
    return d1,d2,idc
def blur(a,s): k=np.exp(-2*(np.pi*s/N)**2*(fx**2+fy**2)); return np.fft.ifft2(np.fft.fft2(a)*k).real
def nrm(h,k): gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=np.sqrt(gx*gx+gy*gy+1); return -gx/l*.5+.5,-gy/l*.5+.5
def out(name,h,col,k):
    a,b=nrm(h,k); kit.save(name+'_n',np.stack([a,b,h],2).astype(np.float32)); kit.save(name+'_c',np.clip(col,0,1).astype(np.float32))
w1,w2=(spec(1.6)-.5)*.09,(spec(1.6)-.5)*.09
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
