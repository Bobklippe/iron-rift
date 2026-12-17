/* Skarr – 5 brutale Echsen-Konzepte (Vorschau). window.__concept = 1..5 */
(()=>{let PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF;
function make(C,role){({PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF}=window.__G);
 const s={inf:1,hero:1.35,art:1.2,heavy:2.2,scout:.9,sup:1,elite:1.1}[role]||1;const L=[];const top={b:[],t:[],g:[]};const B=(...a)=>top.b.push(a),T=(...a)=>top.t.push(a),Gl=(...a)=>top.g.push(a);const P=(v,k=s)=>v.map(x=>x*k);
 const hip=1.05*s*(C.legL||1);
 // digitigrade Beine
 for(const sd of [-1,1]){const d={b:[]};const lb=(...a)=>d.b.push(a);lb(PCP,C.c1,P([.05,-.25,0]),P([.26,.3,.26]),[0,0,.35]);lb(PCP,C.c2,P([-.08,-.62,0]),P([.16,.28,.16]),[0,0,-.55]);lb(PCP,C.c1,P([.05,-.92,0]),P([.12,.18,.12]),[0,0,.2]);lb(PB,C.c2,P([.18,-1.05,0]),P([.42,.1,.26]));for(const z of [-.08,.08])lb(PK,C.c3,P([.42,-1.05,z]),P([.04,.14,.04]),[0,0,-Math.PI/2]);
  L.push({def:d,x:0,y:hip,z:sd*.24*s,ph:sd>0?0:Math.PI,amp:.6,ax:'z',parent:'body'})}
 // Schwanz
 B(PK,C.c1,[-.85*s,hip-.05*s,0],P([.32,1.5,.32]),[0,0,1.85]);if(C.tailSpikes)for(let i=0;i<4;i++)B(PK,C.c3,[(-.45-i*.25)*s,hip+.16*s-i*.03*s,0],P([.05,.22,.05]),[0,0,.4]);if(C.tailClub)B(PS,C.c3,[-1.6*s,hip-.2*s,0],P([.3,.3,.3]));
 // Rumpf (vorgebeugt)
 B(PCP,C.c1,[.12*s,hip+.45*s,0],P([.44,.42,.42]),[0,0,-.45]);B(PS,C.c4||C.c2,[.3*s,hip+.38*s,0],P([.38,.5,.6]));
 if(C.armor==='bone'){for(let i=0;i<3;i++)B(PC,'#e0d6c0',[.32*s,hip+(.25+i*.18)*s,0],P([.05,.62,.05]),[Math.PI/2,0,0]);B(PS,'#e0d6c0',[0,hip+.95*s,.38*s],P([.3,.22,.3]));B(PS,'#e0d6c0',[0,hip+.95*s,-.38*s],P([.3,.22,.3]))}
 if(C.armor==='iron'){B(PB,'#3a3a3e',[.25*s,hip+.55*s,0],P([.5,.6,.72]),[0,0,-.4]);for(const z of [-.4,.4])B(PB,'#4a4a50',[.0,hip+.95*s,z*s],P([.4,.16,.3]),[z>0?.3:-.3,0,0])}
 if(C.armor==='hide'){B(PB,'#6a4a30',[-.05*s,hip+.7*s,0],P([.6,.1,.8]),[0,0,-.3]);for(const z of [-.3,0,.3])B(PK,'#8a8a8a',[0,hip+.82*s,z*s],P([.05,.3,.05]),[0,0,-.1])}
 if(C.spines)for(let i=0;i<5;i++)B(PK,C.c3,[(-.25+i*.1)*s,hip+(.72+i*.08)*s,0],P([.06,.35,.06]),[0,0,.6]);
 if(C.cracks)for(let i=0;i<4;i++)Gl(PB,C.glow,[.38*s,hip+(.25+i*.15)*s,(i%2-.5)*.25*s],P([.03,.16,.03]),[i*.6,0,.3]);
 // Kopf
 const hx=.55*s,hy=hip+1.12*s;B(PCP,C.c1,[hx-.05*s,hy-.12*s,0],P([.14,.2,.14]),[0,0,-.9]);
 if(C.head==='croc'){B(PB,C.c1,[hx+.3*s,hy,0],P([.75,.18,.28]));B(PB,C.c2,[hx+.28*s,hy-.1*s,0],P([.7,.08,.24]));for(let i=0;i<5;i++){B(PK,'#e8e0cc',[hx+(.05+i*.13)*s,hy-.07*s,.13*s],P([.025,.08,.025]),[0,0,Math.PI]);B(PK,'#e8e0cc',[hx+(.05+i*.13)*s,hy-.07*s,-.13*s],P([.025,.08,.025]),[0,0,Math.PI])}Gl(PS,C.glow,[hx+.08*s,hy+.1*s,.12*s],P([.05,.05,.05]));Gl(PS,C.glow,[hx+.08*s,hy+.1*s,-.12*s],P([.05,.05,.05]))}
 else{B(PS,C.c1,[hx+.12*s,hy,0],P([.42,.32,.3]));B(PK,C.c1,[hx+.38*s,hy-.03*s,0],P([.2,.4,.2]),[0,0,-Math.PI/2]);B(PB,C.c2,[hx+.3*s,hy-.12*s,0],P([.36,.06,.18]),[0,0,-.15]);for(const z of [-.06,.06])B(PK,'#e8e0cc',[hx+.4*s,hy-.1*s,z*s],P([.025,.09,.025]),[0,0,Math.PI]);Gl(PS,C.glow,[hx+.2*s,hy+.07*s,.14*s],P([.05,.05,.05]));Gl(PS,C.glow,[hx+.2*s,hy+.07*s,-.14*s],P([.05,.05,.05]))}
 if(C.horns)for(const sd of [-1,1]){B(PK,C.c3,[hx-.08*s,hy+.18*s,sd*.14*s],P([.07,.5,.07]),[sd*.4,0,.7]);B(PK,C.c3,[hx-.2*s,hy+.35*s,sd*.22*s],P([.05,.3,.05]),[sd*.6,0,1.4])}
 if(C.mask==='skull'){B(PS,'#e8e0cc',[hx+.22*s,hy+.04*s,0],P([.34,.3,.32]));Gl(PS,C.glow,[hx+.38*s,hy+.06*s,.08*s],P([.06,.06,.06]));Gl(PS,C.glow,[hx+.38*s,hy+.06*s,-.08*s],P([.06,.06,.06]));for(let i=0;i<5;i++)B(PB,C.feather||'#8a2a20',[hx-.12*s,hy+.25*s,(i-2)*.1*s],P([.04,.5,.06]),[(i-2)*.25,0,.5])}
 if(C.helm){B(PHM,'#3a3a3e',[hx+.05*s,hy+.08*s,0],P([.42,.4,.38]));B(PB,'#4a4a50',[hx+.25*s,hy+.12*s,0],P([.06,.08,.34]))}
 if(C.fireMouth)Gl(PS,C.glow,[hx+.45*s,hy-.08*s,0],P([.1,.06,.1]));
 T(PB,0,[.1*s,hip+.2*s,0],P([.5,.12,.62]));
 // Waffen
 const wy=hip+.55*s,wz=.38*s;let muz=[1.2*s,wy,wz];const W=C.weap[role]||C.weap.inf;
 B(PCP,C.c1,[.4*s,wy+.1*s,wz],P([.1,.3,.1]),[0,0,-.9]);
 if(W==='cleaver'){B(PB,'#7a7a78',[.95*s,wy+.15*s,wz],P([.6,.32,.04]),[0,0,.3]);B(PB,'#3a2a1a',[.6*s,wy,wz],P([.3,.06,.06]),[0,0,.3]);Gl(PB,C.glow.map(v=>v*.4),[1*s,wy+.02*s,wz],P([.55,.02,.045]),[0,0,.3])}
 if(W==='spear'){B(PC,'#3a2a1a',[.5*s,wy+.1*s,wz],P([.04,2.2,.04]),[0,0,-1.35]);B(PK,'#9a9a9a',[1.6*s,wy+.32*s,wz],P([.08,.4,.08]),[0,0,-1.35]);Gl(PK,C.glow.map(v=>v*.5),[1.62*s,wy+.32*s,wz],P([.04,.3,.04]),[0,0,-1.35]);muz=[1.7*s,wy+.32*s,wz]}
 if(W==='hook'){B(PC,'#4a3a2a',[.8*s,wy,wz],P([.05,.9,.05]),[0,0,-1.3]);B(PTF,'#6a5a4a',[1.25*s,wy+.12*s,wz],P([.4,.4,1.5]),[0,0,0]);for(let i=0;i<4;i++)B(PTF,'#5a5a5a',[.6*s,wy-.15*s-i*.09*s,wz],P([.12,.12,.4]),[i%2?Math.PI/2:0,0,0])}
 if(W==='staff'){B(PC,'#3a2a1a',[.55*s,wy+.4*s,wz],P([.05,2,.05]),[0,0,-.15]);B(PS,'#e8e0cc',[.68*s,wy+1.4*s,wz],P([.25,.22,.24]));Gl(PS,C.glow,[.68*s,wy+1.42*s,wz],P([.12,.12,.12]));muz=[.7*s,wy+1.4*s,wz]}
 if(W==='flame'){B(PC,'#3a3a3a',[.8*s,wy,wz],P([.1,.9,.1]),[0,0,Math.PI/2]);Gl(PK,C.glow,[1.3*s,wy,wz],P([.1,.25,.1]),[0,0,-Math.PI/2]);B(PC,'#6a3a1a',[-.35*s,hip+.9*s,0],P([.3,.6,.3]),[0,0,.3])}
 if(W==='club'){B(PC,'#4a3424',[.7*s,wy+.15*s,wz],P([.09,1.1,.09]),[0,0,-.8]);B(PS,'#4a3424',[1.12*s,wy+.5*s,wz],P([.3,.4,.3]));for(let i=0;i<5;i++){const a=i*1.25;B(PK,'#c8c0b0',[1.12*s+Math.cos(a)*.2*s,wy+.5*s+Math.sin(a)*.25*s,wz+(i%2-.5)*.25*s],P([.04,.2,.04]),[0,0,a-Math.PI/2])}}
 // Rolle
 if(role==='art'){B(PB,'#4a3424',[-.25*s,hip+1.05*s,0],P([.6,.25,.6]));B(PC,'#3a2a1a',[-.15*s,hip+1.45*s,0],P([.07,1.2,.07]),[0,0,.6]);B(PS,C.c3,[.3*s,hip+1.85*s,0],P([.32,.32,.32]));Gl(PS,C.glow,[.3*s,hip+1.85*s,0],P([.2,.2,.2]));muz=[.3*s,hip+1.85*s,0]}
 if(role==='heavy'){B(PS,C.c1,[.1*s,hip+.75*s,.45*s],P([.4,.35,.4]));B(PS,C.c1,[.1*s,hip+.75*s,-.45*s],P([.4,.35,.4]));for(const z of [-.45,.45])B(PK,C.c3,[.1*s,hip+1*s,z*s],P([.08,.4,.08]),[z>0?.4:-.4,0,0])}
 if(role==='hero'){T(PB,0,[-.3*s,hip+.75*s,0],P([.05,.9,.7]),[0,0,.15]);for(let i=0;i<4;i++)B(PK,C.c3,[(-.2+i*.1)*s,hip+(.95+i*.08)*s,0],P([.07,.5,.07]),[0,0,.5])}
 return{body:{},top,L,muz,h:hy+.5*s}}
const CON={
 1:{name:'Schlachthäuter',c1:'#6a2a1e',c2:'#3a1410',c3:'#e0d6c0',c4:'#8a3a2a',glow:[3.4,.5,.2],armor:'bone',spines:1,tailSpikes:1,weap:{inf:'cleaver',hero:'cleaver',heavy:'club',art:'cleaver'}},
 2:{name:'Drachenblut-Krieger',c1:'#2a1a14',c2:'#140c08',c3:'#3a2a20',glow:[3.4,1.3,.15],horns:1,cracks:1,fireMouth:1,spines:1,legL:1.1,weap:{inf:'flame',hero:'cleaver',heavy:'flame',art:'flame'}},
 3:{name:'Sumpfschlächter',c1:'#3a4a2a',c2:'#1e2a14',c3:'#6a6a50',glow:[2.6,3,.3],head:'croc',armor:'hide',tailClub:1,weap:{inf:'hook',hero:'hook',heavy:'club',art:'hook'}},
 4:{name:'Schädeltotem-Schamanen',c1:'#4a3a2a',c2:'#2a1e14',c3:'#e0d6c0',glow:[2,.4,3.4],mask:'skull',feather:'#5a1a6a',armor:'bone',weap:{inf:'spear',hero:'staff',heavy:'club',art:'staff'}},
 5:{name:'Eisenschuppen-Legion',c1:'#5a4a2a',c2:'#2a2014',c3:'#8a8a90',glow:[3.4,1.4,.2],helm:1,armor:'iron',tailSpikes:1,weap:{inf:'spear',hero:'cleaver',heavy:'spear',art:'spear'}}};
window.__conceptName=()=>CON[window.__concept||1].name;
window.__defHook=(f,role,lo)=>{if(f!=='sk'||!['inf','hero','heavy','art'].includes(role))return null;return make(CON[window.__concept||1],role)};})();
