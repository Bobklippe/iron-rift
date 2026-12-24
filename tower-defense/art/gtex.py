"""Werkzeuge fuer nahtlose Texturen: Rauschen, Zellen, Normalen (RG = Normale, B = Hoehe, Farbe separat)"""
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
