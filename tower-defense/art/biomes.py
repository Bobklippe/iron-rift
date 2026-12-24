"""Boden und Fels der Einsaetze 2-5: python biomes.py acid|lava|ruin|ice"""
import sys; from gtex import *
W=sys.argv[1]; V=lambda *a: np.array(a)
def mixc(a,b,t): t=np.clip(t,0,1)[...,None]; return a*(1-t)+b*t
def shade(h,s=8,k=2.6,lo=.3,hi=1.2): return np.clip(1-(blur(h,s)-h)*k,lo,hi)[...,None]
w1,w2=(spec(1.6)-.5)*.1,(spec(1.6)-.5)*.1; f=spec(1.35); g=spec(.7,20); big=spec(1.8)
if W=='acid':
    # Moosboden mit Wurzelgeflecht, Sporenknoten und feuchten Mulden
    d1,d2,i1=voro(6,31,w1*1.6,w2*1.6); root=np.exp(-((d2-d1)/.07)**2)*st(spec(1.4),.35,.6); e1,e2,_=voro(15,32,w2*1.2,w1*1.2); root2=np.exp(-((e2-e1)/.08)**2)*st(spec(1.5),.45,.65)
    m1,_,im=voro(44,33,w1*.4,w2*.4); moss=np.sqrt(np.clip(1-(m1/.62)**2,0,1))*st(big,.38,.62); k1,_,ik=voro(26,34); knob=np.where(ik>.86,np.sqrt(np.clip(1-(k1/.3)**2,0,1)),0); pud=st(blur(f,14),.40,.33)
    h=.36+.32*(f-.5)+.05*g+.15*moss+.24*root+.12*root2+.16*knob; h=np.clip(h*(1-pud)+.2*pud,0,1)
    soil=(.42+.5*(f-.5)+.2*(g-.5))[...,None]*V(.95,.86,.66); c=mixc(soil,(.36+.34*moss+.3*(g-.5))[...,None]*V(.72,1.0,.38),moss*1.2); c=mixc(c,(.46+.4*(f-.5))[...,None]*V(1.0,.72,.62),np.maximum(root,root2*.8)*.85); c=mixc(c,np.ones((N,N,1))*V(.86,.88,.42)*.85,st(knob,.2,.7)); c=mixc(c,np.ones((N,N,1))*V(.2,.27,.1),pud*.9)
    out('g_acid',h,c*shade(h)+.05,28)
    q1,q2,iq=voro(6,41,w1*1.5,w2*1.5); a1,_,ia=voro(18,42,w1,w2); pore=np.where(ia>.45,st(a1,.42,.2),0); lay=Y*7+(spec(1.7)-.5)*3; fr=lay%1; r=spec(1.15)
    h=np.clip(.4+.22*st(fr,0,.8)*(1-st(fr,.88,1))+.35*(r-.5)+.16*np.sqrt(np.clip(1-(q1/.8)**2,0,1))-.3*pore,0,1); c=(.42+.45*(r-.5)+.15*iq)[...,None]*V(.92,.9,.72); c=mixc(c,V(.5,.68,.2)*np.ones((N,N,1)),st(big,.5,.7)*.55); c=mixc(c,V(.12,.16,.06)*np.ones((N,N,1)),pore*.8); out('r_acid',h,c*shade(h,10)+.04,24)
elif W=='lava':
    # Basaltplatten; tiefe Fugen gluehen im Spiel (Hoehe < .12)
    d1,d2,i1=voro(7,51,w1*.9,w2*.9); fug=1-st(d2-d1,.02,.15); e1,e2,i2=voro(19,52,w2*.5,w1*.5); fine=(1-st(e2-e1,0,.1))*st(spec(1.5),.4,.6); rope=.5+.5*np.sin((d1*7+(spec(1.6)-.5)*5)*2*np.pi); s1,_,is_=voro(70,53); ves=np.where(is_>.7,np.clip(1-(s1/.4)**2,0,1),0)
    h=.52+.12*i1+.28*(f-.5)+.05*g+.05*rope*(i1>.5)-.12*fine-.09*ves; h=np.clip(h*(1-fug)+fug*.03,0,1)
    t=.3+.16*i1+.42*(f-.5)+.18*(g-.5)-.14*fine-.1*ves; c=t[...,None]*V(1.,.92,.9); c=mixc(c,(.4+.3*(g-.5))[...,None]*V(1.0,.62,.42),st(spec(1.6),.58,.75)*.7); c*=(1-.75*fug)[...,None]; out('g_lava',h,c*shade(h)+.05,30)
    n=9; col=(X+w1*.35)*n; fx_=col%1; ci=np.floor(col).astype(int)%n; rr=np.random.default_rng(5).random(n); sp=np.minimum(fx_,1-fx_); rows=(Y*4+rr[ci]*4+(spec(1.6)-.5)*.3)%1; gap=1-st(sp,0,.09); cut=1-st(np.minimum(rows,1-rows),0,.035); rnd_=np.sqrt(np.clip(1-((fx_-.5)*1.9)**2,0,1)); r=spec(1.2)
    h=np.clip(.2+.42*rnd_*(.7+.3*rr[ci])+.3*(r-.5)-.2*cut-.15*gap,0,1); t=.34+.18*rr[ci]+.42*(r-.5)-.2*gap-.12*cut; out('r_lava',h,t[...,None]*V(1.,.9,.87)*shade(h,9)+.04,24)
