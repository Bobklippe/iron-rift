/* Nahkampf der neuen Modelle: der ganze Koerper geht in den Schlag (Ausholen, Wucht, Nachschwingen),
   dazu Klingenspur, Einschlag, kurzes Haengenbleiben und Rueckstoss beim Opfer. Reine Darstellung, die Spielwerte bleiben unberuehrt. */
import*as THREE from'three';import{clip,rig,quad,Actor}from'./actor.js';
const V=THREE.Vector3,PI=Math.PI,S=Math.sin,Co=Math.cos,lp=(a,b,t)=>a+(b-a)*t,zz=a=>[0,0,a],R=(a,b)=>a+Math.random()*(b-a);
/* Stuetzstellen mit Tempo: 'i' beschleunigt bis zum Anschlag, 'o' bremst aus, sonst weich */
const EZ={i:f=>Math.pow(f,2.4),o:f=>1-Math.pow(1-f,2.4)},sm=f=>f*f*(3-2*f);
export const kk=(ks,t)=>{if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const f=(t-ks[i-1][0])/(ks[i][0]-ks[i-1][0]);return lp(ks[i-1][1],ks[i][1],(EZ[ks[i][2]]||sm)(f))}return ks[ks.length-1][1]};
/* Schlagkurve: Ruhe, Ausholen, Treffer, Nachschwingen. Treffer immer bei HIT */
export const HIT=.52,W0=.43;
export const blow=u=>(r,w,h,o=h)=>kk([[0,r],[.34,w,'o'],[W0,w+(w-r)*.06],[HIT,h,'i'],[.61,o,'o'],[.72,lp(o,r,.12)],[1,r]],u);
/* Standbein drueckt, Schrittbein stampft im Moment des Treffers auf */
const legs=(p,K,T)=>{const y0=-(K.hipY-K.ank),h=p.hips;for(const n of['R','L']){const t=T[n],r=K.leg(t[0]-p.pos[0],y0-p.pos[1]+t[1],t[2]||0);p['thigh'+n]=[(t[3]||0)-h[0],-h[1],r[0]-h[2]];p['shin'+n]=zz(r[1]);p['foot'+n]=zz(r[2])}};
const step=(u,a,w,b,lift)=>[kk([[0,a],[.16,a],[.38,w],[HIT-.01,b,'i'],[.74,b],[.94,a],[1,a]],u),kk([[0,0],[.16,0],[.36,lift,'o'],[W0,lift],[HIT-.01,0,'i'],[.74,0],[.84,lift*.3],[.94,0],[1,0]],u)];
/* Cyborg-Drohne: 1 Hieb ueber Kopf mit dem ganzen Oberkoerper, 2 Rueckhand aus der Drehung */
export function droneStrikes(M){const K=rig(M);
 const a=clip(M,'attack',1.05,40,u=>{const b=blow(u),y=b(.1,.55,-.5,-.62),st=step(u,.3,.05,.82,.42),p={pos:[b(.05,-.3,.6,.68),b(-.18,-.08,-.4,-.46),0],hips:[0,y*.6,b(-.1,.14,-.3,-.34)],spine:[0,y*.6,b(-.1,.24,-.32,-.4)],chest:[0,y*.8,b(-.1,.3,-.42,-.55)],head:[0,-y*1.3,b(.25,-.3,.75,.85)]};
  p.armUL=[b(.3,.3,-.1,-.45),0,b(.4,2.8,.75,.1)];p.armLL=zz(b(1,1.75,.1,.25));p.armUR=[b(-.2,-.5,-.55),0,b(.3,1,-.95,-1.1)];p.armLR=zz(b(.9,.6,.9));legs(p,K,{R:[-.34,0,b(-.15,-.05,-.75)],L:[...st,0]});return p});
 const c=clip(M,'attack2',.95,40,u=>{const b=blow(u),y=b(.1,-.8,.75,.95),st=step(u,-.3,-.1,.6,.3),p={pos:[b(.05,-.18,.48,.52),b(-.18,-.38,-.3,-.34),b(0,.1,-.12)],hips:[b(0,.12,-.1),y*.65,b(-.1,-.2,-.12)],spine:[0,y*.6,b(-.1,-.25,-.1)],chest:[b(0,-.15,.2),y*.8,b(-.1,-.25,-.05)],head:[0,-y*1.4,b(.25,.5,.2)]};
  p.armUL=[b(.3,-.95,1.25,1.5),0,b(.4,1.1,1.25,1)];p.armLL=zz(b(1,1.9,.08,.2));p.armUR=[b(-.2,-.2,-1),0,b(.3,.8,-.5)];p.armLR=zz(.9);legs(p,K,{L:[.3,0,0],R:[...st,0]});return p});
 return[a,c]}
/* Vael-Jaeger: 1 Sprungbiss mit Losreissen, 2 aufbaeumen und mit beiden Pranken reissen */
export function hunterStrikes(M){const B={};for(const[b,p,q]of M.bones)B[b]=q;const mk=quad(B),fR=mk('armUR','armLR','handR',-1),fL=mk('armUL','armLL','handL',-1),hR=mk('thighR','shinR','footR',1),hL=mk('thighL','shinL','footL',1);
 const front=(p,f,n,k,w)=>{const q={};f(q,...w);for(const b of['armU','armL','hand']){const i=q[b+n],j=k.a[['armU','armL','hand'].indexOf(b)];p[b+n]=[lp(i[0],j[0],k.k),lp(i[1],j[1],k.k),lp(i[2],j[2],k.k)]}};
 const a=clip(M,'attack',1,40,u=>{const b=blow(u),l=kk([[0,0],[.3,-.5,'o'],[W0,-.55],[HIT,.75,'i'],[.6,.85,'o'],[.8,.35],[1,0]],u),y=kk([[0,-.08],[.3,-.42,'o'],[W0,-.44],[.48,.3,'i'],[HIT+.03,.1],[.62,-.22],[.8,-.2],[1,-.08]],u),pit=b(0,-.12,.3,.05),sh=u>.56&&u<.86?S((u-.56)/.3*PI*5)*Math.pow(1-(u-.56)/.3,.6):0,p={pos:[l,y,sh*.08],hips:[sh*.14,sh*.12,pit],spine:[0,-sh*.1,b(0,-.15,.12)],chest:[sh*.2,sh*.22,b(0,.12,.08,-.12)],neck:[sh*.25,sh*.55,b(.1,.7,-.5,-.4)],head:[sh*.7,sh*.3,b(0,.35,-.15,-.3)],jaw:zz(kk([[0,-.1],[.3,-.9,'o'],[.5,-1],[HIT+.01,.08,'i'],[.86,.05],[1,-.1]],u)),tail1:[0,-sh*.4,b(.1,.5,-.5)],tail2:[0,-sh*.5,b(0,.5,-.4,.3)],tail3:[0,-sh*.6,b(.1,.5,-.5,.6)]};
  hR(p,-l-.12,-y,pit);hL(p,-l+.12,-y,pit);const r=kk([[0,0],[W0-.03,0],[.49,1,'o'],[.6,.8],[.74,0],[1,0]],u),cp=p.hips[2]+p.spine[2]+p.chest[2];front(p,fR,'R',{k:r,a:[[-.2,0,1.5],[0,0,-.3],[0,0,.7]]},[.1-l*.8,-y,cp]);front(p,fL,'L',{k:r,a:[[.2,0,1.2],[0,0,-.1],[0,0,.7]]},[-.06-l*.8,-y,cp]);return p});
 const c=clip(M,'attack2',1.1,40,u=>{const up=kk([[0,0],[.36,1,'o'],[W0,1.05],[HIT,.25,'i'],[.6,.05],[1,0]],u),l=kk([[0,0],[.36,-.2,'o'],[HIT,.6,'i'],[.65,.6],[1,0]],u),y=-.08+up*.12-(u>HIT&&u<.8?.14:0),pit=up*.85-(1-up)*.02,tw=kk([[0,0],[.36,.35],[.46,.5],[HIT,-.4,'i'],[.62,-.5],[1,0]],u),p={pos:[l,y,0],hips:[0,tw*.3,pit],spine:[0,tw*.3,up*.18],chest:[tw*.4,tw*.4,up*.2-.08],neck:[0,-tw*.6,-up*.6+.1],head:[tw*.3,-tw*.3,-up*.35],jaw:zz(-.15-.7*up),tail1:zz(-up*.7),tail2:zz(-up*.4),tail3:zz(up*.6)};
  hR(p,-l-.1,-y,pit);hL(p,-l+.1,-y,pit);const cp=p.hips[2]+p.spine[2]+p.chest[2],k=kk([[0,0],[.3,1,'o'],[.5,1],[.66,0],[1,0]],u),b=blow(u);front(p,fR,'R',{k,a:[[-.55,0,b(.4,1.7,.1,-.3)],zz(b(-.4,.7,-.6)),zz(b(0,-.6,.9))]},[.35-l*.7,-y,cp]);front(p,fL,'L',{k,a:[[.55,0,b(.4,1.5,.5,-.1)],zz(b(-.4,.6,-.4)),zz(b(0,-.6,.9))]},[.15-l*.7,-y,cp]);return p});
 return[a,c]}
