/* Kh'tar in der Luft: Libelle (Flieger) und Leuchtkaefer (Heiler). */
import{clip}from'./actor.js';import{kk,shot}from'./melee.js';
const PI=Math.PI,S=Math.sin,C=Math.cos,zz=a=>[0,0,a],cl=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},SD=[['R',1],['L',-1]];
/* ---- Libelle: Vorder- und Hinterfluegel schlagen gegengleich, der Schwanz steuert ---- */
export function libClips(M){
 const wings=(p,w,A=.55,f=0)=>{for(const[n,s]of SD){p['wingA'+n]=[-s*(A*S(w)+.16),s*(.12*C(w)+f),0];p['wingC'+n]=[-s*A*.55*S(w-.9),0,.16*C(w)];p['wingB'+n]=[-s*(A*S(w+2.4)+.1),s*(.12*C(w+2.4)+f*.6),0];p['wingD'+n]=[-s*A*.55*S(w+1.5),0,.16*C(w+2.4)]}},
  legs=(p,w,k=0)=>{for(const[n,s]of SD){const q=.12*S(w+(s>0?0:.9));p['armU'+n]=[.15*k*s,0,-.25-.5*k+q];p['armL'+n]=[0,0,-.3-.4*k-q];p['thigh'+n]=[.2*k*s,0,-.1+.2*k+q];p['shin'+n]=[0,0,-.3-q];p['thighB'+n]=[.2*k*s,0,-.45+.6*k-q];p['shinB'+n]=[0,0,-.3+q]}},
  tail=(p,z,y=0,w=0,a=0)=>{for(let i=0;i<5;i++)p['tail'+(i+1)]=[0,y*.3+a*S(w-i*.7),z*(i<1?.6:1)+a*.6*S(w*2-i*.7)]};
 const fly=(name,dur,lean,beats)=>clip(M,name,dur,beats*10,u=>{const w=u*2*PI,p={pos:[0,.09*S(w*2),.12*S(w)],hips:[.12*S(w),.07*C(w),-lean+.03*S(w*2)],chest:zz(.02*S(w*2)),neck:zz(lean*.4),head:[0,-.12*S(w),lean*.5],jaw:zz(-.15-.2*Math.max(0,S(w*3)))};tail(p,.04+lean*.15,0,w,.09);wings(p,w*beats);legs(p,w,lean*.8);return p});
 const out=[fly('run',.62,.3,5),fly('idle',1.5,.02,11),
 /* Schwanz schnappt unter dem Leib nach vorn und spritzt Saeure */
 clip(M,'attackS',1,90,u=>{const w=u*2*PI,b=shot(u),p={pos:[b(0,.1,-.3,.12),b(0,.35,.15,.5)+.06*S(w*2),0],hips:[.05*S(w),0,b(.12,.42,.24,.62)],chest:zz(b(0,.05,.0,.1)),neck:zz(b(0,-.15,-.05,-.2)),head:zz(b(0,-.25,-.1,-.35)),jaw:zz(b(-.1,-.5,-.2,-.7))};tail(p,b(.3,.62,.5,.24),0,w,.03);wings(p,w*8,.6);legs(p,w,b(.3,.7,.4,1));return p})];
 const die=(n,r,y)=>clip(M,n,1.2,36,u=>{const c=sm(u*2),j=S(u*46)*Math.max(0,1-u*1.25),p={pos:[0,-.2*c,0],hips:[r*c,y*sm(u*1.4),-.5*S(u*PI)],chest:zz(-.15*c),neck:zz(-.4*c+j*.2),head:[j*.4,0,-.4*c],jaw:zz(-.8*c)};tail(p,.5*c,.3*Math.sign(r)*c,u*12,.18*(1-c)+.03);for(const[m,s]of SD){p['wingA'+m]=[-s*(j*.9-.12*c),s*.6*c,0];p['wingC'+m]=[s*j*.6,0,0];p['wingB'+m]=[-s*(-j*.8-.12*c),s*.35*c,0];p['wingD'+m]=[-s*j*.6,0,0]}legs(p,0,1.3*c);return p});
 out.push(die('die0',.5,2),die('die1',2.8,-2.6),die('die2',-.8,4));return out}
