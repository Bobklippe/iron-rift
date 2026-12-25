"""Packt hd/<name>.json: Netze als Differenzen, nach Bytes sortiert und mit gzip verdichtet (Feld z, base64). Verlustfrei, etwa ein Drittel der Groesse.
python pack.py name1 name2 ...  |  python pack.py -u name ...  (wieder auspacken, z. B. fuer fixlod/lodsplit)"""
import sys,os,json,base64,gzip,numpy as np
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','hd'); T={'p':(np.uint16,3),'nr':(np.int8,3),'uv':(np.uint16,2),'sk':(np.uint8,4)}
def enc(a,c,bits):
    a=a.reshape(-1,c).astype(np.int64); d=np.diff(a,axis=0,prepend=np.zeros((1,c),np.int64)); m=1<<bits; d=(d+m//2)%m-m//2; z=np.where(d<0,-2*d-1,2*d).astype(np.uint64); return b''.join(((z>>np.uint64(8*k))&np.uint64(255)).astype(np.uint8).T.tobytes() for k in range(bits//8))
def dec(b,n,c,bits):
    z=sum(np.frombuffer(b[k*n*c:(k+1)*n*c],np.uint8).reshape(c,n).T.astype(np.int64)<<(8*k) for k in range(bits//8)); d=np.where(z&1,-((z+1)>>1),z>>1); return np.cumsum(d,axis=0)%(1<<bits)
def pack(D):
    B=[]
    for m in D['meshes'].values():
        n=m['n']; big=n>=65536
        for k,(t,c) in T.items(): a=np.frombuffer(base64.b64decode(m.pop(k)),t); B.append(enc(a,c,8*t().itemsize) if n else b'')
        ix=np.frombuffer(base64.b64decode(m.pop('ix')),np.uint32 if big else np.uint16); m['ni']=len(ix); B.append(enc(ix,1,32 if big else 16) if len(ix) else b'')
    D['z']=base64.b64encode(gzip.compress(b''.join(B),9,mtime=0)).decode(); return D
def unpack(D):
    b=gzip.decompress(base64.b64decode(D.pop('z'))); o=0
    for m in D['meshes'].values():
        n=m['n']; big=n>=65536
        for k,(t,c) in T.items(): s=8*t().itemsize; L=n*c*s//8; a=dec(b[o:o+L],n,c,s) if n else np.zeros(0); o+=L; m[k]=base64.b64encode(a.astype(np.uint8 if s==8 else t).tobytes()).decode()
        ni=m.pop('ni'); s=32 if big else 16; L=ni*s//8; a=dec(b[o:o+L],ni,1,s) if ni else np.zeros(0); o+=L; m['ix']=base64.b64encode(a.astype(np.uint32 if big else np.uint16).tobytes()).decode()
    return D
if __name__=='__main__':
    u='-u' in sys.argv; s0=s1=0
    for nm in [a for a in sys.argv[1:] if a!='-u']:
        f=f'{H}/{nm}.json'
        if not os.path.exists(f): continue
        t=open(f).read(); D=json.loads(t)
        if 'meshes' not in D or ('z' in D)!=u: continue
        if u: D=unpack(D)
        else:
            ref=json.loads(t)['meshes']; D=pack(D); assert unpack(json.loads(json.dumps(D)))['meshes']=={k:{**v} for k,v in ref.items()} or all(unpack(json.loads(json.dumps(D)))['meshes'][k][q]==v[q] for k,v in ref.items() for q in(*T,'ix')),nm
        r=json.dumps(D,separators=(',',':')); open(f,'w').write(r); s0+=len(t); s1+=len(r)
    print('gepackt' if not u else 'ausgepackt',s0//1000,'->',s1//1000,'KB')