/* Brecher: 1 beide Rammarme ueber Kopf, der ganze Rumpf faellt hinterher, 2 weiter Haken aus der Huefte */
export function brecherStrikes(M){const K=rig(M);
 const a=clip(M,'attack',1.4,36,u=>{const b=blow(u),st=step(u,.26,.1,.62,.34),p={pos:[b(0,-.32,.42,.48),b(-.14,-.06,-.46,-.52),0],hips:[0,0,b(0,.16,-.3,-.36)],spine:zz(b(0,.18,-.22,-.28)),chest:zz(b(0,.3,-.36,-.46)),head:zz(b(0,-.35,.6,.7))};
  p.armUR=[b(-.08,-.22,-.02),0,b(.12,2.3,1.2,1.42)];p.armUL=[b(.08,.22,.02),0,b(.12,2.25,1.2,1.42)];p.armLR=p.armLL=zz(b(-.1,.6,-.92,-.9));legs(p,K,{R:[-.28,0,b(0,0,-.5)],L:[...st,0]});return p});
 const c=clip(M,'attack2',1.25,36,u=>{const b=blow(u),y=b(0,-.85,.7,.9),st=step(u,-.24,-.34,.5,.28),p={pos:[b(0,-.2,.38,.42),b(-.14,-.34,-.24,-.28),b(0,.16,-.14)],hips:[b(0,.12,-.12),y*.5,b(0,-.08,-.12)],spine:[0,y*.45,b(0,-.1,-.05)],chest:[b(0,.12,-.18),y*.7,b(0,-.12,-.1)],head:[0,-y*1.1,b(0,.2,.15)]};
  p.armUR=[b(-.06,-.85,-.55,-.1),0,b(.12,-.75,1,1.25)];p.armLR=zz(b(-.1,.35,-.15,.2));p.armUL=[b(.06,.1,.7),0,b(.12,.6,-.8,-.9)];p.armLL=zz(b(-.1,.4,.1));legs(p,K,{L:[.3,0,0],R:[...st,0]});return p});
 return[a,c]}
/* Schuetzen schlagen nicht zu, sie schiessen auch aus naechster Naehe. Der Schuss faellt bei u=0, danach Rueckstoss, Sammeln, Vorschnellen.
   Psi-Waechter: beide Haende ziehen Kraft an die Brust, der Koerper spannt sich und stoesst sie nach vorn */
export const shot=u=>(r,h,k,c=(r+h)/2)=>kk([[0,h],[.09,k,'o'],[.34,r],[.55,r],[.86,c,'o'],[.93,c],[1,h,'i']],u);
export function psiShots(M){return[clip(M,'attackS',1,36,u=>{const w=u*2*PI,b=shot(u),p={pos:[b(0,.22,-.1,-.2),b(.22,.14,.24,.42),0],hips:zz(b(-.02,-.16,.08,.16)),spine:zz(b(0,-.1,.08,.12)),chest:zz(b(0,-.2,.16,.24)),neck:zz(b(.05,.16,-.05,-.1)),head:zz(b(0,.2,.05,-.12)),robe:zz(b(0,.12,-.1,-.12)),robe2:zz(b(0,.18,-.2,-.22)),halo:[w,0,0],orb:[0,-w*2,0]};
  p.armUR=[b(-.35,-.12,-.3,-.75),0,b(.55,1.6,1.75,.35)];p.armUL=[b(.35,.12,.3,.75),0,b(.55,1.6,1.75,.35)];p.armLR=[b(.1,0,0,.75),0,b(1.15,.05,.5,1.75)];p.armLL=[b(-.1,0,0,-.75),0,b(1.15,.05,.5,1.75)];p.handR=p.handL=zz(b(.35,.9,.5,-.3));return p})]}
/* Brecher als Schuetze (Arena): breiter Stand, beide Armgeschuetze voraus, Rueckstoss geht durch den ganzen Rumpf */
export function brecherShots(M){const K=rig(M);return[clip(M,'attackS',1,36,u=>{const b=shot(u),p={pos:[b(.02,.06,-.2,.08),b(-.16,-.17,-.24,-.2),0],hips:zz(b(-.02,-.05,.1,-.07)),spine:zz(b(0,-.02,.08,-.04)),chest:zz(b(-.03,-.05,.14,-.09)),head:zz(b(.05,.1,-.08,.14))};
  p.armUR=[-.08,0,b(.18,.2,-.12,.26)];p.armUL=[.08,0,b(.18,.2,-.12,.26)];p.armLR=p.armLL=zz(b(-.1,-.06,.42,-.08));legs(p,K,{R:[-.42,0,0,-.08],L:[.42,0,0,.08]});return p})]}
/* Schwarmflieger: Ausholen rueckwaerts, dann Hinterleib unter dem Koerper durch und Stachel nach vorn rammen */
export function flyStrikes(M){const a=clip(M,'attack',.85,48,u=>{const w=u*2*PI,b=blow(u),p={pos:[b(0,-.55,.75,.85),b(0,.6,.15,.05),0],hips:zz(b(.05,-.4,1.05,1.2)),chest:zz(b(0,-.15,-.25)),neck:zz(b(0,.2,-.4)),head:zz(b(0,.25,-.45)),jaw:zz(b(-.15,-.6,-.7)),tail1:zz(b(.12,-.5,.75,.85)),tail2:zz(b(.16,-.55,.8,.95)),tail3:zz(b(.2,-.5,.35,.6))};
  for(const[n,s]of[['R',1],['L',-1]]){const A=.62,k=b(0,.45,-.3),f=w*6;p['wingA'+n]=[-s*(A*S(f)+.12+k),s*.1*Co(f),0];p['wingB'+n]=[-s*(A*.85*S(f-1.1)+.05+k),s*.1*Co(f-1.1),0];p['armU'+n]=[-s*b(0,.5,.1),0,b(-.35,.2,1.1)];p['armL'+n]=zz(b(-.4,-.9,.2));p['thigh'+n]=[-s*b(0,.4,.1),0,b(-.55,-.9,.9)];p['shin'+n]=zz(b(-.6,-.9,.1))}return p});return[a]}
