/* Arachnae-Sondertruppen: Skorpion-Mech (Bewegung vom Riesenskorpion, straffer), Reparatur-Krabbler, Flug-Spinnendrohne und Brutmutter auf Stelzen. */
import{clip}from'./actor.js';import{spider}from'./kt.js';import{skoClips}from'./kt2.js';import{arClips}from'./ar.js';import{kk,blow,shot,HIT,W0}from'./melee.js';
const PI=Math.PI,S=Math.sin,C=Math.cos,zz=a=>[0,0,a],lp=(a,b,t)=>a+(b-a)*t,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},SD=[['R',1],['L',-1]];
const tick=(u,a,w=.03)=>{const d=Math.abs(((u-a+1.5)%1)-.5)/w;return d>=1?0:(1-d*d)*(1-d*d)};
/* Maschine statt Tier: gleiche Bahnen, um ein Viertel schneller */
export const mechClips=M=>skoClips(M).map(c=>{if(/die/.test(c.name))return c;for(const t of c.tracks)t.scale(.76);c.resetDuration();return c});
export const kraClips=M=>arClips(M,'m');
/* ---- Flug-Spinnendrohne: vier Mantelschrauben, Greifbeine baumeln ---- */
export function droClips(M){
 const rot=(p,w,n)=>{for(const[m,s]of SD)for(const i of[0,1])p['ro'+i+m]=[0,(i?-1:1)*s*w*n,0]},
  arms=(p,z,x=0)=>{for(const[m,s]of SD)for(const i of[0,1])p['arm'+i+m]=[s*x,0,z*(i?1:.8)]},
  legs=(p,w,k=0,sp=0)=>{for(const[m,s]of SD)for(let i=0;i<4;i++){const q=.1*S(w-i*.8-(s>0?0:.6)),a=[30,68,112,150][i]*PI/180;p['th'+i+m]=[-s*S(a)*(sp+q*.5),0,C(a)*(sp+q*.5)-k*.35];p['sh'+i+m]=[-s*S(a)*(sp*.8+q),0,C(a)*(sp*.8+q)-k*.5]}},
  base=(p,w)=>{p.pos??=[0,.08*S(w),0];p.hips??=zz(0);p.chest??=zz(0);p.head??=[0,.1*S(w),0];p.jaw??=zz(.12*S(w*3));p.tail1??=[0,.08*S(w-.8),.07*S(w-.6)];p.gun??=[0,.1*S(w),0];return p};
 const out=[clip(M,'run',.9,60,u=>{const w=u*2*PI,p=base({pos:[0,.06*S(w*2),.09*S(w)],hips:[.13*S(w),.06*C(w),-.26+.03*S(w*2)],head:[0,-.1*S(w),.16],tail1:[0,.1*S(w-.8),.12+.05*S(w*2)]},w);rot(p,w,5);arms(p,-.14+.03*S(w*2));legs(p,w,1);return p}),
 clip(M,'idle',2.6,48,u=>{const w=u*2*PI,a=tick(u,.3,.09),b=tick(u,.72,.09),p=base({pos:[.05*S(w),.12*S(w*2),.08*C(w)],hips:[.05*S(w)+.12*a-.12*b,.22*a-.25*b,.03*S(w*2)],head:[0,.3*a-.3*b,.05*S(w)],jaw:zz(.1*S(w*4))},w);rot(p,w,13);arms(p,.03*S(w*2));legs(p,w,0,.1+.25*tick(u,.5,.12));return p}),
 /* Zielt mit der Nase, die Bauchkanone stoesst den ganzen Leib zurueck, die Schrauben fangen ihn ab */
 clip(M,'attackS',.8,60,u=>{const w=u*2*PI,b=shot(u),p=base({pos:[b(0,.12,-.28,.0),b(0,.1,.16,.04),0],hips:[.03*S(w),0,b(-.02,-.16,.16,-.08)],chest:zz(b(0,-.05,.07)),head:zz(b(0,-.1,.12)),gun:zz(b(0,0,.35,.05)),tail1:zz(b(.05,.2,-.18,.1)),jaw:zz(b(0,-.35,.1))},w);rot(p,w,4);arms(p,b(0,-.1,.2));legs(p,w,0,b(.1,.35,.0,.2));return p})];
 const die=(n,r,y)=>clip(M,n,1.25,48,u=>{const c=sm(u*1.8),j=S(u*52)*Math.max(0,1-u*1.1),p=base({pos:[.1*S(u*26)*(1-u),-.25*c,.12*C(u*22)*(1-u)],hips:[r*c+.15*j,y*sm(u*1.2),-.35*S(u*PI)],chest:[j*.2,0,0],head:[j*.5,j*.3,-.3*c],jaw:zz(-.5*c),tail1:[r*.2*c,j*.4,-.4*c]},0);rot(p,0,0);p.ro0R=[0,u*26,0];p.ro1L=[0,-9*sm(u*1.5),0];p.ro0L=[0,-14*sm(u),0];for(const[m,s]of SD)for(const i of[0,1])p['arm'+i+m]=[s*(.25*c+.2*j*(i?1:-1)),0,(i?.3:-.25)*c];legs(p,u*30,0,-.6*c);return p});
 out.push(die('die0',.9,7),die('die1',2.7,-8),die('die2',-1.1,11));return out}
