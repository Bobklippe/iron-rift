"""Feintexturen fuer die Schmiede-Modelle: d_org.webp (3 Kacheln je 512 nebeneinander: Chitin/Knochen, Schuppen, Holz/Stoff). RG = Normale, B = Hoehe"""
import numpy as np,os
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from PIL import Image
N=512;rg=np.random.RandomState(4);y,x=np.mgrid[0:N,0:N]/N
def pn(sx,sy,p=1.6,seed=0):
    r=np.random.RandomState(seed);f=np.fft.fft2(r.normal(size=(N,N)));kx=np.fft.fftfreq(N)*N/sx;ky=np.fft.fftfreq(N)*N/sy;K=np.hypot(*np.meshgrid(kx,ky));h=np.fft.ifft2(f/(1+K**2)**p).real;h-=h.mean();return h/h.std()
def vor(P,sc=(1,1)):
    Q=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);t=cKDTree(Q*sc);d,i=t.query(np.stack([x,y],-1).reshape(-1,2)*sc,k=2);return d[:,0].reshape(N,N),d[:,1].reshape(N,N),(i[:,0]%len(P)).reshape(N,N)
def grid(n,m,j,off=.5):
    return np.array([((i+(k%2)*off+.5+rg.uniform(-j,j))/n%1,(k+.5+rg.uniform(-j,j))/m%1) for k in range(m) for i in range(n)])
def nm(h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s;l=np.sqrt(dx*dx+dy*dy+1);return np.stack([-dx/l*.5+.5,dy/l*.5+.5,(h-h.min())/np.ptp(h)],-1)
n01=lambda h:(h-h.min())/np.ptp(h)
# Chitin/Knochen: Poren, feine Laengsriefen, Risse
d1,d2,_=vor(rg.rand(420,2));por=np.clip(d1/.012,0,1);a1,a2,_=vor(rg.rand(26,2)+.0);cr=np.clip((a2-a1)/.012,0,1)
h=.5*n01(pn(30,3,1.2,1))+.25*n01(pn(8,8,1.4,2))+.35*por+.3*cr;A=nm(gaussian_filter(h,.8,mode='wrap'),9)
# Schuppen: versetzt, ueberlappend, unterschiedlich gross
P=grid(15,18,.16);d1,d2,i=vor(P,(1,.8));P2=P[i];dy=((y-P2[...,1]+.5)%1-.5);e=np.clip((d2-d1)/.02,0,1)**.6;v=rg.rand(len(P))[i];h=e*(.55+.35*v)+np.clip(-dy*9,-.4,.4)*.5*e+.08*n01(pn(40,40,1.2,5));B=nm(gaussian_filter(h,.9,mode='wrap'),10)
# Holz/Leder/Stoff: Fasern mit Schraffur
h=.7*n01(pn(4,46,1.1,7))+.3*n01(pn(60,60,1,8))+.2*n01(pn(10,10,1.6,9));C=nm(gaussian_filter(h,.6,mode='wrap'),7)
Image.fromarray((np.clip(np.concatenate([A,B,C],1),0,1)*255).astype(np.uint8)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','hd','d_org.webp'),quality=88,method=6)