/* Behemoth: 1 baeumt sich ganz auf und kracht mit beiden Faeusten nieder, 2 weiter Schwinger aus dem ganzen Leib */
export function juggStrikes(M){const B={};for(const[b,p,q]of M.bones)B[b]=q;const mk=quad(B),fR=mk('armUR','armLR','handR',-1),fL=mk('armUL','armLL','handL',-1),hR=mk('thighR','shinR','footR',1),hL=mk('thighL','shinL','footL',1);
 const wrap=(a,b)=>a+Math.atan2(S(b-a),Co(b-a)),mixA=(p,f,n,k,to,A)=>{const q={};f(q,...to);['armU','armL','hand'].forEach((b,i)=>{const s=q[b+n],t=A[i];p[b+n]=[lp(s[0],t[0],k),lp(s[1],t[1],k),lp(s[2],wrap(s[2],t[2]),k)]})};
 const a=clip(M,'attack',1.9,36,u=>{const b=blow(u),r=b(0,.82,-.16,-.2),y=b(-.12,.3,-.62,-.7),x=b(0,-.6,.75,.8),p={pos:[x,y,0],hips:zz(r),spine:zz(b(0,.16,-.08)),chest:zz(b(0,.24,-.14)),neck:zz(b(0,-.45,.25,.1)),head:zz(b(0,.45,-.2,-.35)),jaw:zz(kk([[0,-.1],[.3,-.8,'o'],[.5,-.75],[HIT+.02,-.02,'i'],[.62,-.4],[1,-.1]],u)),tail1:zz(b(.06,-.75,.35)),tail2:zz(b(.04,-.4,.4,.6)),tail3:zz(b(0,.5,-.5,.5))},cp=p.hips[2]+p.spine[2]+p.chest[2];
  hR(p,-x-.15,-y,r);hL(p,-x+.15,-y,r);const k=kk([[0,0],[.28,1,'o'],[.47,1],[HIT,0,'i'],[1,0]],u),g=kk([[0,0],[.3,.9],[.66,.9],[1,0]],u);for(const[n,f,s]of[['R',fR,-1],['L',fL,1]])mixA(p,f,n,k,[g-x,-y,cp],[[s*.3,0,1.75],zz(.85),zz(.4)]);return p});
 const c=clip(M,'attack2',1.7,36,u=>{const b=blow(u),r=b(0,.3,.05,0),y=b(-.12,-.25,-.3,-.36),x=b(0,-.35,.55,.62),t=b(0,-.6,.55,.7),p={pos:[x,y,b(0,.25,-.3)],hips:[b(0,.14,-.12),t*.35,r],spine:[0,t*.3,b(0,.08,-.05)],chest:[b(0,.25,-.22),t*.5,b(0,.15,-.12)],neck:[0,-t*.6,b(0,-.2,.1)],head:[b(0,-.2,.2),-t*.4,b(0,.2,-.1)],jaw:zz(b(-.1,-.5,-.85)),tail1:[0,-t*.7,.06],tail2:[0,-t*.8,.04],tail3:[0,-t*.9,0]},cp=p.hips[2]+p.spine[2]+p.chest[2];
  hR(p,-x-.1,-y,r);hL(p,-x+.1,-y,r);const k=kk([[0,0],[.24,1,'o'],[.66,1],[.86,0],[1,0]],u);mixA(p,fR,'R',k,[-x,-y,cp],[[b(-.4,-1.1,-.75,-.3),0,b(.3,-.5,1.1,1.35)],zz(b(.2,.3,-.1,.3)),zz(b(0,.2,.3))]);mixA(p,fL,'L',0,[.25-x,-y,cp],[zz(0),zz(0),zz(0)]);return p});
 return[a,c]}
/* Art des Schlags je Gegner: Knochen fuer die Spur, Wirkung, Farbe, Wucht (Kamera), Haengenbleiben in Sekunden */
export const BLOW={
 sc:{attack:{b:['armLL'],k:'slash',c:'#ff7a2a',p:0,st:.05},attack2:{b:['armLL'],k:'slash',c:'#ff7a2a',p:0,st:.05}},
 ru:{attack:{b:[],k:'bite',c:'#50e0ff',p:0,st:.07},attack2:{b:['handR','handL'],k:'slash',c:'#7af0ff',p:0,st:.05}},
 br:{attack:{b:['handR','handL'],k:'slam',c:'#ffb070',p:.16,st:.09,s:1},attack2:{b:['handR'],k:'crush',c:'#ffb070',p:.1,st:.09,s:.8},attackS:{b:['handR','handL'],c:'#ff7060'}},
 sh:{attackS:{b:['handR','handL'],c:'#c060ff',rg:1}},
 fl:{attack:{b:['tail3'],k:'sting',c:'#ffd040',p:0,st:.06}},
 ju:{attack:{b:['handR','handL'],k:'slam',c:'#ff50b0',p:.42,st:.12,s:2.2},attack2:{b:['handR'],k:'crush',c:'#ff50b0',p:.3,st:.12,s:1.7}}};
