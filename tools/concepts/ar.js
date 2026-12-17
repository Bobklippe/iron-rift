/* Arachnae – 5 brutale Spinnen-Konzepte (Vorschau). window.__concept = 1..5 */
(()=>{let PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF;
function make(C,role){({PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF}=window.__G);
 const s={inf:1,hero:1.45,art:1.3,heavy:2.3,scout:.85,sup:1,elite:1.1}[role]||1;const L=[];const top={b:[],t:[],g:[]};const B=(...a)=>top.b.push(a),T=(...a)=>top.t.push(a),Gl=(...a)=>top.g.push(a);const P=(v,k=s)=>v.map(x=>x*k);
 const by=(C.lift||.8)*s;
 // 8 Beine, hoch gewinkelt
 const TH=window.__G.THREE,seg=(a,b,r,c,arr)=>{const A=new TH.Vector3(...a),Bv=new TH.Vector3(...b),d=Bv.clone().sub(A),len=d.length(),q=new TH.Quaternion().setFromUnitVectors(new TH.Vector3(0,1,0),d.normalize()),e=new TH.Euler().setFromQuaternion(q);arr.push([PC,c,A.clone().add(Bv).multiplyScalar(.5).toArray(),[r,len,r],[e.x,e.y,e.z]])};
 for(let i=0;i<8;i++){const sd=i%2?1:-1,row=Math.floor(i/2),x=(.4-row*.22)*s;const d={b:[]};const t=(C.legT||.07)*s,kh=(C.knee||.55)*s,fx=(1.5-row)*.42*s;
  const K=[fx*.55,kh+.15*s,sd*.5*s],F=[fx,-by+.02*s,sd*.95*s];seg([0,0,sd*.1*s],K,t,C.c2,d.b);seg(K,F,t*.8,C.c2,d.b);d.b.push([PS,C.c3,K,[t*1.6,t*1.6,t*1.6]]);d.b.push([PK,C.c3,[F[0],F[1]+.08*s,F[2]],[t*.8,.22*s,t*.8],[Math.PI,0,0]]);if(C.legSpikes)d.b.push([PK,C.c3,[K[0],K[1]+.15*s,K[2]],[.04*s,.3*s,.04*s]]);
  L.push({def:d,x,y:by,z:sd*.12*s,ph:i*.9,amp:.25,ax:'y',parent:'body'})}
 // Hinterleib
 const ab=C.abd||1;B(PS,C.c1,[-.85*s,by+.35*s,0],P([1.2*ab,.95*ab,1*ab]));
 if(C.mark==='skull'){B(PS,C.c4,[-.7*s,by+.75*s*ab,0],P([.42,.12,.38]));Gl(PS,C.glow,[-.55*s,by+.78*s*ab,.08*s],P([.06,.04,.06]));Gl(PS,C.glow,[-.55*s,by+.78*s*ab,-.08*s],P([.06,.04,.06]))}
 if(C.mark==='hourglass'){Gl(PK,C.glow,[-.82*s,by+.8*s*ab,0],P([.18,.22,.18]));Gl(PK,C.glow,[-.82*s,by+.6*s*ab,0],P([.18,.22,.18]),[Math.PI,0,0])}
 if(C.mark==='eyes')for(let i=0;i<9;i++)Gl(PS,C.glow,[(-.5-(i%3)*.25)*s,by+(.7+Math.floor(i/3)*.05)*s*ab,((i%3)-1)*.22*s+(Math.floor(i/3)-1)*.08*s],P([.07,.07,.07]));
 if(C.eggs)for(let i=0;i<6;i++)Gl(PS,C.glow.map(v=>v*.5),[(-1.1-(i%3)*.15)*s,by+(.5+(i>>1)*.12)*s,((i%2)-.5)*.45*s],P([.16,.2,.16]));
 if(C.spikesBack)for(let i=0;i<5;i++)B(PK,C.c3,[(-.5-i*.18)*s,by+(.95-i*.05)*s*ab,(i%2-.5)*.3*s],P([.06,.45,.06]),[(i%2-.5)*.6,0,.4]);
 if(C.armor)B(PS,C.c4,[-.75*s,by+.55*s,0],P([1.05*ab,.75*ab,.9*ab]),[0,0,.1]);
 // Vorderkörper / Kopf
 if(C.taur){/* Oberkörper einer Spinnenkriegerin */B(PCP,C.c1,[.35*s,by+.75*s,0],P([.26,.45,.26]),[0,0,-.15]);B(PS,C.c1,[.42*s,by+1.35*s,0],P([.3,.34,.3]));for(const z of [-.08,.08])Gl(PS,C.glow,[.55*s,by+1.38*s,z*s],P([.05,.05,.05]));Gl(PS,C.glow,[.56*s,by+1.3*s,0],P([.04,.04,.04]));
  for(const sd of [-1,1]){B(PCP,C.c2,[.48*s,by+.95*s,sd*.28*s],P([.07,.35,.07]),[sd*.3,0,-.9]);B(PK,C.c3,[.92*s,by+.95*s,sd*.32*s],P([.05,.6,.05]),[0,0,-1.5])}if(C.crownTaur)for(let i=0;i<5;i++)B(PK,C.c3,[.38*s,by+1.6*s,(i-2)*.08*s],P([.04,.3,.04]),[(i-2)*.3,0,0])}
 else{B(PS,C.c2,[.25*s,by+.3*s,0],P([.6,.45,.55]));B(PS,C.c1,[.6*s,by+.3*s,0],P([.36,.32,.34]));for(let i=0;i<4;i++)Gl(PS,C.glow,[.76*s,by+(.38+(i>>1)*.08)*s,((i%2)-.5)*.16*s],P([.05,.05,.05]));
  for(const sd of [-1,1])B(PK,C.c3,[.86*s,by+.18*s,sd*.1*s],P([.07,.35,.07]),[sd*.2,0,-Math.PI/2-.4])}
 if(C.cyborg){B(PB,'#3a3a40',[.2*s,by+.55*s,0],P([.4,.12,.5]));B(PC,'#5a5a60',[-.3*s,by+.95*s,0],P([.06,.6,.06]));Gl(PS,C.glow,[-.3*s,by+1.27*s,0],P([.07,.07,.07]));for(const z of [-.25,.25])B(PC,'#4a4a50',[-.6*s,by+.9*s,z*s],P([.12,.3,.12]),[0,0,.6])}
 if(C.webs)for(let i=0;i<3;i++)B(PTF,'#e8e4f0',[-1.3*s,by+(.4+i*.1)*s,0],P([.3+i*.1,.3+i*.1,.3+i*.1]),[0,Math.PI/2,i*.4]);
 T(PS,0,[-.45*s,by+.12*s,0],P([.5,.12,.7]));
 let muz=[.95*s,by+.3*s,0];
 if(role==='art'){B(PC,C.c3,[-.75*s,by+1.2*s*ab,0],P([.25,.7,.25]),[0,0,.5]);Gl(PS,C.glow,[-.55*s,by+1.55*s*ab,0],P([.22,.22,.22]));muz=[-.5*s,by+1.6*s,0]}
 if(role==='hero'&&!C.taur)for(let i=0;i<5;i++)B(PK,C.c3,[.5*s,by+.6*s,(i-2)*.09*s],P([.04,.35,.04]),[(i-2)*.3,0,0]);
 return{body:{},top,L,muz,h:by+1.6*s}}
const CON={
 1:{name:'Witwenkult',c1:'#0e0a0c',c2:'#1c1418',c3:'#3a2a30',glow:[3.4,.2,.25],mark:'hourglass',taur:1,crownTaur:1,lift:.75,abd:1.1},
 2:{name:'Schädelweberinnen',c1:'#2a1a12',c2:'#1a100c',c3:'#d8ccb0',c4:'#e8dcc0',glow:[3.4,1.6,.2],mark:'skull',webs:1,legSpikes:1,lift:.85},
 3:{name:'Brutmütter',c1:'#3a2a3a',c2:'#1e141e',c3:'#6a4a5a',glow:[2.6,.4,3.2],mark:'eyes',eggs:1,abd:1.35,lift:.6,legT:.09},
 4:{name:'Stahlspinnen',c1:'#22242a',c2:'#3a3e46',c3:'#8a8e96',glow:[.3,2.4,3.4],cyborg:1,armor:1,c4:'#2e3238',legSpikes:1,lift:1,knee:.75},
 5:{name:'Knochenjäger',c1:'#5a4a3a',c2:'#2a1e14',c3:'#e0d6c0',glow:[3.2,3,.6],spikesBack:1,legSpikes:1,taur:1,mark:'skull',c4:'#e0d6c0',lift:.95,knee:.7,legT:.06}};
window.__conceptName=()=>CON[window.__concept||1].name;
window.__defHook=(f,role,lo)=>{if(f!=='ar'||!['inf','hero','heavy','art'].includes(role))return null;return make(CON[window.__concept||1],role)};})();