elif W=='ruin':
    # Geborstene Betonplatten, Schotter, Asche
    n=4; ux=X*n+w1*.25; uy=Y*n+w2*.25; ex_=np.minimum(ux%1,1-ux%1); ey_=np.minimum(uy%1,1-uy%1); joint=1-st(np.minimum(ex_,ey_),.004,.022); pi=(np.floor(ux).astype(int)%n)*7+(np.floor(uy).astype(int)%n)*3; tilt=np.random.default_rng(6).random(64)[pi]
    d1,d2,i1=voro(6,61,w1*1.8,w2*1.8); crack=(1-st(d2-d1,0,.035))*st(spec(1.5),.42,.55); brk=st(spec(1.7),.54,.62); p1,_,ip=voro(40,62,w1*.2,w2*.2); rub=np.sqrt(np.clip(1-(p1/(.35+.3*ip))**2,0,1)); s1,_,is_=voro(90,63); grit=np.where(is_>.75,np.clip(1-(s1/.4)**2,0,1),0); ash=st(blur(big,6),.5,.66)
    slab=.55+.07*tilt+.1*(f-.5)-.2*joint-.2*crack; peb=.26+.22*rub*(.4+ip*.6)+.15*(f-.5); h=np.clip((slab*(1-brk)+peb*brk)*(1-ash*.55)+ash*.55*(.5+.25*(f-.5))+.03*grit,0,1)
    cs=(.5+.14*tilt+.3*(f-.5)+.1*(g-.5)-.3*np.maximum(joint,crack))[...,None]*V(1.,.98,.94); cs=mixc(cs,(.34+.2*(g-.5))[...,None]*V(1.05,.78,.55),st(spec(1.5),.6,.75)*.5); cp=(.24+.36*ip*rub+.1*(g-.5))[...,None]*V(1.,.94,.86); c=mixc(cs,cp,brk); c=mixc(c,(.38+.25*(f-.5))[...,None]*V(.95,.97,1.),ash*.75); out('g_ruin',h,c*shade(h)+.06,26)
    q1,q2,iq=voro(9,64,w1*.8,w2*.8); lay=Y*6; fr=lay%1; bx=(X*5+np.floor(lay)*.5)%1; mort=1-st(np.minimum(np.minimum(fr,1-fr),np.minimum(bx,1-bx)*1.2),.01,.05); r=spec(1.2); br=st(spec(1.6),.48,.6)
    h=np.clip(.55-.2*mort*(1-br)+.28*(r-.5)+br*(.22*iq-.28*(1-st(q2-q1,0,.09))),0,1); t=.44+.4*(r-.5)-.16*mort*(1-br)+br*(.14*iq-.12); out('r_ruin',h,t[...,None]*V(1.,.96,.9)*shade(h,10)+.05,22)
else:
    # Windgepresster Schnee, darunter blankes blaues Eis mit Rissen
    d1,d2,i1=voro(5,71,w1*1.4,w2*1.4); e1,e2,_=voro(12,72,w2,w1); cr=np.maximum(np.exp(-((d2-d1)/.02)**2),.6*np.exp(-((e2-e1)/.02)**2)); ice=st(blur(big,5),.56,.5); u=(X*4+Y*9+(spec(1.7)-.5)*2.6); sas=.5+.5*np.sin(u*2*np.pi); sas=sas**1.6; dr=spec(1.6); sp=np.random.default_rng(9).random((N,N))
    snow=.55+.12*sas*st(dr,.3,.6)+.3*(blur(f,3)-.5)+.02*g; h=np.clip(snow*(1-ice)+ice*(.3+.05*i1-.07*cr+.03*(f-.5)),0,1)
    cs=(.8+.16*(blur(f,4)-.5)+.06*sas)[...,None]*V(.93,.97,1.0); ci=(.3+.12*i1+.2*(f-.5))[...,None]*V(.42,.78,1.0); ci=mixc(ci,np.ones((N,N,1))*V(.8,.93,1.),cr*.75); c=mixc(cs,ci,ice); out('g_ice',h,c*shade(h,8,1.6,.55,1.1)+.03,22)
    q1,q2,iq=voro(6,73,w1*.9,w2*2); a1,a2,ia=voro(14,74,w1*.6,w2*1.4); r=spec(1.25); ed=1-st(q2-q1,0,.06); h=np.clip(.35+.35*iq+.14*ia+.22*(r-.5)-.18*ed,0,1); c=(.36+.3*iq+.16*ia+.25*(r-.5))[...,None]*V(.55,.84,1.0); c=mixc(c,np.ones((N,N,1))*V(.86,.95,1.),np.maximum(ed*.5,st(r,.6,.78)*.6)); out('r_ice',h,c*shade(h,9,2.)+.04,26)
print(W,'ok')