const NS=14;
export function makeMelee(c,H,W,AU){
 const mob=c.mobile,v=new V(),v2=new V(),q=new V();
 const mat=()=>new THREE.ShaderMaterial({uniforms:{p:{value:0},f:{value:1},c:{value:new THREE.Color()}},transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,toneMapped:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'varying vec2 u;uniform float p,f;uniform vec3 c;void main(){float a=smoothstep(p-.85,p,u.x)*step(u.x,p)*f,e=smoothstep(.55,1.,u.y)*smoothstep(1.,.93,u.y);a*=pow(u.y,1.6)*.55+e*.9;if(a<.004)discard;gl_FragColor=vec4((c+(c*.6+.12)*e)*a,a);}'});
 const strip=n=>{const g=new THREE.BufferGeometry(),uv=[],ix=[];for(let i=0;i<n;i++){uv.push(i/(n-1),0,i/(n-1),1);if(i){const k=i*2;ix.push(k-2,k-1,k,k-1,k+1,k)}}g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*6),3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);return g};
 /* Bogen der Waffe einmal je Modell und Schlag aus der Animation abtasten (Spur ist so auch bei wenigen Bildern rund) */
 const arcs=(D,n,B)=>{const C=D.arc||(D.arc={});if(C[n])return C[n];const a=new Actor(D.M,D.m,D.c,true),g=D.M.geo.body_lod||D.M.geo.body,P=g.attributes.position,si=g.attributes.skinIndex.array,sw=g.attributes.skinWeight.array,out=[],T=[];
  for(const bn of B.b){const bi=D.M.bones.findIndex(b=>b[0]===bn),r=D.M.bones[bi][2];let m=0,tip=new V();for(let i=0;i<P.count;i++){let w=0;for(let k=0;k<4;k++)if(si[i*4+k]===bi)w+=sw[i*4+k];if(w<.5)continue;q.set(P.getX(i)-r[0],P.getY(i)-r[1],P.getZ(i)-r[2]);if(q.lengthSq()>m){m=q.lengthSq();tip.copy(q)}}const L0=B.s?1.25:.8;if(m<.02){const pa=D.M.bones.find(b=>b[0]===D.M.bones[bi][1]);pa?tip.set(r[0]-pa[2][0],r[1]-pa[2][1],r[2]-pa[2][2]):tip.set(1,0,0);m=tip.lengthSq()}tip.multiplyScalar(Math.max(1.12,L0/Math.sqrt(m)));T.push([a.b[bn],tip,strip(NS)])}
  a.play(n,0,true);const A=a.act[n],d=A.getClip().duration;for(let i=0;i<NS;i++){A.time=lp(W0+.015,HIT+.05,i/(NS-1))*d;a.mix.update(0);a.obj.updateWorldMatrix(true,true);for(const[b,tip,s]of T){const p=s.attributes.position;b.localToWorld(v.copy(tip));b.localToWorld(v2.copy(tip).multiplyScalar(-.7));p.setXYZ(i*2,v2.x,v2.y,v2.z);p.setXYZ(i*2+1,v.x,v.y,v.z)}}
  for(const t of T)out.push({g:t[2],bn:t[0].name,tip:t[1]});return C[n]=out};
 const near=(x,y)=>{const z=Math.max(1,c.cam.z);return Math.abs(c.WX(x)-c.cam.tx)<50*z&&Math.abs(c.WZ(y)-c.cam.tz)<40*z};
 const kick=(p,x,y)=>{if(p&&c.shake){const d=Math.hypot(c.WX(x)-c.cam.tx,c.WZ(y)-c.cam.tz)/Math.max(1,c.cam.z);c.shake(p*Math.max(0,1-d/45))}};
 const flinch=t=>{const o=t&&t.obj&&t.obj.userData;if(!o)return false;const a=o.hda||o.hdt;if(!a)return false;if(a.D&&o.hda){a.hitT=.18;a.hitS=Math.random()<.5?-1:1}else a.flinch=1;return true};
 /* Einschlag: P Weltpunkt, dx/dz Schlagrichtung */
 function impact(B,P,dx,dz,t,x,y){const n=k=>Math.ceil(k*(mob?.45:1)),A=c.PSA,N=c.PSN,k=B.k,gore=c.gore()!=='wenig',liv=t&&(t.kind?!(t.kind==='hero'&&c.vehOn(t)):t.hero?!c.vehOn(t):!!(t.obj&&t.obj.userData.hda)),s=B.s||1;
  for(let i=0;i<n(k==='bite'?4:9);i++)A.add(P.x,P.y,P.z,dx*R(3,12)+R(-5,5),R(1,9),dz*R(3,12)+R(-5,5),R(.18,.45),R(.12,.28),i%3?B.c:'#fff0c0',3.2,20);
  if(liv&&gore&&k!=='psi')for(let i=0;i<n(k==='bite'?14:9);i++)N.add(P.x,P.y,P.z,dx*R(1,8)+R(-3.5,3.5),R(2,8),dz*R(1,8)+R(-3.5,3.5),R(.45,.9),R(.14,.36),Math.random()<.8?'#6a0705':'#2a0504',1.3,20);
  if(k==='slam'||k==='crush'){const g=c.V3(...c.gToW(P.x,P.z),.25,q);W.wave(k==='slam'?g:P,3.4*s,k==='slam'?'#c08a5a':B.c,.34);v2.copy(k==='slam'?g:P);v2.y+=.5;c.flash(v2,(k==='slam'?2.6:1.9)*Math.sqrt(s),'#ff9a50',.11,3);for(let i=0;i<n(k==='slam'?14:7);i++){const w=R(0,6.283),e=R(7,16);A.add(v2.x,v2.y,v2.z,Math.cos(w)*e,R(1,8),Math.sin(w)*e,R(.2,.5),R(.14,.3),i%2?'#ffb060':'#fff0c0',3.4,18)}const m=n(k==='slam'?18:8);for(let i=0;i<m;i++){const w=i/m*6.283+R(-.15,.15),e=R(5,8)*Math.sqrt(s);N.add(g.x+Math.cos(w)*s*.7,g.y,g.z+Math.sin(w)*s*.7,Math.cos(w)*e,R(.6,2.2),Math.sin(w)*e,R(.6,1.1),R(1,1.7)*Math.sqrt(s),H.dust||'#6a5444',1,.5,2.6)}
   for(let i=0;i<n(k==='slam'?12:5);i++)N.add(g.x+R(-1,1)*s,g.y,g.z+R(-1,1)*s,R(-6,6),R(6,13)*Math.sqrt(s),R(-6,6),R(.7,1.2),R(.16,.42)*Math.sqrt(s),'#2a1d16',1,26);c.scuff(x,y,Math.random()*6);AU.sfx('slam',Math.min(1.3,.55+.4*s),s>1.4?.72:1)}
  else if(k==='psi'){W.wave(P,3.2,B.c,.38);c.flash(P,2.6,B.c,.14,3);for(let i=0;i<n(12);i++)A.add(P.x,P.y,P.z,dx*R(4,16)+R(-3,3),R(-2,5),dz*R(4,16)+R(-3,3),R(.3,.6),R(.3,.6),i%2?'#c060ff':'#ff80ff',2.4,2);AU.sfx('psi',1)}
  else{c.flash(P,k==='bite'?.9:1.4,B.c,.07,3);AU.sfx(k==='bite'?'bite':'chop',1,k==='sting'?1.35:1)}
  flinch(t);kick(B.p,x,y)}
 const M={kk};
 M.fight=(a,e,t,dt)=>{const D=a.D,BL=D.bl;if(!BL){a.play('attack',.15);return dt}
  if(BL.attackS&&(BL.attackS.rg||c.arena&&e.t.rng>40&&!(e.t.mel&&t&&Math.hypot(t.x-e.x,t.y-e.y)-(t.k?t.r:t.t.r*.8)<e.t.mel)))return shoot(a,e,t,dt,BL.attackS);
  if(!/^attack/.test(a.cur)||!BL[a.cur]){a.play('attack',.14);a.lt=0}const act=a.act[a.cur],d=act.getClip().duration,B=BL[a.cur];act.timeScale=e.stun>0?.05:D.at;
  if(a.stop>0){a.stop-=dt;a.inner.position.set(R(-.03,.03),0,R(-.03,.03));if(a.stop<=0)a.inner.position.set(0,0,0);return dt*.05}
  const u=act.time/d,l=a.lt;a.lt=u;if(u<l){/* Runde zu Ende: naechste Schlagart */const o=Object.keys(BL).filter(k=>k!=='attackS');if(o.length>1){const m=o[(o.indexOf(a.cur)+1+(Math.random()<.25?1:0))%o.length];if(m!==a.cur)a.play(m,.06);a.lt=0}return dt}
  if(!e.obj.visible||e.vis===false||!near(e.x,e.y)||e.stun>0)return dt;
  if(l<W0&&u>=W0){swing(a,B,d/D.at);AU.sfx(B.s?'whb':'whs',B.s?1:.8,B.s>1.4?.75:1)}
  if(l<HIT&&u>=HIT){if(l<W0)swing(a,B,d/D.at);const w=Math.cos(e.a),z=Math.sin(e.a);let P=v;if(t){const h=k=>c.V3(t.x-w*7,t.y-z*7,k,P);h(t.kind||t.hero||t.obj?2:3);if(B.k==='slam'&&a.arcT){a.arcT.getWorldPosition(P)}else if(D.boss)h(3)}else c.V3(e.x+w*18,e.y+z*18,1.8,P);const X=t?t.x:e.x+w*18,Y=t?t.y:e.y+z*18;impact(B,P.clone(),w,z,t,X-w*6,Y-z*6);a.stop=B.st}
  return dt};
 /* Schuss: in der Arena im Takt der echten Schuesse (lf), in der Kampagne frei laufend mit sichtbarem Blitz aus beiden Haenden */
 function shoot(a,e,t,dt,B){const n='attackS',A=a.act[n];if(a.cur!==n){a.play(n,.14);A.time=.4;a.lt=.4;a.lf0=e.lf}const d=e.t.rate||1.1;A.timeScale=e.stun>0?.05:1/d;let f=false;
  if(c.arena){if(e.lf!==a.lf0){a.lf0=e.lf;A.time=0;f=true}else if(A.time>.93)A.timeScale=0}else{const u=A.time;f=u<a.lt;a.lt=u}
  if(e.vis===false||!e.obj.visible||!near(e.x,e.y))return dt;
  if(f){for(const b of B.b){a.b[b].getWorldPosition(v);c.flash(v,1.5,B.c,.1,3);if(!c.arena&&t&&c.bolt)c.bolt(v,t,B.c)}if(!c.arena&&t){c.V3(t.x,t.y,2,v);c.flash(v,1.6,B.c,.12,3);for(let i=0;i<(mob?4:9);i++)c.PSA.add(v.x,v.y,v.z,R(-5,5),R(1,7),R(-5,5),R(.2,.45),R(.14,.3),i%2?B.c:'#ff90ff',2.6,14);flinch(t)}if(B.rg)AU.sfx('psi',.7)}
  else if(B.rg&&A.time>.55&&A.time<.93&&Math.random()<dt*(mob?14:34)){a.b[B.b[Math.random()*2|0]].getWorldPosition(v);const q=[R(-1,1),R(-.6,1),R(-1,1)];c.PSA.add(v.x+q[0],v.y+q[1],v.z+q[2],-q[0]*4,-q[1]*4,-q[2]*4,.24,R(.14,.28),B.c,2.6,0)}
  return dt}
 /* Schuss unterwegs (Kampagne): abwechselnd aus beiden Armgeschuetzen */
 M.gun=(a,e,t)=>{const B=a.D.bl.attackS;a.gs=!a.gs;a.kick=1;if(!near(e.x,e.y))return;a.b[a.gs?'handR':'handL'].getWorldPosition(v);const w=Math.atan2(t.y-e.y,t.x-e.x);v.x+=Math.cos(w)*.9;v.z+=Math.sin(w)*.9;c.flash(v,2,B.c,.09,3);c.bolt(v,t,B.c);for(let i=0;i<(mob?3:7);i++){const q=w+R(-.3,.3),s=R(6,15);c.PSA.add(v.x,v.y,v.z,Math.cos(q)*s,R(-1,2),Math.sin(q)*s,R(.1,.25),R(.12,.26),i%2?B.c:'#ffd0a0',3,4)}c.V3(t.x,t.y,2,v);c.flash(v,1.4,B.c,.09,3);flinch(t);AU.sfx('gat',.8,.6)};
 function swing(a,B,d){if(!B.b.length)return;const A=arcs(a.D,a.cur,B);a.arcT=a.b[A[0].bn];if(!a.tr)a.tr=[];A.forEach((s,i)=>{let m=a.tr[i];if(!m){m=a.tr[i]=new THREE.Mesh(s.g,mat());m.frustumCulled=false;m.renderOrder=6;a.obj.add(m)}m.geometry=s.g;m.visible=true;m.material.uniforms.c.value.set(B.c).multiplyScalar(B.s?1.35:1.5);m.userData.t=0;m.userData.d=(HIT+.05-W0)*d})}
 /* Spuren laufen auch nach dem Schlag aus */
 M.tick=(a,dt)=>{if(a.tr)for(const m of a.tr)if(m.visible){const t=m.userData.t+=dt,d=m.userData.d,U=m.material.uniforms;U.p.value=Math.min(1,t/d);U.f.value=t<d?1:Math.max(0,1-(t-d)/.2);if(t>d+.2)m.visible=false}};
 M.rest=a=>{if(a.stop>0||a.inner.position.x){a.stop=0;a.inner.position.set(0,0,0)}a.lt=0};
 /* Glutspuren im Boden: gerissener Krater oder Schnitt, legt sich ans Gelaende an, glueht weiss -> orange -> dunkelrot aus */
 const NB=64,SC=[],texS=[0,1].map(k=>{const cv=document.createElement('canvas');cv.width=cv.height=256;const x=cv.getContext('2d');x.lineCap='round';x.strokeStyle=x.fillStyle='#fff';
   if(!k){const g=x.createRadialGradient(128,128,0,128,128,46);g.addColorStop(0,'rgba(255,255,255,.3)');g.addColorStop(.5,'rgba(255,255,255,.14)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,256,256);const ray=(px,py,a,l,w)=>{for(let i=0;i<l&&w>.4;i++){const nx=px+Math.cos(a)*9,ny=py+Math.sin(a)*9;x.lineWidth=w;x.beginPath();x.moveTo(px,py);x.lineTo(nx,ny);x.stroke();px=nx;py=ny;a+=R(-.5,.5);w*=.86;if(i>1&&Math.random()<.22)ray(px,py,a+R(-1.1,1.1),l-i-1,w*.75)}};for(let i=0;i<11;i++){const a=i/11*6.283+R(-.2,.2);ray(128+Math.cos(a)*14,128+Math.sin(a)*14,a,12,R(4,7.5))}}
   else{for(let i=0;i<60;i++){const t=i/59,w=Math.sin(t*Math.PI);x.lineWidth=1+15*w*w;x.globalAlpha=.25+.75*w;x.beginPath();const a=-1.25+2.5*t,b=a+.06;x.arc(20,128,196,a,b);x.stroke()}x.globalAlpha=.7;for(let i=0;i<26;i++){const a=R(-1,1);x.lineWidth=R(1,3.5);x.beginPath();x.moveTo(20+196*Math.cos(a),128+196*Math.sin(a));const r=196+R(-34,40);x.lineTo(20+r*Math.cos(a+R(-.1,.1)),128+r*Math.sin(a+R(-.1,.1)));x.stroke()}}
   const t=new THREE.CanvasTexture(cv);t.anisotropy=4;return t});
 let si=0;const scar=(k,x,y,an,r,d,gn=0)=>{let m=SC[si];if(!m){m=SC[si]=new THREE.Mesh(new THREE.PlaneGeometry(1,1,mob?6:10,mob?6:10).rotateX(-Math.PI/2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-8,blending:THREE.AdditiveBlending,toneMapped:false,uniforms:{m:{value:null},l:{value:0},g:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D m;uniform float l,g;varying vec2 u;void main(){float a=texture2D(m,u).r;float h=clamp(a*1.25-l*1.3,0.,1.)*(1.-.45*l);vec3 c=mix(vec3(.3,.015,.002),vec3(.85,.17,.02),smoothstep(.05,.5,h));c=mix(c,vec3(1.25,.58,.2),smoothstep(.7,1.,h));if(g<1.5)c=mix(c,vec3(c.g*.95+c.b*.3,c.r*.8,c.b*.35),g);else if(g<2.5)c=vec3(c.r*.42+c.b*.5,c.g*.55,c.r*.95+c.b*.4);else c=vec3(c.r*.9,c.r*.5+c.g*.25,c.g*.55);gl_FragColor=vec4(c*h*smoothstep(1.,.75,l),1.);}'}));m.frustumCulled=false;m.renderOrder=2;c.scene.add(m);m.userData.g=m.geometry.attributes.position.array.slice()}
  si=(si+1)%(mob?6:12);c.V3(x,y,0,q);for(const o of SC)if(o!==m&&o.visible&&o.userData.t0<M.t-.2&&Math.hypot(o.userData.x-q.x,o.userData.z-q.z)<7)o.material.uniforms.l.value=Math.max(o.material.uniforms.l.value,.6);m.userData.x=q.x;m.userData.z=q.z;m.userData.t0=M.t;const p=m.geometry.attributes.position,g=m.userData.g,co=Math.cos(an),sn=Math.sin(an);for(let i=0;i<p.count;i++){const X=g[i*3]*r,Z=g[i*3+2]*r;c.V3(x+(X*co-Z*sn)*10,y+(X*sn+Z*co)*10,.14,q);p.setXYZ(i,q.x,q.y,q.z)}p.needsUpdate=true;m.material.uniforms.m.value=texS[k];m.material.uniforms.l.value=0;m.material.uniforms.g.value=gn;m.userData.d=d;m.visible=true};
 /* zeitversetzte Ausbrueche (laufen im Spieltakt, nicht per Timer) */
 const Q=[];
 M.t=0;M.frame=dt=>{M.t+=dt;for(const m of SC)if(m.visible){const l=m.material.uniforms.l.value+=dt/m.userData.d;if(l>=1)m.visible=false}for(let i=Q.length-1;i>=0;i--)if((Q[i].t-=dt)<=0)Q.splice(i,1)[0].f()};
 M.later=(t,f)=>Q.push({t,f});
 const burst=(x,y,s,col='#b8440c')=>{c.V3(x,y,.4,v2);W.fire(v2,1.15*s,.32,col,5);for(let i=0;i<(mob?3:7);i++)c.PSN.add(v2.x+R(-.4,.4)*s,v2.y,v2.z+R(-.4,.4)*s,R(-3,3),R(7,14)*Math.sqrt(s),R(-3,3),R(.6,1.1),R(.18,.45)*s,'#2a1d16',1,26);for(let i=0;i<(mob?3:7);i++)c.PSA.add(v2.x,v2.y,v2.z,R(-4,4),R(6,15),R(-4,4),R(.25,.6),R(.14,.3),i%2?'#ff9a30':'#fff0c0',3.4,20)};
 const dust=(P,n,e0,s)=>{for(let i=0;i<n;i++){const w=i/n*6.283+R(-.15,.15),e=e0*R(.8,1.25);c.PSN.add(P.x+Math.cos(w)*.8,P.y,P.z+Math.sin(w)*.8,Math.cos(w)*e,R(.6,2.4),Math.sin(w)*e,R(.7,1.3),R(1.1,2)*s,H.dust||'#6a5444',1,.5,2.4)}};
 M.scar=scar;M.burst=burst;
 /* Einschlag des Zweihaenders: jede Schlagart hinterlaesst ihre eigene Spur */
 function cleave(a,b){const k=a.combo,w=Math.cos(b.a),z=Math.sin(b.a),hv=k===2||k===4,hit=a.bt,at=r=>[b.x+w*r,b.y+z*r],n=x=>Math.ceil(x*(mob?.45:1));let[x,y]=at(k===4?0:52);
  if(!near(b.x,b.y)||!b.obj.visible)return;a.hold=hit?(hv?.085:.055):hv?.03:0;
  if(hit){c.V3(...at(38),2.4,v);impact({k:'slash',c:'#ff8420',p:0},v.clone(),w,z,null,...at(36));W.fire(v,1.1,.24,'#c8500e',2)}
  if(k===2){/* Fallbeil: Krater, Glutrisse, doppelte Druckwelle, die Erde reisst nach vorne auf */
   c.V3(x,y,.3,v);const P=v.clone();c.crater(x,y,17);scar(0,x,y,b.a,9.5,2.6);W.wave(P,9,'#ffb060',.42);Q.push({t:.07,f:()=>W.wave(P,13,'#b05a28',.6)});W.fire(P,2.6,.42,'#c8480c',6);v.y+=1;c.flash(v,3,'#ff8a30',.1,2);c.plight(v,0xff7a20,190,.24);dust(P,n(26),11,1.25);
   for(let i=1;i<5;i++)Q.push({t:i*.05,f:()=>{const[X,Y]=at(52+i*19);burst(X+R(-5,5),Y+R(-5,5),1.1-i*.14);if(i%2)c.crater(X,Y,7);if(i<4)scar(0,X,Y,R(0,6),4.6-i*.6,1.8)}});AU.sfx('slam',1.3,.7);AU.sfx('boom',.5,.8);c.shake(.38)}
  else if(k===4){/* Wirbel: Glutring und Druckwelle rundum */
   c.V3(x,y,.5,v);const P=v.clone();W.wave(P,11,'#ffb060',.45);Q.push({t:.08,f:()=>W.wave(P,14,'#a85426',.6)});dust(P,n(34),13,1.1);for(let i=0;i<5;i++)scar(1,x,y,b.a+i*1.2566,11,1.7);for(let i=0;i<n(14);i++){const r=i/n(14)*6.283;Q.push({t:R(0,.12),f:()=>burst(b.x+Math.cos(r)*56,b.y+Math.sin(r)*56,.7)})}v.y+=1.5;c.plight(v,0xff7a20,150,.22);c.crater(...at(50),8);AU.sfx('slam',1,.85);c.shake(.3)}
  else if(k===3){/* Aufwaertshaken: Furche und Feuersaeule */
   for(let i=0;i<4;i++)Q.push({t:i*.035,f:()=>burst(...at(24+i*15),.8+i*.22)});c.crater(...at(46),9);scar(0,...at(44),b.a,5.4,1.9);c.V3(...at(52),2.5,v);W.fire(v,2.1,.4,'#c8500e',10);c.V3(...at(44),.4,v);W.wave(v,6,'#ffa050',.36);c.plight(v,0xff7a20,140,.18);dust(v.clone(),n(12),7,.9);AU.sfx('slam',.8,1.05);c.shake(.2)}
  else{/* Querhiebe: gluehender Schnitt im Boden, Druckwelle nach vorn */
   scar(1,b.x+w*2,b.y+z*2,b.a,11,1.6);c.V3(...at(56),.4,v);W.wave(v,6.4,'#ff9a48',.34);dust(v.clone(),n(12),8,.9);c.plight(v,0xff7a20,110,.15);for(let i=0;i<n(16);i++){const r=b.a+R(-1.1,1.1),e=R(12,24);c.V3(b.x+Math.cos(r)*50,b.y+Math.sin(r)*50,1.2,v2);c.PSA.add(v2.x,v2.y,v2.z,Math.cos(r)*e,R(1,7),Math.sin(r)*e,R(.2,.5),R(.14,.32),i%3?'#ff8a28':'#fff0c0',3.6,16)}AU.sfx('chop',1,.8);c.shake(hit?.17:.08)}}
 /* ARES mit der Plasmaklinge: Spur aus dem laufenden Schlag, in feinen Zwischenschritten abgetastet */
 M.hero=(a,b,dt,st)=>{if(a.queen)return queen(a,b,dt,st);const T=a.swT;if(a.w!=='blade'||a.swing>T+.1||dt<=0){a.update(dt,st)}else{const n=Math.min(mob?6:9,Math.max(1,Math.ceil(dt/.0045)));if(a.swing<.001||!a.rb){if(!a.rb){const m=a.rb=new THREE.Mesh(strip(NB),mat());m.frustumCulled=false;m.renderOrder=6;m.material.uniforms.c.value.set('#ff5c10').multiplyScalar(.8);c.scene.add(m)}a.rn=0;a.rb.visible=false}
   for(let i=0;i<n;i++){a.update(dt/n,{...st,dist:st.dist/n});const s=a.swing/T;if(s>.3&&s<.6&&a.rn<NB&&a.hold<=0&&b.obj.visible){a.obj.updateWorldMatrix(true,true);const p=a.rb.geometry.attributes.position,k=a.rn++,l=st.ride?5:6.4;v.set(l,-.2,0).applyMatrix4(a.b.weapon.matrixWorld);v2.set(1.7,0,0).applyMatrix4(a.b.weapon.matrixWorld);for(let j=k;j<NB;j++){p.setXYZ(j*2,v2.x,v2.y,v2.z);p.setXYZ(j*2+1,v.x,v.y,v.z)}p.needsUpdate=true;a.rb.visible=k>1;if(!(k%(mob?6:3)))c.PSA.add(v.x,v.y,v.z,R(-2,2),R(0,3),R(-2,2),R(.25,.55),R(.16,.34),k%2?'#ff7a20':'#ffd080',2.8,5)}
    if(a.blow){a.blow=0;cleave(a,b)}}}
  if(a.rb&&a.rb.visible){const U=a.rb.material.uniforms,s=a.swing/T;U.p.value=Math.min(1,a.rn/NB+.02);U.f.value=s<.58?1:Math.max(0,1-(s-.58)/.34);if(s>.92||!b.obj.visible)a.rb.visible=false}};
 /* Koenigin Ixa: zwei Sensenspuren aus dem laufenden Schlag, giftgruen */
 function queen(a,b,dt,st){if(a.lord==='sk')return axe(a,b,dt,st);const T=a.swT,Q=QC[a.lord]||QC.kt;if(!a.ml||a.swing>T||dt<=0||st.tor&&a.lord!=='kt')a.update(dt,st);else{const n=Math.min(mob?5:8,Math.max(1,Math.ceil(dt/.004)));
   if(!a.rb){a.rb=[0,1].map(()=>{const m=new THREE.Mesh(strip(NB),mat());m.frustumCulled=false;m.renderOrder=6;m.material.uniforms.c.value.set(Q.c).multiplyScalar(.75);c.scene.add(m);return m});a.rn=0}
   for(let i=0;i<n;i++){const s0=a.swing;a.update(dt/n,{...st,dist:st.dist/n});const s=a.swing/T;if(a.swing<s0||s0<.02*T){a.rn=0;a.rb.forEach(m=>m.visible=false)}
    if(s>Q.a&&s<Q.b&&a.rn<NB&&a.hold<=0&&b.obj.visible){a.obj.updateWorldMatrix(true,true);const k=a.rn++;['R','L'].forEach((h,q)=>{a.blade(h,v2,v);const p=a.rb[q].geometry.attributes.position;for(let j=k;j<NB;j++){p.setXYZ(j*2,v2.x,v2.y,v2.z);p.setXYZ(j*2+1,v.x,v.y,v.z)}p.needsUpdate=true;a.rb[q].visible=k>1;if(!(k%(mob?6:3)))c.PSA.add(v.x,v.y,v.z,R(-2,2),R(0,3),R(-2,2),R(.2,.5),R(.12,.28),k%2?Q.p:Q.q,2.6,8)})}
    if(a.blow){a.blow=0;Q.f(a,b)}}}
  if(a.rb&&a.rb[0].visible){const s=a.swing/T;for(const m of a.rb){const U=m.material.uniforms;U.p.value=Math.min(1,a.rn/NB+.02);U.f.value=s<Q.b-.02?1:Math.max(0,1-(s-Q.b+.02)/.3)}if(s>.86||!b.obj.visible||st.tor)a.rb.forEach(m=>m.visible=false)}}
 /* Matriarchin: 0 Fallhieb der Doppelsichel, 1 Kreuzschnitt, 2 Pirouette. Seide und violettes Licht */
 function sever(a,b){const w=Math.cos(b.a),z=Math.sin(b.a),k=a.combo,at=r=>[b.x+w*r,b.y+z*r],n=x=>Math.ceil(x*(mob?.45:1)),hit=a.bt;if(!near(b.x,b.y)||!b.obj.visible)return;a.hold=hit?(k===0?.085:.055):.025;
  const silk=(P,m,e)=>{for(let i=0;i<n(m);i++)c.PSN.add(P.x,P.y+.4,P.z,R(-e,e),R(3,11),R(-e,e),R(.5,1.1),R(.16,.46),i%3?'#e2daf4':'#a890d0',1.1,14)};
  if(hit){c.V3(...at(40),2.4,v);impact({k:k===0?'crush':'slash',c:'#c880ff',p:0},v.clone(),w,z,null,...at(38))}
  if(k===0){const[x,y]=at(52);c.V3(x,y,.3,v);const P=v.clone();c.crater(x,y,13);scar(0,x,y,b.a,9,2.4,2);scar(1,...at(30),b.a,9,1.7,2);W.wave(P,10,'#b060ff',.42);W.wave(P,6,'#efe4ff',.32);silk(P,22,8);dust(P,n(20),10,1.1);c.flash(v.set(P.x,P.y+1,P.z),2.6,'#c080ff',.1,2);c.plight(v,0xb050ff,170,.22);AU.sfx('slam',1.2,.85);AU.sfx('boom',.4,1);c.shake(.36)}
  else if(k===1){for(const s of[-.42,.42])scar(1,...at(-2),b.a+s,9.5,1.6,2);c.V3(...at(50),.5,v);W.wave(v,6.5,'#c890ff',.34);silk(v.clone(),12,6);dust(v.clone(),n(11),8,.9);c.plight(v,0xb050ff,110,.14);AU.sfx('chop',1.1,.95);c.shake(hit?.18:.08)}
  else{c.V3(b.x,b.y,.4,v);const P=v.clone();W.wave(P,11,'#b060ff',.42);Q.push({t:.07,f:()=>W.wave(P,8,'#efe4ff',.34)});for(let i=0;i<4;i++)scar(1,b.x,b.y,b.a+i*1.5708,10,1.6,2);silk(P,20,9);dust(P,n(24),11,1);AU.sfx('chop',1.1,.85);AU.sfx('whb',.7,1.1);c.shake(.24)}}
 /* Aion: 0 Richthieb, 1 Maehschnitt, 2 Fluegelwirbel. Gleissendes Licht, goldene Narben */
 function shear(a,b){const w=Math.cos(b.a),z=Math.sin(b.a),k=a.combo,at=r=>[b.x+w*r,b.y+z*r],n=x=>Math.ceil(x*(mob?.45:1)),hit=a.bt;if(!near(b.x,b.y)||!b.obj.visible)return;a.hold=hit?(k===0?.09:.06):.025;
  const li=(P,m,e)=>{for(let i=0;i<n(m);i++)c.PSA.add(P.x,P.y+.4,P.z,R(-e,e),R(2,e*1.3),R(-e,e),R(.25,.65),R(.13,.34),i%3?'#ffc23a':'#fff4d0',3.2,12)};
  if(hit){c.V3(...at(42),2.4,v);impact({k:k===0?'crush':'slash',c:'#ffd060',p:0,s:1.3},v.clone(),w,z,null,...at(40))}
  if(k===0){const[x,y]=at(56);c.V3(x,y,.3,v);const P=v.clone();c.crater(x,y,15);scar(0,x,y,b.a,11,2.8,3);scar(1,...at(34),b.a,11,2,3);W.wave(P,12,'#ffc23a',.44);W.wave(P,7,'#fff4d0',.34);li(P,30,11);dust(P,n(22),11,1.2);c.flash(v.set(P.x,P.y+1.2,P.z),4,'#ffe090',.12,3);c.plight(v,0xffc850,250,.25);AU.sfx('slam',1.3,.75);AU.sfx('psi',.6,1.4);AU.sfx('boom',.5,1);c.shake(.42)}
  else if(k===1){for(const s of[-.45,.45])scar(1,...at(0),b.a+s,11,1.9,3);c.V3(...at(52),.5,v);W.wave(v,8,'#ffc23a',.36);li(v.clone(),16,8);dust(v.clone(),n(12),9,1);c.plight(v,0xffc850,160,.16);AU.sfx('chop',1.2,.8);c.shake(hit?.24:.1)}
  else{c.V3(b.x,b.y,.4,v);const P=v.clone();W.wave(P,12.5,'#ffc23a',.44);Q.push({t:.07,f:()=>W.wave(P,9,'#fff4d0',.34)});for(let i=0;i<4;i++)scar(1,b.x,b.y,b.a+i*1.5708,11.5,1.9,3);li(P,26,12);dust(P,n(24),12,1.1);AU.sfx('chop',1.1,.75);AU.sfx('whb',.8,1);c.plight(v.set(P.x,P.y+3,P.z),0xffc850,180,.2);c.shake(.27)}}
 const QC={kt:{c:'#8cff20',p:'#9aff30',q:'#e8ffb0',a:.17,b:.5,f:reap},ar:{c:'#a040ff',p:'#b860ff',q:'#f4e8ff',a:.16,b:.54,f:sever},lu:{c:'#ffae20',p:'#ffc23a',q:'#fff4d0',a:.16,b:.54,f:shear}};
 /* Haeuptling Grath: eine schwere Glutspur hinter dem Axtblatt, Einschlag je Hieb */
 function axe(a,b,dt,st){const T=a.swT;if(!a.ml||a.swing>T||dt<=0||st.tor)a.update(dt,st);else{const n=Math.min(mob?5:8,Math.max(1,Math.ceil(dt/.0045)));
   if(!a.rb){const m=new THREE.Mesh(strip(NB),mat());m.frustumCulled=false;m.renderOrder=6;m.material.uniforms.c.value.set('#ff6a18').multiplyScalar(.85);c.scene.add(m);a.rb=[m];a.rn=0}
   for(let i=0;i<n;i++){const s0=a.swing;a.update(dt/n,{...st,dist:st.dist/n});const s=a.swing/T;if(a.swing<s0||s0<.02*T){a.rn=0;a.rb[0].visible=false}
    if(s>.27&&s<.56&&a.rn<NB&&a.hold<=0&&b.obj.visible){a.obj.updateWorldMatrix(true,true);const k=a.rn++,p=a.rb[0].geometry.attributes.position;a.blade('R',v2,v);for(let j=k;j<NB;j++){p.setXYZ(j*2,v2.x,v2.y,v2.z);p.setXYZ(j*2+1,v.x,v.y,v.z)}p.needsUpdate=true;a.rb[0].visible=k>1;if(!(k%(mob?6:3)))c.PSA.add(v.x,v.y,v.z,R(-2,2),R(0,3),R(-2,2),R(.25,.55),R(.16,.34),k%2?'#ff8a2a':'#c070ff',2.6,6)}
    if(a.blow){a.blow=0;hew(a,b)}}}
  if(a.rb&&a.rb[0].visible){const m=a.rb[0],s=a.swing/T,U=m.material.uniforms;U.p.value=Math.min(1,a.rn/NB+.02);U.f.value=s<.54?1:Math.max(0,1-(s-.54)/.3);if(s>.86||!b.obj.visible||st.tor)m.visible=false}}
 function hew(a,b){const w=Math.cos(b.a),z=Math.sin(b.a),k=a.combo,at=r=>[b.x+w*r,b.y+z*r],n=x=>Math.ceil(x*(mob?.45:1)),hit=a.bt;if(!near(b.x,b.y)||!b.obj.visible)return;a.hold=hit?(k===0?.1:.07):.03;
  if(hit){c.V3(...at(44),2.4,v);impact({k:k===0?'crush':'slash',c:'#ff9a40',p:0,s:1.5},v.clone(),w,z,null,...at(42))}
  if(k===0){/* Blatt spaltet den Boden */const[x,y]=at(56);c.V3(x,y,.3,v);const P=v.clone();c.crater(x,y,17);scar(0,x,y,b.a,12,2.8);scar(0,...at(74),b.a,8,1.6);W.wave(P,12,'#ffa050',.45);W.wave(P,7,'#a050e0',.35);W.fire(P,1.8,.35,'#c8500e',5);for(let i=0;i<n(26);i++)c.PSN.add(P.x,P.y,P.z,R(-8,8),R(7,18),R(-8,8),R(.6,1.2),R(.25,.7),i%3?'#4a3828':'#7a5a40',1.1,24);dust(P,n(26),11,1.3);c.plight(v.set(P.x,P.y+1.5,P.z),0xff8030,220,.25);AU.sfx('slam',1.3,.7);AU.sfx('boom',.7,.8);c.shake(.45)}
  else if(k===1){scar(1,...at(12),b.a,12,2);c.V3(...at(48),.4,v);W.wave(v,8,'#c08a5a',.38);dust(v.clone(),n(14),10,1.1);AU.sfx('chop',1.2,.7);AU.sfx('slam',.6,1);c.shake(hit?.28:.14)}
  else{c.V3(b.x,b.y,.4,v);const P=v.clone();W.wave(P,12,'#ffa050',.42);for(let i=0;i<4;i++)scar(1,b.x,b.y,b.a+i*1.5708,11,1.8);dust(P,n(26),12,1.1);AU.sfx('chop',1.2,.75);AU.sfx('scr',.5,.6);c.shake(.3)}}
 function reap(a,b){const w=Math.cos(b.a),z=Math.sin(b.a),k=a.combo,at=r=>[b.x+w*r,b.y+z*r],n=x=>Math.ceil(x*(mob?.45:1)),hit=a.bt;if(!near(b.x,b.y)||!b.obj.visible)return;a.hold=hit?(k===1?.075:.05):.02;
  if(hit){c.V3(...at(38),2.4,v);impact({k:k===1?'crush':'slash',c:'#a0ff30',p:0},v.clone(),w,z,null,...at(36))}
  if(k===1){/* beide Klingen im Boden: Risse, Saeurefontaene */const[x,y]=at(46);c.V3(x,y,.3,v);const P=v.clone();c.crater(x,y,11);scar(0,x,y,b.a,7,2.2,1);W.wave(P,8,'#9ae030',.4);for(let i=0;i<n(16);i++)c.PSN.add(P.x,P.y,P.z,R(-6,6),R(6,15),R(-6,6),R(.5,1),R(.2,.5),i%3?'#7ac020':'#d8f08a',1.2,24);dust(P,n(16),8,1);c.plight(v.set(P.x,P.y+1.5,P.z),0x90ff30,130,.2);AU.sfx('slam',1,1.05);c.shake(.26)}
  else if(k===2){c.V3(b.x,b.y,.4,v);const P=v.clone();W.wave(P,8.5,'#9ae030',.4);for(let i=0;i<4;i++)scar(1,b.x,b.y,b.a+i*1.5708,8.5,1.4,1);dust(P,n(20),9,.9);AU.sfx('chop',1,1.1);c.shake(.18)}
  else{scar(1,...at(-2),b.a+.35,8.5,1.4,1);scar(1,...at(-2),b.a-.35,8.5,1.4,1);c.V3(...at(48),.4,v);W.wave(v,5,'#9ae030',.32);dust(v.clone(),n(9),7,.8);AU.sfx('chop',1,1);c.shake(hit?.14:.06)}}
 M.swing=swing;M.impact=impact;return M}
