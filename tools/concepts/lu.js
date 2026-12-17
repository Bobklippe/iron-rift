/* Lumen – 5 dunkle Engel-Konzepte (Vorschau). window.__concept = 1..5 */
(()=>{let PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF;
function make(C,role){({PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF}=window.__G);
 const k={inf:1,hero:1.5,art:1.25,heavy:1.9,scout:.8,sup:1.05,elite:1.1}[role]||1;const L=[];const top={b:[],t:[],g:[]};const B=(...a)=>top.b.push(a),Gl=(...a)=>top.g.push(a);const G=C.glow;
 if(role!=='art'){
  // Körper: Gewand oder Rüstung oder Gerippe
  if(C.body==='bone'){B(PC,C.c2,[0,1.25*k,0],[.08*k,1*k,.08*k]);for(let i=0;i<4;i++)B(PTF,C.c1,[0,(1.45+i*.12)*k,0],[.42*k*(1-i*.08),.42*k*(1-i*.08),.5*k],[Math.PI/2,0,0]);B(PK,C.c3,[0,.7*k,0],[.7*k,1*k,.7*k]);}
  else{B(PK,C.c1,[0,1.05*k,0],[.95*k,1.5*k,.95*k]);B(PK,C.c3,[0,.82*k,0],[1.1*k,.9*k,1.1*k]);B(PCP,C.c2,[0,1.78*k,0],[.34*k,.36*k,.3*k])}
  if(C.armor){B(PB,C.armor,[.06*k,1.82*k,0],[.46*k,.42*k,.62*k]);for(const z of [-1,1]){B(PS,C.armor,[0,2.04*k,z*.28*k],[.26*k,.16*k,.26*k]);B(PK,C.armor,[0,2.18*k,z*.32*k],[.06*k,.3*k,.06*k],[z*.4,0,0])}}
  for(const z of [-1,1])B(PCP,C.c2,[.05*k,1.72*k,z*.36*k],[.11*k,.3*k,.11*k],[z*.5,0,-.5]);
  // Kopf
  const hy=2.32*k;
  if(C.head==='helm'){B(PHM,C.armor||C.c2,[0,hy+.04*k,0],[.4*k,.5*k,.38*k]);B(PB,C.armor||C.c2,[.12*k,hy-.05*k,0],[.14*k,.32*k,.3*k]);Gl(PB,G,[.2*k,hy+.02*k,0],[.02*k,.04*k,.26*k])}
  else if(C.head==='eyes'){Gl(PS,G.map(v=>v*.5),[0,hy,0],[.3*k,.34*k,.3*k]);for(let i=0;i<8;i++){const a=i/8*Math.PI*2;B(PS,'#f4ead0',[Math.cos(a)*.3*k,hy+Math.sin(a)*.3*k,0],[.09*k,.09*k,.09*k]);Gl(PS,[3.4,.4,.1],[Math.cos(a)*.3*k+.05*k,hy+Math.sin(a)*.3*k,0],[.04*k,.04*k,.04*k])}}
  else if(C.head==='skull'){B(PS,'#e8e0cc',[0,hy,0],[.3*k,.32*k,.3*k]);Gl(PS,G,[.12*k,hy+.03*k,.07*k],[.06*k,.06*k,.06*k]);Gl(PS,G,[.12*k,hy+.03*k,-.07*k],[.06*k,.06*k,.06*k])}
  else if(C.head==='void'){B(PS,'#050308',[0,hy,0],[.32*k,.36*k,.32*k]);Gl(PS,G,[.13*k,hy+.03*k,.07*k],[.04*k,.06*k,.04*k]);Gl(PS,G,[.13*k,hy+.03*k,-.07*k],[.04*k,.06*k,.04*k])}
  else{B(PS,C.c2,[0,hy,0],[.3*k,.34*k,.3*k]);B(PK,C.c1,[-.02*k,hy+.08*k,0],[.4*k,.5*k,.4*k]);Gl(PS,G,[.13*k,hy+.02*k,.07*k],[.05*k,.03*k,.05*k]);Gl(PS,G,[.13*k,hy+.02*k,-.07*k],[.05*k,.03*k,.05*k])}
  // Heiligenschein
  if(C.halo==='broken'){for(let i=0;i<5;i++){const a=i/5*Math.PI*2+.3;Gl(PB,G.map(v=>v*.6),[-.05*k,2.72*k+Math.sin(a)*.3*k,Math.cos(a)*.3*k],[.04*k,.16*k,.06*k],[a,0,0])}}
  else if(C.halo==='fire'){Gl(PTF,G,[-.05*k,2.72*k,0],[.65*k,.65*k,.65*k],[Math.PI/2+.25,0,.15]);for(let i=0;i<6;i++){const a=i/6*Math.PI*2;Gl(PK,G.map(v=>v*.7),[-.05*k,2.72*k+Math.sin(a)*.33*k,Math.cos(a)*.33*k],[.05*k,.2*k,.05*k],[a,0,0])}}
  else if(C.halo==='spikes'){for(let i=0;i<7;i++){const a=(i-3)*.32;B(PK,C.armor||C.c3,[-.08*k,2.6*k+Math.cos(a)*.3*k,Math.sin(a)*.3*k],[.04*k,.45*k,.04*k],[a,0,0])}}
  else if(C.halo!=='none')Gl(PTF,G,[-.05*k,2.72*k,0],[.62*k,.62*k,.62*k],[Math.PI/2+.25,0,.15]);
  // Waffe
  const wy=1.6*k,wz=.34*k;let muz=[.9*k,wy,wz];
  if(C.weap==='sword'){B(PB,'#2a2420',[.45*k,wy,wz],[.25*k,.06*k,.06*k]);B(PB,'#1a1414',[.95*k,wy+.18*k,wz],[.9*k,.1*k,.03*k],[0,0,.35]);Gl(PB,G,[.95*k,wy+.18*k,wz],[.85*k,.04*k,.035*k],[0,0,.35]);muz=[1.35*k,wy+.33*k,wz]}
  if(C.weap==='spear'){B(PC,C.armor||C.c3,[.45*k,wy,wz],[.04*k,2.3*k,.04*k],[0,0,-1.3]);Gl(PK,G,[1.58*k,wy+.3*k,wz],[.1*k,.4*k,.1*k],[0,0,-1.3]);muz=[1.7*k,wy+.33*k,wz]}
  if(C.weap==='scythe'){B(PC,'#2a2420',[.35*k,wy+.4*k,wz],[.04*k,2.2*k,.04*k],[0,0,-.2]);B(PK,'#c8c8d0',[.7*k,wy+1.4*k,wz],[.06*k,.9*k,.02*k],[0,0,-2]);Gl(PK,G,[.7*k,wy+1.38*k,wz],[.03*k,.85*k,.015*k],[0,0,-2]);muz=[.9*k,wy+1.3*k,wz]}
  if(C.weap==='orb'){Gl(PS,G,[.5*k,wy,0],[.3*k,.3*k,.3*k]);Gl(PTF,G.map(v=>v*.5),[.5*k,wy,0],[.5*k,.5*k,.5*k],[.4,0,.8]);muz=[.6*k,wy,0]}
  if(C.tendrils)for(let i=0;i<5;i++){const a=i/5*Math.PI*2;Gl(PC,G.map(v=>v*.5),[Math.cos(a)*.35*k,.35*k,Math.sin(a)*.35*k],[.03*k,.7*k,.03*k],[Math.sin(a)*.6,0,-Math.cos(a)*.6])}
  if(role==='hero')Gl(PTF,G.map(v=>v*.7),[-.1*k,2.35*k,0],[1.25*k,1.25*k,1.25*k],[Math.PI/2+.2,0,.1]);
  // Flügel
  const pairs=role==='heavy'||role==='hero'||C.six?3:2;
  for(let pi=0;pi<pairs;pi++)for(const sd of [-1,1]){const def={b:[],g:[]};const n=5,len=1.3*k*(pi===0?1:pi===1?.82:.62);
   for(let j=0;j<n;j++){const a=.35+j*(1.15/n)+pi*.25,l=len*(1-j*.09),c=[0,Math.cos(a)*l/2,sd*Math.sin(a)*l/2];
    if(C.wing==='blade'){def.b.push([PK,C.wc,c,[.06*k,l,.14*k],[sd*a,0,0]]);def.g.push([PB,G.map(v=>v*.35),[-.02*k,c[1]*1.04,c[2]*1.04],[.015*k,l*.85,.03*k],[sd*a,0,0]])}
    else if(C.wing==='bone'){def.b.push([PC,C.wc,c,[.04*k,l,.04*k],[sd*a,0,0]]);if(j%2)def.g.push([PB,G.map(v=>v*.25),c,[.01*k,l*.9,.18*k],[sd*a,0,0]])}
    else if(C.wing==='tatter'){def.b.push([PB,C.wc,c,[.04*k,l*(j%2?.7:1),.22*k],[sd*a,0,0]]);}
    else{def.b.push([PB,C.wc,c,[.05*k,l,.22*k],[sd*a,0,0]]);def.g.push([PB,G.map(v=>v*.3),[-.03*k,c[1]*1.04,c[2]*1.04],[.02*k,l*.9,.05*k],[sd*a,0,0]])}}
   L.push({def,x:-.22*k,y:(2-pi*.32)*k,z:sd*.12*k,ph:pi*.7,amp:.28,ax:'flap'})}
  return{body:{},top,L,muz,h:2.8*k,hover:1}}
 // Artillerie: dunkles Rad mit Augen / Dornen
 Gl(PS,G,[0,1.7*k,0],[.45*k,.45*k,.45*k]);B(PS,C.c1,[0,1.7*k,0],[.6*k,.6*k,.6*k]);
 for(let r=0;r<3;r++){const def={b:[[PTF,C.armor||C.c3,[0,0,0],[(1.5+r*.35)*k,(1.5+r*.35)*k,(1.5+r*.35)*k*1.4],[Math.PI/2+r*.9,r*.6,0]]],g:[]};for(let e=0;e<6;e++){const a=e/6*Math.PI*2,R=(1.5+r*.35)*k*.5;const v=new window.__G.THREE.Vector3(Math.cos(a)*R,Math.sin(a)*R,0).applyEuler(new window.__G.THREE.Euler(Math.PI/2+r*.9,r*.6,0));if(C.head==='eyes'||e%2)def.g.push([PS,G,[v.x,v.y,v.z],[.12*k,.12*k,.12*k]]);else def.b.push([PK,C.armor||C.c3,[v.x,v.y,v.z],[.08*k,.35*k,.08*k]])}L.push({def,x:0,y:1.7*k,z:0,ph:r*2,amp:0,ax:'spin'})}
 return{body:{},top,L,muz:[.6*k,1.7*k,0],h:2.8*k,hover:1}}
const CON={
 1:{name:'Gefallene',c1:'#120c10',c2:'#1e1418',c3:'#2a1a1e',armor:'#8a6a2a',glow:[3.4,.3,.1],head:'helm',halo:'broken',weap:'sword',wing:'feather',wc:'#0c0a0c'},
 2:{name:'Seraphim des Zorns',c1:'#e8dcc0',c2:'#c8b890',c3:'#8a6a3a',armor:'#c89a3a',glow:[3.4,1.4,.2],head:'eyes',halo:'fire',weap:'spear',wing:'feather',wc:'#f0c070',six:1},
 3:{name:'Racheengel',c1:'#3a3e46',c2:'#22252a',c3:'#5a5e66',armor:'#9aa0aa',glow:[3,3.2,3.6],head:'helm',halo:'spikes',weap:'spear',wing:'blade',wc:'#8a8e96'},
 4:{name:'Leere-Engel',c1:'#0a0610',c2:'#140c1e',c3:'#1e1028',glow:[2.2,.4,3.4],head:'void',halo:'broken',weap:'orb',wing:'tatter',wc:'#120a1a',tendrils:1},
 5:{name:'Knochenengel',c1:'#e0d6c0',c2:'#b8ad94',c3:'#2a2a30',glow:[.6,1.8,3.4],head:'skull',halo:'ring',weap:'scythe',wing:'bone',wc:'#e0d6c0',body:'bone'}};
window.__conceptName=()=>CON[window.__concept||1].name;
window.__defHook=(f,role,lo)=>{if(f!=='lu'||!['inf','hero','heavy','art'].includes(role))return null;return make(CON[window.__concept||1],role)};})();