/* ---- Brutmutter: acht Stelzen, der Leib haengt wie eine Burg dazwischen ---- */
export function motClips(M){const LG=['','2','3'].reduce((a,q)=>a.concat(['R','L'].map(n=>['thigh'+n+q,'shin'+n+q,'foot'+n+q])),['R','L'].map(n=>['armU'+n,'armL'+n,'hand'+n])),K=spider(M,LG),PH=[0,.5,.55,.05,.1,.6,.65,.15],SN=i=>i%2?-1:1,out=[];
 const base=(p,w,f=.1)=>{p.pos??=[0,0,0];p.hips??=[0,0,0];p.chest??=[0,0,0];p.head??=[0,.06*S(w),.03*S(w*2)];p.jaw??=zz(0);p.chR=[0,-f*.6,f*.5];p.chL=[0,f*.6,f*.5];p.tail1??=[0,.05*S(w-.6),.035*S(w-.4)];p.tail2??=[.03*S(w*2-1.4),.06*S(w-1.3),.045*S(w-1.2)];p.tuR??=[0,.12*S(w),0];p.tuL??=[0,-.12*S(w+1),0];return p},rest=(p,a=0,f)=>{for(let i=a;i<8;i++){const q=f?f(i):[0,0,0];K.put(p,i,q[0],q[1],SN(i)*(q[2]||0))}};
 const A=.85,st=.6;out.push(clip(M,'run',1,48,u=>{const w=u*2*PI,p=base({pos:[.06*S(w*2),.09*S(w*2+.5),.14*S(w)],hips:[.05*S(w),.05*C(w),.025*S(w*2)],head:[-.04*S(w),.07*C(w),.04*S(w*2-.6)],tail1:[-.04*S(w-.4),.07*S(w-.6),.05*S(w*2-.6)],tail2:[0,.09*S(w-1.3),.07*S(w*2-1.4)]},w);
  for(let i=0;i<8;i++){const f=((u+PH[i])%1+1)%1;let x,y=0;if(f<st)x=lp(A,-A,f/st);else{const s=(f-st)/(1-st);x=lp(-A,A,sm(s));y=1.05*S(PI*Math.pow(s,.8))}K.put(p,i,x,y,SN(i)*(.05+.05*y))}return p}),
 /* wiegt sich, tastet mit einer Stelze, die Brut im Leib rumort */
 clip(M,'idle',5,24,u=>{const w=u*2*PI,a=tick(u,.24,.08),b=tick(u,.7,.08),q=tick(u,.48,.02)+tick(u,.52,.02),p=base({pos:[.05*S(w),.09*S(w*2),.07*C(w)],hips:[.015*S(w),.03*S(w),.012*S(w*2)],head:[0,.2*a-.22*b,.04*S(w*2)],tail2:[.08*q,.07*S(w-1.2),.05*S(w*2-1)+.09*q],tuR:[0,.5*a-.2*b,0],tuL:[0,-.3*a+.5*b,0]},w,.1+.6*tick(u,.4,.05));rest(p,0,i=>i<2?[.35*(i?b:a),1.1*(i?b:a),0]:[0,.18*tick(u,.12*i+.03,.025),0]);return p}));
 const pl=(u,x)=>kk([[0,0],[W0-.04,0],[HIT,x,'i'],[.78,x],[.96,0],[1,0]],u),hop=(u,a,b,h)=>u>a&&u<b?h*S((u-a)/(b-a)*PI):0,sh=(u,n)=>u>HIT+.02&&u<.88?S((u-HIT)/(.86-HIT)*PI*n)*Math.pow(1-(u-HIT-.02)/(.88-HIT-.02),.5):0;
 const fore=(p,i,u,up,to,dl=0)=>{const t=u-dl,g=(a,b)=>kk([[0,0],[.32,a,'o'],[W0,a*1.05],[HIT,b,'i'],[.68,b],[.93,0],[1,0]],t);K.put(p,i,g(up[0],to[0]),kk([[0,0],[.32,up[1],'o'],[W0,up[1]*1.06],[HIT,to[1],'i'],[.68,to[1]],[.8,.7],[.93,0],[1,0]],t),SN(i)*g(up[2],to[2]))};
 /* 1 Spiesst auf: baeumt sich auf den hinteren Stelzen auf, beide Vorderstelzen stechen aus grosser Hoehe zu */
 out.push(clip(M,'attack',1.7,48,u=>{const w=u*2*PI,b=blow(u),q=sh(u,5),p=base({pos:[b(0,-.75,1.0,1.1),b(0,.5,-.5,-.62),q*.05],hips:[q*.03,0,b(0,.34,-.2,-.24)],chest:zz(b(0,.06,-.05)),head:zz(b(0,-.2,.12)),tail1:[0,-q*.08,b(0,-.28,.26,.32)],tail2:zz(b(0,-.2,.25,.34)),tuR:[0,b(0,.4,-.1),0],tuL:[0,b(0,-.4,.1),0]},w,b(.1,.9,.2));fore(p,0,u,[-.3,5.0,-.5],[.9,-.1,-1.5]);fore(p,1,u,[-.3,4.6,-.5],[.7,-.1,-1.4],.03);const f=pl(u,.6);for(let i=2;i<8;i++)K.put(p,i,i<4?f:f*.35,i<4?hop(u,.36,HIT,.6):0,0);return p}));
 /* 2 Laesst den ganzen Burgleib herabstuerzen und zermalmt mit den Giftzangen, dann reisst sie hoch */
 out.push(clip(M,'attack2',1.55,48,u=>{const w=u*2*PI,b=blow(u),q=sh(u,6),op=kk([[0,.1],[.3,1.1,'o'],[.48,1.25],[HIT+.01,-.45,'i'],[.84,-.35],[1,.1]],u),p=base({pos:[b(0,-.35,.95,1.0),kk([[0,0],[.32,.55,'o'],[W0,.6],[HIT,-1.55,'i'],[.64,-1.25],[.76,-1.35],[1,0]],u),q*.12],hips:[q*.07,q*.08,b(0,.1,-.3,-.18)],chest:[0,q*.05,0],head:[q*.15,q*.18,b(0,.28,-.32,.1)],tail1:zz(b(0,-.12,.42,.3)),tail2:zz(b(0,-.15,.4,.2))},w,op);const f=pl(u,.35);rest(p,0,i=>[i<4?f:f*.4,i<2?hop(u,.38,HIT,.5):0,b(0,-.1,.4,.45)*(i<6?1:.7)]);return p}));
 /* Fernkampf: beide Zwillingsgeschuetze feuern, der Leib federt in den Stelzen */
 out.push(clip(M,'attackS',1.1,44,u=>{const w=u*2*PI,b=shot(u),p=base({pos:[b(0,.12,-.3,-.05),b(0,-.1,.12,.04),0],hips:zz(b(0,-.03,.07,-.01)),chest:zz(b(0,-.02,.04)),head:zz(b(0,-.06,.08)),tail1:zz(b(0,.08,-.12,.1)),tail2:zz(b(0,.1,-.16,.12)),tuR:zz(b(0,-.04,.2,.02)),tuL:zz(b(0,-.04,.2,.02))},w,b(.1,.4,.15));rest(p);return p}));
 /* Tod: die Stelzen knicken nacheinander weg, die Burg kracht zu Boden, die Beine schlagen ueber ihr zusammen */
 const die=(n,d,rx,ry,rz)=>clip(M,n,d,40,u=>{const c=kk([[0,0],[.12,-.06],[.3,.25],[.36,.2],[.56,1,'i'],[.62,.93],[.69,1],[1,1]],u),j=S(u*54)*Math.max(0,1-u*1.1)*.12+(u>.75?tick(u,.84,.03)*.12:0),p=base({pos:[.25*c,-2.35*c,.3*Math.sign(rx)*c],hips:[rx*c+j*.4,ry*c,rz*c],chest:[j*.4,0,0],head:[j,j*.6,-.25*c],tail1:[0,j*.4,.3*c],tail2:[0,-j*.5,.35*c],tuR:[.3*c,j*2,-.4*c],tuL:[-.35*c,-j*2,-.3*c]},0,.8*c);for(let i=0;i<8;i++){const k=sm((u-.1-.035*((i*3)%8))/.42);K.put(p,i,[1,1,.35,.35,-.35,-.35,-1,-1][i]*.75*k+j,.9*S(k*PI)+j*(1-k)*2,SN(i)*.9*k)}return p});
 out.push(die('die0',2.3,.16,.1,-.1),die('die1',2.5,-.2,-.2,.08),die('die2',2.1,.1,.3,-.2));return out}
const P='#c060ff';
export const BLKA2={sko:{attack:{b:['tail6'],k:'sting',c:P,p:.06,st:.09,s:1},attack2:{b:['handR','handL'],k:'slash',c:P,p:.06,st:.08,s:.9},attackS:{b:['tail6'],c:P,ac:1}},
 dro:{attackS:{b:['gun'],c:P,ac:1}},
 mot:{attack:{b:['handR','handL'],k:'crush',c:P,p:.2,st:.12,s:2},attack2:{b:['chR','chL'],k:'slam',c:'#ffb070',p:.3,st:.13,s:2.3},attackS:{b:['tuR','tuL'],c:P,ac:1}}};
