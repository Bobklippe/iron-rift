"""Gemeinsame Formen und Materialien der Kh'tar: schillerndes Chitin, Leuchtsaecke, Knochenkanten"""
import kit; from kit import *; from shapes import *
S2=(1,-1)
def kmats():
    material('ch','#0b2a1c',.6,.24,wear='#a7b98a',wearAmt=.5,grime=.45,bump=.75,seed=1,dust='#070504',chitin=1,alt='#26123e',cell=4.2)
    material('c2','#1b0f2c',.6,.26,wear='#a08bbd',wearAmt=.5,grime=.45,bump=.75,seed=2,dust='#070405',chitin=1,alt='#0c2f2c',cell=5.5)
    material('pl','#650d09',.4,.28,wear='#dccb9c',wearAmt=.6,grime=.4,paint=1,bump=.7,seed=5,dust='#090504',chitin=.8,alt='#3c0610',cell=4.5)
    material('fl','#4a2322',0,.34,wearAmt=0,grime=.45,bump=1.1,organic=1,seed=3,cell=4.5,vein='#14070c',dust='#0a0504')
    material('bn','#b9a67a',0,.45,wear='#f0e4c4',wearAmt=.45,grime=.95,bump=.6,seed=4,dust='#241407')
    material('dk','#0b0c0e',.3,.3,wear='#3c4a40',wearAmt=.2,grime=.3,bump=.3,seed=7)
    kit.GLP=('gl',); material('gl','#2a3a08',0,.3,wearAmt=0,grime=0,emis=1)
def E(x,y,t,b,w,k=.0):
    """Querschnitt: x, Mittelhoehe, Hoehe oben/unten, halbe Breite, k = Kiel auf dem Ruecken"""
    return (x,[(0,y+t+k),(w*.42,y+t*.93),(w*.8,y+t*.6),(w,y+.02),(w*.86,y-b*.55),(w*.45,y-b*.92),(0,y-b)])
def sac(p,r,b,sc=(1,1,1),rot=(0,0,0),rib=3):
    """Leuchtsack: glatte Blase, von dunklen Spangen gehalten"""
    sph(r,p,'gl',b,rot=rot,sc=sc,u=20,v=14)
    for i in range(rib):
        a=-55+110*i/max(1,rib-1); q=r*math.cos(math.radians(a))*1.02; torus(q,r*.075,(p[0]+r*sc[0]*math.sin(math.radians(a)),p[1],p[2]),'fl',b,rot=(0,0,90),seg=22,ring=6,sc=(sc[1],1,sc[2]))
def eye(p,r,b,s,sc=(1.3,1,.7),n=3):
    """Augengruppe: ein grosses Schlitzauge unter schwerer Braue, dahinter kleine Nebenaugen"""
    x,y,z=p; sph(r*1.1,p,'dk',b,sc=(1.35,.85,.75),rot=(0,0,-14),u=18,v=12); sph(r*.8,(x+r*.38,y-r*.04,z+r*.3*s),'gl',b,sc=(1.25,.5,.6),rot=(0,-18*s,-16),u=16,v=11)
    fin([(x-r*1.5,y+r*.55,z+r*.35*s),(x,y+r*1.15,z+r*.75*s),(x+r*1.75,y+r*.3,z+r*.35*s)],[(x-r*1.4,y+r*.35,z-r*.4*s),(x,y+r*1.0,z-r*.3*s),(x+r*1.6,y+r*.4,z-r*.35*s)],r*.45,'ch',b,nu=10,nv=4,edge=.4)
    for k in range(n): sph(r*(.26-.04*k),(x-r*(1.0+.6*k),y+r*(.1+.05*k),z+r*(.72-.1*k)*s),'gl',b,sc=(1.1,.8,.8),u=10,v=7)
def mandible(p,l,b,s,r=.16,open_=.5):
    x,y,z=p; tube([(x,y,z*s),(x+l*.4,y-.05*l,(z+open_*l*.55)*s),(x+l*.8,y-.08*l,(z+open_*l*.42)*s),(x+l,y-.05*l,(z-.05*l)*s)],r,'bn',b,seg=10,r2=.02,sub=6)
    for k in(.45,.65): spike((x+l*k,y-.06*l,(z+open_*l*.42)*s),(.4,0,-1*s),r*.45,l*.2,'bn',b)
