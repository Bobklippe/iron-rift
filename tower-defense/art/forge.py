"""Schmiede: macht aus den Baukasten-Entwuerfen (parts.json, aus beiden Spielen gesammelt) feine Modelle.
python forge.py <fraktion> [suchwort]   -> hd/f_<fraktion>.json   (Fraktionen: hum kt sk ar lu cyb ali)
python forge.py <fraktion> -r           -> hd/f_<fraktion>_r.json (nur Rostfront: Gebaeude-Aufbauten, aus parts_r.json)
Organisches wird als weiches Volumen verschmolzen (Marching Cubes), Mechanisches bekommt Fasen, Platten, Nieten."""
import sys,os,json,math,zlib,base64,gzip,time
import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import map_coordinates
import fast_simplification as fs
import bpy
from mathutils.bvhtree import BVHTree
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','hd')
A=np.array
def rotm(r):
    cx,sx,cy,sy,cz,sz=[f(a) for a in r for f in(math.cos,math.sin)]
    return A([[cz,-sz,0],[sz,cz,0],[0,0,1]])@A([[cy,0,sy],[0,1,0],[-sy,0,cy]])@A([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def lin(h):
    h=h.lstrip('#');h=h if len(h)==6 else ''.join(c*2 for c in h);c=A([int(h[i:i+2],16)/255 for i in(0,2,4)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
_g=np.random.RandomState(5).rand(32,32,32)
def noise(P,f,o=3):
    v=0;a=.5
    for k in range(o):
        v=v+a*map_coordinates(_g,(P*f*2**k+k*7.3).T.reshape(3,-1),order=1,mode='wrap').reshape(P.shape[:-1]);a*=.5
    return v/(1-.5**o)
# Material je Farbe: rau, metallisch, Detailtextur (0 Metall, 1 Chitin/Knochen, 2 Schuppen, 3 Holz/Stoff/Stein), Art
def matof(fk,c):
    if not isinstance(c,str) or not c.startswith('#'):return dict(c=A([.5,.5,.5]),r=.35,m=.3,d=0,k='team')
    L=lin(c);mx,mn=L.max(),L.min();sat=(mx-mn)/(mx+1e-6);lum=L.mean();warm=L[0]>L[2]*1.12;green=L[1]>L[0]*1.05 and L[1]>L[2]*1.1
    o=lambda r,m,d,k:dict(c=L,r=r,m=m,d=d,k=k)
    if fk in('hum','cyb'):
        if warm and lum>.4:return o(.6,0,1,'bone')
        if sat>.6:return o(.34,.45,0,'paint')
        return o(.36 if lum<.03 else .32,.85,0,'steel')
    if fk=='kt':
        if lum>.2:return o(.5,0,1,'bone')
        return o(.3 if lum<.03 else .42,.05,1,'chit')
    if fk=='sk':
        if green and sat>.3:return o(.55,0,2,'skin')
        if warm and lum>.45:return o(.5,0,1,'bone')
        if sat>.35:return o(.85,0,3,'wood')
        return o(.38,.9,0,'steel') if sat<.12 else o(.7,.1,3,'stone')
    if fk=='ar':return o(.3 if lum>.15 else .4,.9,0,'steel') if sat<.4 else o(.45,.2,0,'paint')
    if fk=='ali':
        if warm and lum>.45:return o(.5,0,1,'bone')
        return o(.35,.05,1,'chit')
    if sat>.55 and lum>.1:return o(.28,.95,0,'gold')
    if lum>.38:return o(.42,0,1,'bone')
    if lum<.05:return o(.8,.05,3,'cloth')
    return o(.28,.95,0,'steel')
LITE=0   # 1 = sparsame Stufe fuer weite Kamera / viele Einheiten
ORG={'kt','sk','ali','lu'}
class Part:
    """sammelt Teilnetze: Ecken je Dreieck mit Farbe usw."""
    def __init__(s,fk,seed):s.fk=fk;s.V=[];s.F=[];s.A=[];s.n=0;s.rng=np.random.RandomState(seed%2**31);s.T=[]
    def poly(s,V,faces,att):
        """att: je Flaeche (r,g,b,rau,metall,team,glut,detail)"""
        b=s.n;s.V.append(np.asarray(V,float));s.n+=len(V)
        for f,a in zip(faces,att):s.F.append([i+b for i in f]);s.A.append(a)
def att(m,w=0,team=0,glow=0,dk=1):
    c=m['c']*dk
    if w and m['k'] in('steel','paint','gold'):c=c*(1-w)+A([.36,.37,.39])*w*(1 if m['k']!='gold' else 1.6)
    elif w:c=c*(1+w*1.1)+.02*w
    return (*np.clip(c,0,1),max(.12,m['r']-(.1*w if m['m']>.3 else 0)),min(1,m['m']+(.4*w if m['k']=='paint' else 0)),team,glow,m['d'])
def glowatt(c):
    c=A(c if not isinstance(c,str) else lin(c)*3,float);I=max(c.max(),.05);return (*(c/I),.4,0,0,min(1,I/4),0)
# ---- Grundformen fein ----
def xf(V,R,p):return np.asarray(V)@R.T+p
def cbox(P,s,R,p,m,team=0,ga=None,mech=1,S=1):
    """Quader mit Fasen, auf grossen Flaechen Panzerplatten/Schlitze/Nieten"""
    h=np.abs(A(s))/2;mn=min(h);b=min(mn*.38,.035*S+.01*max(h));V=[];ix={}
    for i,sg in enumerate([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]):
        for a in range(3):
            q=A(sg)*(h-b);q[a]=sg[a]*h[a];ix[(sg,a)]=len(V);V.append(q)
    F=[];At=[];a0=ga or att(m,0,team);a1=ga or att(m,.55,team)
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3
        for sg in(-1,1):
            q=[]
            for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)):
                t=[0]*3;t[a]=sg;t[u]=su;t[v]=sv;q.append(ix[(tuple(t),a)])
            F.append(q if sg>0 else q[::-1]);At.append(a0)
        for su in(-1,1):
            for sv in(-1,1):
                def g(sa,ax):
                    t=[0]*3;t[a]=sa;t[u]=su;t[v]=sv;return ix[(tuple(t),ax)]
                q=[g(-1,u),g(1,u),g(1,v),g(-1,v)];F.append(q if su*sv>0 else q[::-1]);At.append(a1)
    for sg in [(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]:
        q=[ix[(sg,0)],ix[(sg,1)],ix[(sg,2)]];F.append(q if sg[0]*sg[1]*sg[2]>0 else q[::-1]);At.append(a1)
    if LITE and min(h)<.02*S and max(h)<.1*S:return
    P.poly(xf(V,R,p),F,At)
    if ga or team or not mech or LITE:return
    for a in range(3):
        u,v=(a+1)%3,(a+2)%3;U,Vv=2*(h[u]-b),2*(h[v]-b)
        if min(U,Vv)<.1*S or min(U,Vv)<.12*max(h):continue
        for sg in(-1,1):
            n=np.zeros(3);n[a]=sg;nw=R@n
            if nw[1]<-.6:continue
            O=n*h[a];eu=np.zeros(3);eu[u]=1;ev=np.zeros(3);ev[v]=1
            nu=int(np.clip(round(U/Vv*1.1),1,3)) if U>Vv else 1;nv=int(np.clip(round(Vv/U*1.1),1,3)) if Vv>=U else 1
            g=.035*min(U,Vv)+.004*S;d=min(.05*min(U,Vv),.03*S)
            for i in range(nu):
                for j in range(nv):
                    cu=-U/2+(i+.5)*U/nu;cv=-Vv/2+(j+.5)*Vv/nv;hu,hv=U/nu/2-g,Vv/nv/2-g
                    if min(hu,hv)<.02*S:continue
                    ty=P.rng.rand();C=O+eu*cu+ev*cv
                    if ty<.24:
                        k=4;vert=hu>hv
                        for q in range(k):
                            f=(q+.5)/k*2-1;slab(P,C+(eu*f*hu if vert else ev*f*hv),(eu,ev,n),(hu/k*.6,hv*.86) if vert else(hu*.86,hv/k*.6),d*1.1,R,p,m,.5,S)
                    else:
                        slab(P,C,(eu,ev,n),(hu,hv),d,R,p,m,0,S)
                        if ty>.62 and min(hu,hv)>.07*S:slab(P,C+n*d+eu*hu*(P.rng.rand()-.5)*.8+ev*hv*(P.rng.rand()-.5)*.6,(eu,ev,n),(hu*.34,hv*.3),d*1.2,R,p,m,-1,S)
                        r=.05*min(hu,hv)+.004*S
                        if min(hu,hv)>.05*S:
                            for su in(-1,1):
                                for sv in(-1,1):stud(P,C+n*d+eu*su*(hu-2.6*r)+ev*sv*(hv-2.6*r),(eu,ev,n),r,R,p,m)
def slab(P,C,E,hh,d,R,p,m,dk,S):
    eu,ev,n=E;b=min(d*.9,min(hh)*.3);V=[]
    for k,(f,z) in enumerate(((0,-d*.2),(0,d*.45),(b,d))):
        for su,sv in((-1,-1),(1,-1),(1,1),(-1,1)):V.append(C+eu*su*(hh[0]-f)+ev*sv*(hh[1]-f)+n*z)
    F=[[8,9,10,11]];At=[att(m,0,dk=.5 if dk>0 else 1.35 if dk<0 else 1.08)]
    for i in range(4):
        j=(i+1)%4;F.append([i,j,4+j,4+i]);At.append(att(m,0,dk=.35));F.append([4+i,4+j,8+j,8+i]);At.append(att(m,.6))
    if np.dot(np.cross(eu,ev),n)<0:F=[f[::-1] for f in F]
    P.poly(xf(V,R,p),F,At)
def stud(P,C,E,r,R,p,m):
    eu,ev,n=E;V=[];K=5
    for z,q in((0,1),(r*.7,.75)):
        for i in range(K):a=6.283*i/K;V.append(C+(eu*math.cos(a)+ev*math.sin(a))*r*q+n*z)
    F=[list(range(K,2*K))]+[[i,(i+1)%K,K+(i+1)%K,K+i] for i in range(K)]
    if np.dot(np.cross(eu,ev),n)<0:F=[f[::-1] for f in F]
    P.poly(xf(V,R,p),F,[att(m,.7)]*(K+1))
def lathe(P,prof,s,R,p,seg,wob=None,close=True,arc=None):
    """prof: [(radius 0..1, y -.5...5, att)], s Massstab; wob(a,t,V)->Faktor"""
    if LITE:seg=max(5,int(seg*.5));prof=prof if len(prof)<5 else [q for i,q in enumerate(prof) if i in(0,len(prof)-1) or i%2]
    n=len(prof);V=[];ang=np.arange(seg)*2*math.pi/seg
    for j,(r,y,_) in enumerate(prof):
        for a in ang:
            w=wob(a,j/(n-1)) if wob else (1,0);V.append((math.cos(a)*r*.5*s[0]*w[0],(y+w[1])*s[1],math.sin(a)*r*.5*s[2]*w[0]))
    F=[];At=[]
    for j in range(n-1):
        for i in range(seg):k=(i+1)%seg;F.append([j*seg+i,(j+1)*seg+i,(j+1)*seg+k,j*seg+k]);At.append(prof[j][2])
    if close:F.append(list(range(seg)));At.append(prof[0][2]);F.append(list(range((n-1)*seg,n*seg))[::-1]);At.append(prof[-1][2])
    P.poly(xf(V,R,p),F,At)
def cyl(P,s,R,p,m,S,team=0,ga=None,sides=0):
    r=min(s[0],s[2])/2;h=s[1];k=m['k'];L=h/(2*r+1e-6);seg=sides or int(np.clip(10+r/S*70,8,28))
    if ga or team:
        c=min(.12,.25*r/h);a=ga or att(m,0,team);lathe(P,[(.86,-.5,a),(1,-.5+c,a),(1,.5-c,a),(.86,.5,a)],s,R,p,seg);return
    a0,aw,ad,ab=att(m),att(m,.5),att(m,dk=.35),att(m,dk=1.25);rg=P.rng
    if k in('bone','chit') and L>2.2 and r<.09*S*2:   # Knochen / Beinglied: dicke Gelenkkoepfe, schlanker Schaft
        sh=.72 if k=='bone' else .95;kn=1.5 if k=='bone' else 1.75;c=min(.13,1.3*r/h);N=[(.5,-.5),(kn*.86,-.5+c*.35),(kn,-.5+c*.8),(1.05,-.5+c*1.9),(sh,-.5+c*3.2),(sh*.98,0),(sh*1.05,.5-c*3.2),(1.1,.5-c*1.9),(kn*.92,.5-c*.8),(kn*.75,.5-c*.3),(.4,.5)]
        lathe(P,[(q,y,a0 if .9>q or k=='chit' else ab) for q,y in N],s,R,p,max(7,min(seg,10)),lambda a,t:(1+(.12*math.cos(2*a) if t<.25 or t>.75 else .05*math.cos(3*a+t*5)),0))
        if k=='chit' and r>.012*S:
            for q in range(3):
                t=-.25+q*.22;a=rg.rand()*6.28;horn(P,(r*1.1,r*4.5,r*1.1),R@rotm((0,-a,0))@rotm((0,0,-1.0)),p+R@A([math.cos(a)*r*.9,t*h,math.sin(a)*r*.9]),matof(P.fk,'#b8a888'),5,3)
        return
    if k=='wood' or k=='stone':
        n=max(8,min(26,seg+2));ph=rg.rand(n)*.12;big=r>.12*S and L<4
        rows=[(.96,-.5),(1,-.46),(1.02,-.2),(1,.1),(.98,.44),(.93,.5)];lathe(P,[(q,y,att(m,0,dk=.8+.4*rg.rand())) for q,y in rows],s,R,p,n if not big else n*2,lambda a,t:((1+.07*abs(math.sin(a*n/2)) if big else 1+.06*math.sin(a*3+t*7)),(ph[int(a/6.2832*n)%n]*(.6 if big else 0)*(t>.9))))
        st=matof('sk','#5a5a5a') if big else matof('sk','#3a2a1a')
        for y in((-.3,.3) if big else(-.42,-.36,.36,.42)):lathe(P,[(1.02,y-.03,att(st)),(1.1,y-.02,att(st,.4)),(1.1,y+.02,att(st)),(1.02,y+.03,att(st))],s,R,p,14,close=False)
        return
    if k=='bone' or k=='gold' or P.fk=='lu':   # Saeule mit Kanneluren
        fl=8 if r>.05*S else 0;c=min(.16,.5*r/h);sg=max(seg,fl*4 or 10);pr=[(1.08,-.5,aw),(1.14,-.5+c*.3,aw),(1.02,-.5+c,ad),(.9,-.5+c*1.4,a0),(.86,0,a0),(.9,.5-c*1.4,a0),(1.02,.5-c,ad),(1.14,.5-c*.3,aw),(1.05,.5,a0)]
        lathe(P,pr,s,R,p,sg,(lambda a,t:(1-.09*(.5+.5*math.cos(a*fl))*(.15<t<.85),0)) if fl else None);return
    c=min(.12,.3*r/h)
    if L>4:   # Rohr mit Muffen
        pr=[(.9,-.5,aw),(1.3,-.5+c*.4,aw),(1.3,-.5+c*2.4,ad),(1,-.5+c*2.8,a0),(.94,-.05,ad),(1.12,-.03,aw),(1.12,.05,ad),(.94,.07,a0),(1,.5-c*2.8,ad),(1.25,.5-c*2.4,aw),(1.25,.5-c*.4,aw),(.85,.5,ad)]
    elif r<.05*S:pr=[(.88,-.5,aw),(1,-.5+c,a0),(1,.5-c,aw),(.88,.5,a0)]
    else:
        pr=[(.94,-.5,aw),(1,-.5+c,a0)];n=int(np.clip(round(L*1.6),1,4))
        for i in range(n):
            y0=-.5+c+(1-2*c)*i/n;y1=-.5+c+(1-2*c)*(i+1)/n;g=.05/n;pr+=[(1,y0+g,a0),(1.03,y0+g*1.8,ab if i%2 else a0),(1.03,y1-g*1.8,aw),(1,y1-g,ad),(.93,y1-g*.5,ad)]
        pr+=[(.99,.5-c*.8,aw),(.88,.5,a0)]
    lathe(P,pr,s,R,p,seg)
    if L<3 and r>.14*S and not sides and not LITE:   # aussen Rippen, oben Deckelring
        nr=6 if r<.3*S else 8
        for i in range(nr):
            a=6.283*i/nr+.2;Q=R@rotm((0,-a,0));cbox(P,(r*.16,h*.8,r*.24),Q,p+Q@A([r*1.02,0,0]),m,mech=0,S=S)
        lathe(P,[(.5,.0,ad),(.8,.0,ad),(.82,.05*r/h+.03,aw),(.62,.05*r/h+.03,a0),(.6,.0,ad)],s,R,p+R@A([0,h/2,0]),seg,close=False)
def horn(P,s,R,p,m,seg=8,rows=7,bend=.13,ga=None):
    if LITE:seg=max(4,seg//2);rows=max(2,rows//2)
    ph=P.rng.rand()*6;V=[];F=[];At=[];a0,a1=ga or att(m),ga or att(m,.35)
    for j in range(rows+1):
        t=j/rows;r=(1-t)**.85*(1+(.09 if j%2 else -.03)*(rows>4 and not ga)) if j<rows else .02
        for i in range(seg):a=6.283*i/seg;V.append((math.cos(a)*r*.5*s[0]+bend*s[1]*(t*t-.35*t)*(1 if bend else 0),(t-.5)*s[1],math.sin(a)*r*.5*s[2]))
    for j in range(rows):
        for i in range(seg):k=(i+1)%seg;F.append([j*seg+i,(j+1)*seg+i,(j+1)*seg+k,j*seg+k]);At.append((*A(a0[:3])*(.45+.75*(j+.5)/rows),*a0[3:]) if not ga else ga)
    F.append(list(range(seg)));At.append(a0);P.poly(xf(V,R,p),F,At)
def blade(P,s,R,p,m,ga=None):
    """Klinge: Raute im Querschnitt, helle Schneide"""
    V=[];F=[];At=[];a0,a1=ga or att(m,.1),ga or att(m,.9);X=[(-1,0),(-.55,.8),(.55,.8),(1,0),(.55,-.8),(-.55,-.8)];rows=[(0,.55),(.06,1),(.35,.95),(.7,.66),(.9,.3),(1,.02)];w,t=(0,2) if s[0]>=s[2] else(2,0)
    for y,r in rows:
        for a,b in X:
            q=[0,0,0];q[w]=a*r*s[w]/2+.05*s[1]*(y*y-y*.5);q[1]=(y-.5)*s[1];q[t]=b*r*s[t]/2;V.append(q)
    for j in range(len(rows)-1):
        for i in range(6):k=(i+1)%6;f=[j*6+i,(j+1)*6+i,(j+1)*6+k,j*6+k];F.append(f if w==0 else f[::-1]);At.append(a0 if i in(1,4) else a1)
    F.append(list(range(6))if w==0 else list(range(6))[::-1]);At.append(a0);P.poly(xf(V,R,p),F,At)
def mcone(P,s,R,p,m,S):
    a0,aw,ad=att(m),att(m,.6),att(m,dk=.4);r=max(s[0],s[2])/2;seg=int(np.clip(8+r/S*40,6,18))
    lathe(P,[(1.06,-.5,aw),(1.06,-.44,ad),(.88,-.42,a0),(.6,-.12,aw),(.56,-.1,ad),(.52,-.08,a0),(.27,.2,aw),(.23,.22,a0),(.03,.5,aw)],s,R,p,seg)
def robe(P,s,R,p,m):
    n=24 if LITE else 48;rg=P.rng;f=rg.randint(6,9);ph=rg.rand()*6;V=[];F=[];At=[];rows=5 if LITE else 12;hem=[.16*rg.rand()*(1 if i%3 else .3) for i in range(n)]
    for j in range(rows+1):
        t=j/rows
        for i in range(n):
            a=6.283*i/n;q=.12+.88*(1-t)**.9;w=1+(1-t)*(.17*math.cos(a*f+ph+t*1.4)+.06*math.cos(a*f*2.3+t*3));V.append((math.cos(a)*q*.5*s[0]*w,(t-.5+(hem[i] if j==0 else 0))*s[1],math.sin(a)*q*.5*s[2]*w))
    for j in range(rows):
        for i in range(n):
            k=(i+1)%n;c=.55+.75*(.5+.5*math.cos(6.283*i/n*f+ph+j/rows*1.4));x=(*np.clip(m['c']*c,0,1),m['r'],m['m'],0,0,m['d']);F.append([j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k]);At.append(x);F.append([j*n+k,(j+1)*n+k,(j+1)*n+i,j*n+i]);At.append((*A(x[:3])*.35,*x[3:]))
    P.poly(xf(V,R,p),F,At)
def torus(P,s,R,p,m,tube,arc,S,ga=None,team=0):
    seg=int((18 if LITE else 36)*arc/6.283)+4;rn=4 if LITE else 6;V=[];F=[];At=[];cl=arc>6.2;rib=not ga and m['k']=='bone';sm=min(s[0],s[1])
    for i in range(seg if cl else seg+1):
        a=arc*i/seg;th=tube*(1 if not rib else .75+.7*abs(math.cos(a/2+1.57*(s[0]<0))))*(1 if ga or rib or i%6 else 1.35)
        for j in range(rn):
            b=6.283*j/rn;rr=.5+th*math.cos(b);V.append((math.cos(a)*rr*s[0],math.sin(a)*rr*s[1],th*math.sin(b)*s[2]))
    n=len(V)//rn;a0,a1=ga or att(m,.15,team),ga or att(m,.5,team)
    for i in range(seg):
        for j in range(rn):k=(j+1)%rn;q=(i+1)%n;F.append([i*rn+j,q*rn+j,q*rn+k,i*rn+k]);At.append(a1 if i%6==0 else a0)
    if not cl:F.append(list(range(rn))[::-1]);At.append(a0);F.append(list(range((n-1)*rn,n*rn)));At.append(a0)
    P.poly(xf(V,R,p),F,At)
def ball(P,s,R,p,a,u=14,v=10,half=1):
    if LITE:u=max(6,u//2);v=max(4,v//2)
    V=[];F=[]
    for j in range(v+1):
        t=math.pi*half*j/v
        for i in range(u):q=6.283*i/u;V.append((math.sin(t)*math.cos(q)*s[0]/2,math.cos(t)*s[1]/2,math.sin(t)*math.sin(q)*s[2]/2))
    for j in range(v):
        for i in range(u):k=(i+1)%u;F.append([j*u+i,j*u+k,(j+1)*u+k,(j+1)*u+i])
    P.poly(xf(V,R,p),F,[a]*len(F))
def dome(P,s,R,p,m,S,half=1):
    """Stahlkugel: dunkler Kern, darueber Panzerschalen mit Fugen"""
    if LITE:ball(P,A(s)*1.03,R,p,att(m),20,14,half);return
    ball(P,A(s)*.95,R,p,att(m,dk=.3),16,10,half);nl=6 if min(s)>.3*S else 5;bands=[(.06,.34),(.36,.62),(.64,.92)] if half==1 else[(.06,.34),(.36,half-.03)];d=.05
    for bi,(t0,t1) in enumerate(bands):
        n=nl if bi==1 else max(3,nl-2);off=P.rng.rand()
        for i in range(n):
            q0=(i+off+.03)/n*6.283;q1=(i+1+off-.03)/n*6.283;nu,nv=max(3,14//n+1),4;V=[];F=[];At=[];lift=1.02+.05*P.rng.rand()
            for k,(z,e) in enumerate(((.95,0),(lift,0),(lift+d*.4,.12))):
                for a in range(nv+1):
                    for b in range(nu+1):
                        ta=min(max(a/nv,e),1-e);tb=min(max(b/nu,e*.7),1-e*.7);t=math.pi*(t0+(t1-t0)*ta);q=q0+(q1-q0)*tb;V.append((math.sin(t)*math.cos(q)*s[0]/2*z,math.cos(t)*s[1]/2*z,math.sin(t)*math.sin(q)*s[2]/2*z))
            N=(nv+1)*(nu+1);ID=lambda k,a,b:k*N+a*(nu+1)+b;dk=.85+.4*P.rng.rand()
            for a in range(nv):
                for b in range(nu):
                    ed=a in(0,nv-1) or b in(0,nu-1);F.append([ID(2,a,b),ID(2,a,b+1),ID(2,a+1,b+1),ID(2,a+1,b)]);At.append(att(m,.3 if ed else 0,dk=dk))
            def side(L):
                for x,y in zip(L,L[1:]):
                    for k in(0,1):F.append([ID(k,*x),ID(k,*y),ID(k+1,*y),ID(k+1,*x)]);At.append(att(m,.6 if k else 0,dk=1 if k else .4))
            side([(0,b) for b in range(nu,-1,-1)]);side([(nv,b) for b in range(nu+1)]);side([(a,0) for a in range(nv+1)]);side([(a,nu) for a in range(nv,-1,-1)]);P.poly(xf(V,R,p),F,At)
# ---- Volumen ----
def sd_item(g,s,R,p,X,fk,k,S):
    q=(X-p)@R;s=np.maximum(np.abs(A(s)),1e-3);u=q/s
    if g in('PS','PHM'):
        n=np.linalg.norm(u,axis=-1)+1e-6
        if k=='chit' and min(s)>.13*S:   # ueberlappende Segmente
            f=u[...,0]*4.2+.3*np.abs(u[...,2]);n=n*(1-.085*(f-np.floor(f))+.03)
        d=(n-.5)/np.linalg.norm(u/n[...,None]/s,axis=-1)
        if g=='PHM':d=np.maximum(d,(-.19-u[...,1])*s[1])
        return d
    if g=='PCP':
        c=u.copy();c[...,1]-=np.clip(u[...,1],-.5,.5);n=np.linalg.norm(c,axis=-1)+1e-6;return (n-.5)/np.linalg.norm(c/n[...,None]/s,axis=-1)
    r=np.hypot(u[...,0],u[...,2])+1e-6
    if g=='PK':
        nx=np.stack([u[...,0]/r,np.full_like(r,.5),u[...,2]/r],-1)/1.118;return np.maximum((r-.5*(.5-u[...,1]))/1.118/np.linalg.norm(nx/s,axis=-1),(-.5-u[...,1])*s[1])
    if g in('PC','PC8','PH6','PTP','PHC'):
        nx=np.stack([u[...,0]/r,0*r,u[...,2]/r],-1);rb=.5 if g!='PTP' else .43+.07*np.clip(u[...,1]*2,-1,1);a=(r-rb)/np.linalg.norm(nx/s,axis=-1);b=(np.abs(u[...,1])-.5)*s[1];rd=.25*min(s);return np.hypot(np.maximum(a+rd,0),np.maximum(b+rd,0))+np.minimum(np.maximum(a+rd,b+rd),0)-rd
    rd=.3*min(s);b=np.abs(q)-s/2+rd;return np.linalg.norm(np.maximum(b,0),axis=-1)+np.minimum(b.max(-1),0)-rd
def box_sd(q,h,rd):b=np.abs(q)-A(h)+rd;return np.linalg.norm(np.maximum(b,0),axis=-1)+np.minimum(b.max(-1),0)-rd
def ell(q,r):r=A(r);n=np.linalg.norm(q/r,axis=-1)+1e-6;return (n-1)/np.linalg.norm(q/n[...,None]/r/r,axis=-1)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h),1-h   # Anteil b
def skull(X,p,r,snout):
    q=(X-p)/r;d=ell(q-A([-.12,.12,0]),(1.05,.98,.88));f=box_sd(q-A([.5+snout*.5,-.32,0]),(.42+snout*.5,.4,.46-.1*snout),.24);d,_=smin(d,f,.3)
    for z in(-1,1):d,_=smin(d,ell(q-A([.55,-.16,.52*z]),(.42,.15,.2)),.14);d,_=smin(d,ell(q-A([.72,.36,.33*z]),(.3,.12,.3)),.1)
    d=np.maximum(d,-ell(q-A([.98+snout,-.22,0]),(.22,.17,.1)))
    j=box_sd(q-A([.42+snout*.5,-.98,0]),(.5+snout*.45,.13,.4-.08*snout),.1);
    for z in(-1,1):j=np.minimum(j,box_sd((q-A([-.05,-.72,.4*z])),(.13,.34,.07),.05))
    return np.minimum(d,j)*r
def croc(X,p,R,s,low):
    """Krokodilkopf aus dem Schnauzen-Quader: hinten breit und hoch, vorne schmal, Nuestern, Brauenwuelste"""
    q=(X-p)@R;t=np.clip(q[...,0]/s[0]+.5,-.15,1.1);wf=np.interp(t,[0,.3,.6,.85,1,1.1],[1.45,1.3,.86,.74,.86,.6]);hf=np.interp(t,[0,.25,.45,.8,.95,1.1],[1.9,1.75,1.15,.8,.95,.6]) if not low else np.interp(t,[0,.3,1,1.1],[1.7,1.1,.7,.4])
    u=np.stack([q[...,0],q[...,1]/hf-(0 if low else .12*s[1]),q[...,2]/wf],-1);d=box_sd(u,(s[0]*.53,s[1]*.5,s[2]*.5),min(s[1],s[2])*.46)*.72
    if low:return d
    for z in(-1,1):
        d,_=smin(d,ell(q-A([-.2*s[0],1.0*s[1],.44*s[2]*z]),(.17*s[0],.42*s[1],.26*s[2])),.25*s[1]);d,_=smin(d,ell(q-A([.44*s[0],.45*s[1],.2*s[2]*z]),(.07*s[0],.3*s[1],.14*s[2])),.2*s[1]);d,_=smin(d,ell(q-A([-.4*s[0],-.3*s[1],.62*s[2]*z]),(.2*s[0],.9*s[1],.28*s[2])),.4*s[1])
    return d
def foot(X,p,R,s):
    q=(X-p)@R;t=np.clip(q[...,0]/s[0]+.5,0,1);u=np.stack([q[...,0]+.12*s[0],(q[...,1]+s[1]*.15)/np.interp(t,[0,.4,1],[1.5,1.25,.7]),q[...,2]/np.interp(t,[0,1],[.62,1.0])],-1);d=box_sd(u,(s[0]*.36,s[1]*.5,s[2]*.42),s[1]*.45)*.8
    for z in(-1,0,1):d,_=smin(d,ell(q-A([.3*s[0],-.1*s[1],.36*s[2]*z]),(.27*s[0],.48*s[1],.17*s[2])),.3*s[1])
    return d
def feather(P,s,R,p,m,tip,gl):
    """Schwungfeder: Kiel, Fahne mit Kerben, zur Spitze leuchtend"""
    rows=5 if LITE else 12;V=[];F=[];At=[];w=s[2]*.62;l=s[1];rg=P.rng
    for j in range(rows+1):
        t=j/rows;r=w*min(1,.25+t*3.2)*(1-max(0,(t-.72)/.3)**2)*(1 if j%3 else .8);c=.1*l*(t*t-.3*t)
        V+=[(c,(t-.5)*l-.05*l*(j%3==0),-r*.75),(c+s[0]*.9+.01*l,(t-.5)*l,0),(c,(t-.5)*l-.07*l*(j%3==1),r),(c-s[0]*.9,(t-.5)*l,0)]
    b=A(att(m));g=A(glowatt(tip))
    for j in range(rows):
        t=(j+.5)/rows;a=b.copy();a[:3]*=.8+.4*(j%2);k=np.clip((t-.35)*2.1,0,1)*gl
        if k>.12:a[:3]=a[:3]*(1-k)+g[:3]*k;a[6]=k*max(g[6],.16)
        for i in range(4):F.append([j*4+i,j*4+(i+1)%4,j*4+4+(i+1)%4,j*4+4+i][::-1]);At.append(tuple(a))
    P.poly(xf(V,R,p),F,At)
def volume(P,items,eyes,S,budget,amp):
    lo=np.min([i['lo'] for i in items],0);hi=np.max([i['hi'] for i in items],0);pad=.05*S+.02;lo=lo-pad;hi=hi+pad;ext=hi-lo;vx=max((ext.prod()/(1.5e5 if LITE else 1.15e6))**(1/3),ext.max()/(95 if LITE else 190));n=np.ceil(ext/vx).astype(int)+1
    ax=[lo[a]+np.arange(n[a])*vx for a in range(3)];D=np.full(n,9.);C=np.zeros((*n,3));M=np.zeros((*n,3));C[:]=items[0]['m']['c'];M[:]=(items[0]['m']['r'],items[0]['m']['m'],items[0]['m']['d'])
    for it in items:
        m=it['m'];k=it.get('bl',.25)*min(it['s']);mg=k*2+vx*3+.04*S;a=np.maximum(np.floor((it['lo']-mg-lo)/vx).astype(int),0);b=np.minimum(np.ceil((it['hi']+mg-lo)/vx).astype(int)+1,n)
        if(b<=a).any():continue
        sl=tuple(slice(x,y) for x,y in zip(a,b));X=np.stack(np.meshgrid(*[ax[i][sl[i]] for i in range(3)],indexing='ij'),-1)
        d=skull(X,it['p'],it['skull'],it.get('snout',0)) if it.get('skull') else croc(X,it['p'],it['R'],it['s'],it['croc']>1) if it.get('croc') else foot(X,it['p'],it['R'],it['s']) if it.get('foot') else sd_item(it['g'],it['s'],it['R'],it['p'],X,P.fk,m['k'],S)
        nd,h=smin(D[sl],d,max(k,vx*.8));D[sl]=nd;w=np.clip((h-.5)*2.4+.5,0,1)[...,None];C[sl]=C[sl]*(1-w)+m['c']*w;M[sl]=M[sl]*(1-w)+A([m['r'],m['m'],m['d']])*w
    X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);near=np.abs(D)<vx*6
    if amp:Q=X[near];D[near]-=amp*S*((noise(Q,3.2/S*1.5,3)-.5)*1.6+(np.abs(noise(Q+9,9/S,2)-.5)-.12)*.8)
    for e,r in eyes:
        ds=np.linalg.norm(X-e,axis=-1);D=np.maximum(D,r*1.45-ds);w=np.clip(1-(ds-r*1.5)/(r*.9),0,1)[...,None];C=C*(1-w)+C*w*.1
    if D.min()>0:return 0
    V,F,N_,_=marching_cubes(D,0.,spacing=(vx,)*3);F=F[:,::-1].astype(np.int32)
    if len(F)>budget:V,F=fs.simplify(V.astype(np.float32),F,target_count=int(budget),agg=4)
    V=np.asarray(V,float);idx=(V/vx).T;c=np.stack([map_coordinates(C[...,i],idx,order=1,mode='nearest') for i in range(3)],-1);mm=np.stack([map_coordinates(M[...,i],idx,order=0 if i==2 else 1,mode='nearest') for i in range(3)],-1);V=V+lo
    vol=np.einsum('ij,ij->i',V[F[:,0]],np.cross(V[F[:,1]],V[F[:,2]])).sum()
    if vol<0:F=F[:,::-1]
    P.T.append((V,F,c,mm));return len(F)
def thorns(P,S,cnt,col,ln):
    """kleine Dornen/Borsten auf dem Ruecken der Volumen"""
    m=matof(P.fk,col)
    for V,F,c,mm in P.T:
        a,b,d=V[F[:,0]],V[F[:,1]],V[F[:,2]];n=np.cross(b-a,d-a);ar=np.linalg.norm(n,axis=1)+1e-12;n=n/ar[:,None];w=ar*np.clip(n[:,1]+.25-.35*n[:,0],0,1)
        if w.sum()<=0:continue
        for i in P.rng.choice(len(F),min(cnt,len(F)),p=w/w.sum(),replace=False):
            q=(a[i]+b[i]+d[i])/3;y=n[i]+A([-.7,.1,0]);y/=np.linalg.norm(y);x=np.cross(y,[.3,.2,.9]);x/=np.linalg.norm(x);z=np.cross(x,y);l=ln*S*(.6+.8*P.rng.rand());horn(P,(l*.3,l,l*.3),np.stack([x,y,z],1),q+y*l*.36,m,5,3,.1)
def deck(P,s,R,p,m,S,team=0):
    """grosse Platte: Planken / Panzerplatten, Randleisten, Luken und Nieten statt einer leeren Flaeche"""
    s=A(s,float);t=int(np.argmin(s));u,v=[i for i in range(3) if i!=t]
    if s[u]<s[v]:u,v=v,u
    rg=P.rng;n=R[:,t];sides=[1 if n[1]>0 else -1] if abs(n[1])>.5 else [1,-1];org=m['k'] in('wood','bone','cloth');k=int(np.clip(round(s[u]/(s[v]*(.17 if org else .42))),4,11) if org else np.clip(round(s[u]/(s[v]*.42)),2,6));hh=min(s[t]*.5,.035*S)
    dkm=dict(m,c=m['c']*.38)
    def bx(cu,cv,su,sv,h,mm,sd,y0=0,tm=0,Q=None):
        z=np.zeros(3);z[u]=cu;z[v]=cv;z[t]=sd*(s[t]/2+y0+h/2-.1*h);q=np.zeros(3);q[u]=su;q[v]=sv;q[t]=h;cbox(P,q,R,p+R@z,mm,tm,mech=0,S=S)
    for sd in sides:
        for i in range(k):
            w=s[u]/k;cu=-s[u]/2+w*(i+.5);cs=[(0,.9)] if org else [(-.23,.42),(.23,.42)] if rg.rand()<.5 else [(rg.choice([-1,1])*.12,.62),]
            for cv,sv in cs:
                bx(cu,cv*s[v],w*(.9 if org else .88),sv*s[v]*(1-.05*rg.rand()*org),hh*(.5+.8*rg.rand()),dict(m,c=m['c']*(.72+.55*rg.rand())),sd)
        for q in(-1,1):bx(0,q*s[v]*.485,s[u]*1.01,s[v]*.055,hh*2.2,m if org else dkm,sd,0,team);bx(q*s[u]*.485,0,s[v]*.055,s[v]*1.0,hh*2.4,m if org else dkm,sd)
        if not org:
            for i in range(max(2,k-1)):
                a,b=(rg.rand()-.5)*.7*s[u],(rg.rand()-.5)*.6*s[v];q=s[v]*(.07+.1*rg.rand());bx(a,b,q*1.5,q,hh*3,dkm if i%2 else m,sd)
        else:
            for i in range(k):
                for q in(-.4,.4):bx(-s[u]/2+s[u]/k*(i+.5),q*s[v],s[v]*.05,s[v]*.05,hh*2.2,matof('sk','#5a5a5a') if m['k']=='wood' else dkm,sd)
def tdisc(P,s,R,p,m,S):
    """Teamfarben-Scheibe: dunkles Deck mit leuchtendem Ring und Strahlen"""
    d=matof('ar','#2e3238') if P.fk!='kt' else matof('kt','#2a2018')
    if P.fk=='lu':d=matof('lu','#b8ad94')
    if P.fk=='sk':d=matof('sk','#3a2a1a')
    r=min(s[0],s[2])/2;h=s[1];a=att(m,0,1);a0,aw,ad=att(d),att(d,.5),att(d,dk=.4);sg=40
    lathe(P,[(1,-.5,a0),(1.0,.3,aw),(.985,.5,a),(.93,.5,a),(.92,.3,ad),(.9,.42,aw),(.66,.42,a0),(.65,.25,ad),(.62,.25,ad),(.61,.42,aw),(.36,.42,a0),(.35,.3,ad),(.0,.3,ad)],s,R,p,sg,close=False)
    if LITE:return
    for i in range(12):
        Q=R@rotm((0,-i*.5236,0));cbox(P,(r*.22,h*.12+.004*S,r*(.035 if i%3 else .1)),Q,p+Q@A([r*.78,h*.44,0]),m if i%3==0 else d,1 if i%3==0 else 0,mech=0,S=S)
def build(fk,h,o):
    """ein Bauteil"""
    P=Part(fk,int(h[:7],36));B,T,Gg=[o['def'][k] for k in'btg'];al=B+T+Gg;pts=[]
    def bb(it):
        g,c,p,s,r=it;R=rotm(r);e=A([1,1,1.])*.5;e=A([.5,1,.5]) if g=='PCP' else A([.6,.6,.1]) if g in('PTF','PT') else e;q=np.abs(R)@(e*np.abs(A(s,float)));p=A(p,float);return p-q,p+q,R,p
    bx=[bb(i) for i in al];lo=np.min([b[0] for b in bx],0);hi=np.max([b[1] for b in bx],0);cat=o['cat'];key=o['keys'][0].split(':')[1];leg=cat!='b' and('L' in key[4:])
    S=float(np.sort(hi-lo)[-2:].mean()) if not leg else float((hi-lo).max());S*= .55 if cat=='b' else .8 if cat=='v' else 1
    eyes=[];vols=[];org=fk in ORG
    gl=[(A(i[2],float),min(i[3])/2) for i in Gg if i[0]=='PS' and max(i[3])<.2*S and max(i[3])/max(min(i[3]),1e-3)<2.2]
    for it in B+[]:
        g,c,p,s,r=it;lo_,hi_,R,pp=bb(it);m=matof(fk,c);s=[abs(x) for x in s];mn=min(s);sm=sorted(s)
        soft=org and m['k'] in('chit','skin') or org and m['k']=='bone' and g in('PS','PHM') and mn>.06*S or fk=='kt' and m['k']=='bone' and g in('PS','PCP','PC') and mn>.07*S or fk=='lu' and g in('PS','PCP') and m['k'] in('bone','cloth') and mn>.07*S
        D=dict(g=g,s=s,R=R,p=pp,m=m,lo=lo_,hi=hi_,bl=.55 if m['k']=='skin' else .35)
        if g=='PS' and m['k'] in('bone',) and max(s)/mn<1.7 and cat!='b' and fk in('lu','kt','hum','cyb'):
            e=[x for x,q in gl if np.linalg.norm(x-pp)<max(s)*.75 and x[0]>pp[0]]
            if len(e)>=2:
                r_=np.mean(s)/2*.95;sn=.35 if fk=='kt' else 0;D.update(skull=r_,snout=sn,lo=pp-r_*A([1.4,1.4,1.1]),hi=pp+r_*A([1.4+sn*2,1.3,1.1]));vols.append(D)
                for z in np.linspace(-.3,.3,6):
                    for y,q in((-.78,1),(-.86,-1)):horn(P,(.11*r_,.2*r_,.1*r_),rotm((0,0,math.pi if q>0 else 0)),pp+r_*A([.88+sn-.5*z*z,y,z]),m,5,2,0)
                continue
        if fk=='sk' and g=='PB' and cat=='u' and m['k']=='skin':
            if s[0]>1.8*s[2] and not leg:
                D.update(croc=2 if sum(lin(c))<sum(lin('#3a4a2a'))*.7 else 1,lo=lo_-A([.1,1,.5])*s[2]*.6,hi=hi_+A([.1,1,.5])*s[2]*.6);vols.append(D);continue
            if s[0]>1.3*s[2] and leg:
                D.update(foot=1,lo=lo_-.2*s[1],hi=hi_+.5*s[1]);vols.append(D)
                for z in(-1,0,1):horn(P,(s[1]*.55,s[0]*.42,s[1]*.5),R@rotm((0,0,-1.75)),pp+R@A([.6*s[0],-.22*s[1],.36*s[2]*z]),matof(fk,'#8a8468'),6,4,.2)
                continue
        if fk=='lu' and leg and g=='PC' and s[1]>8*s[0]:
            horn(P,(s[0]*1.3,s[1]*1.02,s[2]*1.3),R,pp,m,6,6,.1);feather(P,(s[0]*.3,s[1]*.94,s[1]*.2),R,pp+R@A([-.02*s[1],-.02*s[1],0]),m,[.6,1.8,3.4],.55);continue
        if soft and g in('PS','PHM','PCP','PC','PC8','PH6','PTP','PB','PK') and mn>.035*S and not(g=='PK' and mn<.12*S) and not(g in('PC','PC8') and mn<.08*S and m['k']=='chit'):vols.append(D);continue
        if g=='PB':
            if m['k'] in('steel','paint') and sm[0]<.35*sm[1] and sm[0]<.035*S and sm[1]<.12*S and sm[2]>4*sm[1]:cbox(P,s,R,pp,m,mech=0,S=S)
            else:
                big=sm[0]<.42*sm[1] and sm[1]>(.17 if cat!='b' else .22)*S and cat!='u' and not leg
                cbox(P,s,R,pp,m,mech=(m['k'] in('steel','paint','stone','gold') or fk=='lu' and cat=='b') and not big,S=S)
                if big and not LITE:deck(P,s,R,pp,m,S)
        elif g in('PC','PC8','PH6','PTP','PHC'):cyl(P,s,R,pp,m,S,sides={'PC8':8,'PH6':6}.get(g,0))
        elif g=='PK':
            if m['k']=='cloth' or(fk=='lu' and m['k']=='bone' and max(s[0],s[2])>.18*S and cat!='b'):robe(P,s,R,pp,m)
            elif m['k'] in('steel','gold') and(mn<.5*sm[1] or s[1]>3.2*max(s[0],s[2])) and cat!='b':blade(P,s,R,pp,m)
            elif m['k'] in('bone','chit','skin'):horn(P,s,R,pp,m,max(6,min(12,int(6+max(s[0],s[2])/S*30))),5 if mn<.05*S else 8)
            else:mcone(P,s,R,pp,m,S)
        elif g=='PCP':
            a0,aw,ad=att(m),att(m,.5),att(m,dk=.35);f=1/(1+2*0);S_=(s[0],s[1]*2,s[2]);q=.25;pr=[(.05,-.5,a0),(.55,-.46,a0),(.87,-.375,aw),(1,-.25,ad),(.95,-.23,a0),(1,-.2,a0),(1,.2,aw),(.95,.23,ad),(1,.25,a0),(.87,.375,a0),(.55,.46,a0),(.05,.5,a0)];lathe(P,pr,S_,R,pp,int(np.clip(9+mn/S*40,8,20)))
        elif g in('PS','PHM'):
            if mn>.16*S and m['k'] in('steel','paint','gold'):dome(P,s,R,pp,m,S,.62 if g=='PHM' else 1)
            else:ball(P,s,R,pp,att(m,.1),int(np.clip(8+mn/S*40,7,18)),int(np.clip(6+mn/S*26,5,12)),.62 if g=='PHM' else 1)
        elif g in('PTF','PT'):torus(P,s,R,pp,m,.05 if g=='PTF' else .08,6.2832 if g=='PTF' else math.pi,S)
        elif g=='PO':
            V=[(0,.5,0),(0,-.5,0)]+[(math.cos(i*1.0472)*.42*q,y,math.sin(i*1.0472)*.42*q) for y,q in((.18,1),(-.18,1)) for i in range(6)];F=[[0,2+(i+1)%6,2+i] for i in range(6)]+[[1,8+i,8+(i+1)%6] for i in range(6)]+[[2+i,2+(i+1)%6,8+(i+1)%6,8+i] for i in range(6)];P.poly(xf(A(V)*A(s),R,pp),F,[att(m,.25*(i%2)) for i in range(18)])
    if vols:
        for x,q in gl:
            if any(np.all(x>v['lo']-.05*S) and np.all(x<v['hi']+.05*S) for v in vols):eyes.append((x,q))
        bud=o.get('bud') or {'u':4200,'v':6500,'b':7000}[cat]*(.16 if leg else 1);volume(P,vols,eyes,S,max(180,bud*.2) if LITE else max(500,bud),{'kt':.012,'sk':.012,'ali':.016}.get(fk,.004))
        if cat!='b' and not leg and not LITE:
            if fk in('kt','ali'):thorns(P,S,26,'#b8a888',.075);
            if fk=='sk':thorns(P,S,34,'#6a6a50',.085)
    team=dict(c=A([.5]*3),r=.32,m=.35,d=0,k='team')
    for it in T:
        g,c,p,s,r=it;_,_,R,pp=bb(it);a=att(team,0,1)
        s1=sorted(abs(x) for x in s)
        if g=='PB' and s1[0]<.3*s1[1] and s1[1]>.2*S and cat!='u':
            q=matof(fk,{'hum':'#3a3d42','kt':'#5a4a3a','sk':'#4a3420','ar':'#3a3e46','lu':'#d8ccb0'}.get(fk,'#3a3d42'));cbox(P,s,R,pp,q,mech=0,S=S);deck(P,s,R,pp,q,S,1)
        elif g in('PC','PC8','PH6','PTP') and abs(s[1])<.35*min(abs(s[0]),abs(s[2])) and min(abs(s[0]),abs(s[2]))>.3*S:tdisc(P,[abs(x) for x in s],R,pp,team,S)
        elif g=='PB':cbox(P,s,R,pp,team,1,S=S)
        elif g in('PC','PC8','PH6','PTP'):cyl(P,s,R,pp,team,S,1)
        elif g in('PTF','PT'):torus(P,s,R,pp,team,.05 if g=='PTF' else .08,6.2832 if g=='PTF' else math.pi,S,team=1)
        elif g=='PK':horn(P,s,R,pp,team,8,5,0,ga=a)
        else:ball(P,s if g!='PCP' else(s[0],s[1]*2,s[2]),R,pp,a,14,8,.62 if g=='PHM' else 1)
    for it in Gg:
        g,c,p,s,r=it;_,_,R,pp=bb(it);a=glowatt(c);S1=sorted(abs(x) for x in s)
        if fk=='lu' and g=='PB' and leg and S1[1]>6*S1[0]:feather(P,(s[0],s[1]*1.08,s[2]*1.15),R,pp,matof(fk,'#e0d6c0'),[min(x*3.2,3.6) for x in c],1);continue
        if fk=='lu' and g=='PS' and cat=='u' and not leg and max(c)<1.1 and s[0]>.12*S:
            q=[min(x*2.2,3) for x in c];horn(P,(s[0]*1.1,s[1]*3.4,s[2]*1.1),rotm((math.pi+.25*(pp[2]>0)-.12,0,.35)),pp-A([.05*S,s[1]*.7,0]),team,9,7,.18,ga=glowatt(q));continue
        if g=='PB':cbox(P,s,R,pp,team,ga=a,S=S)
        elif g in('PC','PC8','PH6','PTP','PHC'):cyl(P,s,R,pp,team,S,ga=a)
        elif g in('PTF','PT'):torus(P,s,R,pp,team,.05 if g=='PTF' else .08,6.2832 if g=='PTF' else math.pi,S,ga=a)
        elif g=='PK':horn(P,s,R,pp,team,8,6,0,ga=a)
        elif g=='PO':ball(P,s,R,pp,a,6,2)
        else:ball(P,s if g!='PCP' else(s[0],s[1]*2,s[2]),R,pp,a,10 if max(s)<.1*S else 16,7 if max(s)<.1*S else 10)
    return finish(P,S,cat,leg)
def finish(P,S,cat,leg):
    VV=[];TR=[];AT=[];NN=[];n=0
    if P.V:
        V=np.concatenate(P.V);me=bpy.data.meshes.new('m');me.from_pydata(V.tolist(),[],P.F);me.update();me.set_sharp_from_angle(angle=math.radians(38));me.calc_loop_triangles();cn=np.empty(len(me.loops)*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)
        lt=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',lt);pi=np.empty(len(me.loop_triangles),np.int32);me.loop_triangles.foreach_get('polygon_index',pi);lv=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',lv)
        VV.append(V[lv[lt]]);NN.append(cn[lt]);AT.append(np.repeat(A(P.A,float)[pi],3,0));bpy.data.meshes.remove(me)
    for V,F,c,mm in P.T:
        fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N=np.zeros_like(V)
        for i in range(3):np.add.at(N,F[:,i],fn)
        N/=np.linalg.norm(N,axis=1)[:,None]+1e-12;a=np.zeros((len(V),8));a[:,:3]=c;a[:,3:5]=mm[:,:2];a[:,7]=np.round(mm[:,2])
        # Kruemmung: Kanten heller, Mulden dunkler
        cu=np.zeros(len(V));ct=np.zeros(len(V))
        for i,j in((0,1),(1,2),(2,0)):
            e=V[F[:,j]]-V[F[:,i]];l=np.linalg.norm(e,axis=1)+1e-9;q=-np.einsum('ij,ij->i',e/l[:,None],N[F[:,i]]);np.add.at(cu,F[:,i],q);np.add.at(ct,F[:,i],1);q=np.einsum('ij,ij->i',e/l[:,None],N[F[:,j]]);np.add.at(cu,F[:,j],q);np.add.at(ct,F[:,j],1)
        cu=cu/np.maximum(ct,1);a[:,:3]*=np.clip(1+cu*2.6,.45,1.9)[:,None];f=F.ravel();VV.append(V[f]);NN.append(N[f]);AT.append(a[f])
    V=np.concatenate(VV);N=np.concatenate(NN);T=np.concatenate(AT);key=np.round(np.concatenate([V/S*4000,N*60,T*200],1)).astype(np.int32);_,ui,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();V,N,T=V[ui],N[ui],T[ui];F=inv.reshape(-1,3);F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    # Umgebungsverdeckung
    t=BVHTree.FromPolygons(V.tolist(),F.tolist());rg=np.random.RandomState(3);K=10 if LITE else 18;dirs=rg.normal(size=(K,3));dirs/=np.linalg.norm(dirs,axis=1)[:,None];ao=np.zeros(len(V));dist=.45*S;pk=np.round(V/S*300).astype(int);cache={}
    for i in range(len(V)):
        if T[i,6]>0:ao[i]=1;continue
        q=(*pk[i],*np.round(N[i]*2).astype(int));
        if q in cache:ao[i]=cache[q];continue
        nn=N[i];o=V[i]+nn*.006*S;w=0;s=0
        for d in dirs:
            c=float(d@nn);d2=d if c>0 else d-2*c*nn;c=abs(c);w+=c;r=t.ray_cast(o.tolist(),d2.tolist(),dist)
            if r[0] is not None:s+=c*(1-(r[3]/dist)**.7)
        ao[i]=cache[q]=1-s/max(w,1e-6)
    ao=np.clip((ao-.12)/.8,0,1);y=(V[:,1]-V[:,1].min())/(np.ptp(V[:,1])+1e-6);C=T[:,:3];g=T[:,6]>0
    nz=noise(V,5/S,3);nz2=noise(V+5,16/S,2);v=(.7+.6*nz)*(.86+.28*nz2);up=np.clip(N[:,1],0,1)
    base=C*v[:,None];cav=np.clip(1.25-ao*1.25,0,1)*.65;base=base*(1-cav[:,None])+A([.02,.014,.01])*cav[:,None];C=np.where(g[:,None],C,np.clip(base,0,1))
    ro=np.where(g,.4,np.clip(T[:,3]+(nz2-.5)*.25+cav*.35,.1,1));mt=np.where(g,0,T[:,4]*(1-cav*.6))
    a=np.stack([*np.sqrt(np.clip(C,0,1)).T,ao],1);b=np.stack([ro,mt,T[:,5],T[:,6]],1)
    return V,N,(a*255+.5).astype(np.uint8),(b*255+.5).astype(np.uint8),T[:,7].astype(np.int8),F
def main():
    global LITE;tl=0
    fk=sys.argv[1];pat=sys.argv[2] if len(sys.argv)>2 else '';PF,SF=('parts_r.json','_r')if '-r' in sys.argv else('parts.json','');pat=''if pat=='-r' else pat;J=json.load(open(os.path.join(HERE,PF)));H={};buf=[];off=0;t0=time.time();tv=tt=0
    for h,o in J.items():
        if o['fk']!=fk or(pat and not any(pat in k for k in o['keys'])):continue
        for LITE in(0,1):
            try:V,N,a,b,d,F=build(fk,h,o)
            except Exception as e:
                import traceback;traceback.print_exc();print('FEHLER',o['keys'][0],e);continue
            lo=V.min(0);sz=np.maximum(np.ptp(V,axis=0),1e-6);q=np.round((V-lo)/sz*65535).astype('<u2');n8=np.zeros((len(V),4),np.int8);n8[:,:3]=np.round(N*127);n8[:,3]=d;big=len(V)>65535;ix=F.astype('<u4' if big else '<u2').ravel()
            dat=[q.T.tobytes(),n8.T.tobytes(),a.T.tobytes(),b.T.tobytes(),ix.tobytes()];L=sum(map(len,dat));pd=(-L)%4;buf+=dat+[b'\0'*pd];H[h+('l' if LITE else '')]=[off,len(V),len(ix),int(big)]+[round(float(x),4) for x in(*lo,*sz)];off+=L+pd
            if LITE:tl+=len(F)
            else:tv+=len(V);tt+=len(F)
        if pat:print(o['keys'][0],len(V),len(F),round(time.time()-t0,1))
    z=gzip.compress(b''.join(buf),9);out=os.path.join(OUT,f'f_{fk}{SF}.json');json.dump({'h':H,'d':base64.b64encode(z).decode()},open(out,'w'),separators=(',',':'));print(fk,len(H),'Teile',tv,'Ecken',tt,'Dreiecke, sparsam',tl,round(len(z)/1e6,2),'MB',round(time.time()-t0),'s')
main()