/* ---- Leuchtkaefer: die Laterne schwingt schwer nach, Naehrfaeden wehen; beim Heilen pumpt sie ---- */
export function gloClips(M){
 const T=[2,3,4,5],base=(p,w,o)=>{const{sw=.1,f=.12,op=.2,bk=0,bt=9,re=0}=o;p.pos??=[0,.16*S(w),0];p.hips??=zz(.03*S(w));p.chest??=[.03*S(w),0,.04*S(w+.5)];p.neck??=zz(0);p.head??=[0,.12*S(w),.05*S(w*2)];p.jaw??=zz(-.1-.15*Math.max(0,S(w*2)));p.tail1??=[sw*S(w-.8),0,bk+sw*.8*C(w-.6)];p.tail2??=[sw*.7*S(w-1.4),0,bk*.5+sw*.6*C(w-1.3)];
  for(const[n,s]of SD){p['wa'+n]=[-s*(op+.06*S(w*2)),0,-.1*op];p['wingA'+n]=[-s*(.5*S(w*bt)+.1),s*.1*C(w*bt),0];p['ten'+n]=[s*.12*S(w+s),0,.12*S(w+.6*s)];p['tex'+n]=[s*.18*S(w+s-.7),0,.18*S(w-.7)];const q=.12*S(w+s);p['armU'+n]=[s*.4*re,0,q+.7*re];p['armL'+n]=[0,0,-.2-q+.3*re];p['thigh'+n]=[0,0,-q-.2];p['shin'+n]=[0,0,-.2+q];
   T.forEach((k,i)=>{const h=w-i*1.3-(s>0?0:.8);p['tex'+k+n]=[f*S(h)-s*.5*re,0,f*C(h)+bk*.8+.9*re*(i%2?.6:1)];p['tey'+k+n]=[f*1.7*S(h-.9),0,f*1.7*C(h-.9)+bk*.9+.5*re]})}return p};
 const out=[clip(M,'run',1.5,96,u=>{const w=u*2*PI;return base({hips:[.05*S(w),0,-.16],tail1:[.1*S(w-.8),0,-.3+.08*C(w*2-.6)],tail2:[.08*S(w-1.4),0,-.2+.07*C(w*2-1.3)]},w,{bk:-.45,f:.14,op:.35,bt:11})}),
 clip(M,'idle',2.4,140,u=>base({},u*2*PI,{bt:16})),
 clip(M,'heal',1.1,80,u=>{const w=u*2*PI,q=Math.pow(Math.max(0,S(w)),2),p=base({pos:[.1*q,.14*S(w),0],hips:zz(.22+.08*q),chest:zz(.08*q),head:zz(-.25+.1*q),jaw:zz(-.35-.2*q),tail1:[.03*S(w),0,.42+.22*q],tail2:[0,0,.25+.2*q]},w,{f:.16,op:.75+.2*q,bt:8,re:.8+.2*q});return p})];
 const die=(n,r,y)=>clip(M,n,1.3,40,u=>{const c=sm(u*1.8),j=S(u*40)*Math.max(0,1-u*1.3);return base({pos:[0,-.5*c,0],hips:[r*c,y*u,-.4*c+j*.2],head:[j*.4,0,-.5*c],jaw:zz(-.6*c),tail1:[-r*.35*c,0,.5*c+j*.3],tail2:[-r*.2*c,0,.3*c-j*.2]},u*5,{f:.3*(1-c)+.05,op:.4+.8*(1-c),bt:4*(1-c),re:.3*c})});
 out.push(die('die0',.8,1.2),die('die1',-1.2,-1.6),die('die2',1.5,2.4));return out}
export const BLK3={lib:{attackS:{b:['tail5'],c:'#b4ff2c',ac:1}},glo:null};