def leg(k,K,F,r,cl=1,hump=.5,barb=3):
    """Bein in der Ebene (x nach aussen, y oben): Oberschenkel k+a, Schiene k+s, Fuss k+f"""
    kx,ky=K; fx,fy=F; a,s,f=k+'a',k+'s',k+'f'; N=Vector((-ky,kx,0)).normalized()
    m=lambda t,o:(kx*t+N.x*o,ky*t+N.y*o,0)
    sph(r*1.35,(0,0,0),'c2',a,u=14,v=10); tube([(0,0,0),m(.45,hump*r*.6),(kx,ky,0)],r*1.05,'fl',a,seg=12,r2=r*.6,sub=5)
    for z in S2: fin([m(-.02,r*.5),m(.3,r*1.25),m(.7,r*1.15),m(1.02,r*.55)],[(m(-.02,0)[0],m(-.02,0)[1]-r*.2,r*.95*z),(m(.3,0)[0],m(.3,0)[1]-r*.35,r*1.4*z),(m(.7,0)[0],m(.7,0)[1]-r*.2,r*1.1*z),(m(1.0,0)[0],m(1.0,0)[1],r*.6*z)],r*.3,'ch',a,bulge=(N.x*r*.35,N.y*r*.35,r*.3*z),nu=12,nv=5,tipth=.8)
    for i in range(barb): t=.3+.26*i; p=m(t,r*1.15); spike(p,(N.x-.35,N.y,0),r*.26,r*(1.5-.2*i),'bn',a)
    sph(r*.85,(kx,ky,0),'c2',s,u=14,v=10); torus(r*.8,r*.14,(kx,ky,0),'gl',s,rot=(90,0,0),seg=18,ring=6)
    d=Vector((fx-kx,fy-ky,0)); n2=Vector((-d.y,d.x,0)).normalized(); q=lambda t,o:(kx+d.x*t+n2.x*o,ky+d.y*t+n2.y*o,0)
    tube([(kx,ky,0),q(.25,r*.5),q(.6,r*.25),(fx,fy,0)],r*.75,'ch',s,seg=11,r2=r*.3,sub=5)
    fin([q(.04,r*.75),q(.3,r*1.25),q(.62,r*.85),q(.95,r*.3)],[q(.04,r*.1),q(.3,r*.35),q(.62,r*.2),q(.95,0)],r*.5,'pl',s,nu=12,nv=4,edge=.25,tipth=.5)
    for i in range(barb): t=.3+.2*i; spike(q(t,r*.05),(-n2.x+d.normalized().x*.6,-n2.y+d.normalized().y*.6,0),r*.2,r*.95,'bn',s)
    sph(r*.36,(fx,fy,0),'c2',f,u=10,v=8)
    for zz,ax in((0,1),(.75,.6),(-.75,.6),(0,-.8)): tube([(fx,fy,0),(fx+r*.7*ax*cl,fy+r*.12,r*.75*zz*cl),(fx+r*1.5*ax*cl,fy-r*.62,r*1.2*zz*cl)],r*.24,'bn',f,seg=8,r2=.015,sub=4)
def ridge(H,u0,u1,n,b,l,lean=-.7,r=.12,mat='bn',v=0):
    for i in range(n):
        u=u0+(u1-u0)*i/max(1,n-1); p=H.S(u,v); k=math.sin(math.pi*(i+.7)/(n+.4)); spike(tuple(p-np.array([0,.05,0])),(lean,1,0),r*(.6+.5*k),l*(.45+.6*k),mat,b,bend=(-l*.25,0,0))
def glowseam(H,u,v0,v1,b,w=.06,o=.03,n=6,both=True):
    """Leuchtporen in einer Reihe, nach aussen kleiner"""
    for sd in (S2 if both else (1,)):
        for i in range(n):
            v=v0+(v1-v0)*i/max(1,n-1); p=H.S(u,v,sd); N=H.N(u,v,sd); r=w*(1.1-.5*abs(2*i/max(1,n-1)-1)); sph(r*1.45,tuple(p+N*(o-.02)),'dk',b,u=10,v=7); sph(r,tuple(p+N*(o+r*.75)),'gl',b,u=10,v=7)
def ribs(H,u0,u1,vs,b,mat='ch',th=.07,off=.2,w=.07,both=True,nu=9):
    for v in vs: H.plate(u0,u1,v-w,v+w,mat,b,th=th,off=off,nu=nu,both=both)
def frill(H,u,v0,v1,n,b,l=.6,lean=-.5,r=.13,off=.1,mat='bn'):
    """Dornenkranz am Panzerrand"""
    for sd in S2:
        for i in range(n):
            v=v0+(v1-v0)*i/max(1,n-1); p=H.S(u,v,sd); N=H.N(u,v,sd); k=.65+.5*math.sin(math.pi*(i+.5)/n); d=N+np.array([lean,.15,0]); spike(tuple(p+N*off),tuple(d),r*k,l*k,mat,b,bend=(-l*.3*k,l*.1*k,0))
def saddle(H,u,b):
    H.plate(u-.42,u+.42,0,1.0,'fl',b,th=.16,off=.16,nu=6); H.trim(u+.45,0,1.3,b,w=.14,th=.16,o=.2,mat='bn'); H.trim(u-.45,0,1.15,b,w=.12,th=.2,o=.2,mat='bn')
def gunpod(P,b,l=2.6,r=.3,mat='ch'):
    """Stachelwerfer: Chitinrohr mit Muskelringen, Muendung vorne"""
    x,y,z=P; lathe([(r*.5,-.7),(r*1.25,-.5),(r*1.5,.0),(r*1.1,.6),(r*.8,l*.6),(r*.95,l*.9),(r*1.1,l),(r*.62,l+.02),(r*.55,l*.8)],P,mat,b,rot=(0,0,-90),seg=20)
    for k in range(4): torus(r*(1.42-.13*k),r*.16,(x+.05+k*.33,y,z),'fl',b,rot=(0,0,90),seg=20,ring=6)
    for k in range(5):
        a=2*math.pi*k/5+.3; c,s_=math.cos(a),math.sin(a); tube([(x+l*.55,y+r*.8*c,z+r*.8*s_),(x+l*.9,y+r*1.35*c,z+r*1.35*s_),(x+l*1.16,y+r*.8*c,z+r*.8*s_)],r*.2,'bn',b,seg=7,r2=.015,sub=5)
    cyl(r*.55,r*.55,.08,(x+l*.84,y,z),'gl',b,rot=(0,0,-90),seg=14)
