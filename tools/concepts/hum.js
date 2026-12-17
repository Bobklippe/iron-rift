/* Stahlbund – 5 brutale Konzepte (Vorschau). window.__concept = 1..5 */
(()=>{let PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF;
function make(C,role,lo){({PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF}=window.__G);
 const s={inf:1,hero:1.3,art:1.2,heavy:2.5}[role]||1;const L=[];const top={b:[],t:[],g:[]};const B=(...a)=>top.b.push(a),T=(...a)=>top.t.push(a),Gl=(...a)=>top.g.push(a);
 const P=(v,k=s)=>v.map(x=>x*k);
 // Beine
 const hipY=(C.leg||1.15)*s,lz=(C.stance||.2)*s;
 for(const sd of [-1,1]){const d={b:[],g:[],t:[]};const lb=(...a)=>d.b.push(a);
  const th=C.thin?.7:1;lb(PCP,C.c1,P([0,-.3,0]),P([.26*th,.32,.27*th]));lb(PS,C.c2,P([.06,-.62,0]),P([.22,.2,.24]));lb(PCP,C.c2,P([0,-.88,0]),P([.2*th,.26,.21*th]));lb(PB,C.c1,P([.1,-1.12,0]),P([.46,.15,.28]));
  if(C.spikes)lb(PK,C.c3,P([.2,-.62,0]),P([.07,.3,.07]),[0,0,-1.3]);if(C.coat)lb(PK,C.c1,P([-.02,-.38,0]),P([.42,.9,.42]));if(C.flesh)d.g.push([PS,C.glow,P([.12,-.3,0]),P([.08,.08,.08])]);
  L.push({def:d,x:0,y:hipY,z:sd*lz,ph:sd>0?0:Math.PI,amp:role==='heavy'?.35:.55,ax:'z',parent:'body'})}
 const y0=hipY;const torso=(C.torso||1)*s;
 // Rumpf
 B(PB,C.c2,[0,y0+.05*s,0],P([.34,.2,.5]));B(PTP,C.c1,[0,y0+.42*torso,0],[.7*torso,.65*torso,.78*torso]);B(PB,C.c1,[.16*s,y0+.48*torso,0],P([.28,.42,.52]),[0,0,-.15]);
 if(C.coat){B(PK,C.c1,[-.05*s,y0+.05*s,0],P([.95,1.3,.95]));B(PB,C.c2,[0,y0+.25*s,0],P([.4,.08,.6]))}
 if(C.cape){B(PB,C.c4||'#1a1414',[-.38*s,y0+.15*s,0],P([.06,1.5,.9]),[0,0,.08])}
 // Schultern
 const sy=y0+.7*torso;for(const sd of [-1,1]){const z=sd*.42*s;
  if(C.pauld==='big'){B(PS,C.c1,[0,sy,z],P([.5,.4,.5]));if(C.spikes){B(PK,C.c3,[0,sy+.3*s,z*1.15],P([.09,.45,.09]),[sd*.5,0,0]);B(PK,C.c3,[-.12*s,sy+.25*s,z*1.15],P([.08,.35,.08]),[sd*.4,0,.3])}}
  else if(C.pauld==='plate'){B(PB,C.c1,[0,sy,z],P([.46,.18,.42]),[sd*.3,0,0])}
  else B(PS,C.c2,[0,sy,z],P([.26,.24,.26]));
  B(PCP,C.c2,[.12*s,sy-.3*s,z*1.02],P([.13,.26,.13]),[0,0,-.6])}
 // Kopf
 const hy=sy+.28*s;
 if(C.head==='skull'){B(PHM,C.c1,[.02*s,hy+.08*s,0],P([.44,.5,.42]));B(PB,'#d8d0c0',[.2*s,hy,0],P([.12,.26,.3]));Gl(PB,C.glow,[.27*s,hy+.04*s,.08*s],P([.03,.05,.08]));Gl(PB,C.glow,[.27*s,hy+.04*s,-.08*s],P([.03,.05,.08]));B(PB,'#2a2422',[.26*s,hy-.1*s,0],P([.04,.03,.2]))}
 else if(C.head==='gas'){B(PHM,C.c3,[0,hy+.12*s,0],P([.56,.42,.56]));B(PS,C.c2,[.1*s,hy,0],P([.34,.34,.34]));Gl(PC,C.glow,[.24*s,hy+.04*s,.09*s],P([.1,.03,.1]),[0,0,Math.PI/2]);Gl(PC,C.glow,[.24*s,hy+.04*s,-.09*s],P([.1,.03,.1]),[0,0,Math.PI/2]);B(PC,C.c2,[.3*s,hy-.12*s,0],P([.12,.16,.12]),[0,0,Math.PI/2]);B(PC,'#3a3a30',[.05*s,hy-.2*s,.2*s],P([.05,.45,.05]),[1.2,0,.4])}
 else if(C.head==='hood'){B(PK,C.c4||C.c1,[-.02*s,hy+.12*s,0],P([.5,.75,.5]));B(PS,'#050404',[.1*s,hy+.02*s,0],P([.28,.3,.3]));Gl(PS,C.glow,[.2*s,hy+.05*s,.07*s],P([.05,.03,.05]));Gl(PS,C.glow,[.2*s,hy+.05*s,-.07*s],P([.05,.03,.05]))}
 else if(C.head==='eye'){B(PS,C.c1,[0,hy+.05*s,0],P([.34,.42,.34]));B(PB,C.c2,[.12*s,hy+.05*s,0],P([.12,.18,.3]));Gl(PS,C.glow,[.19*s,hy+.06*s,0],P([.09,.09,.09]))}
 else if(C.head==='flesh'){B(PS,'#8a3a30',[0,hy,0],P([.34,.38,.34]));B(PB,C.c1,[.06*s,hy+.16*s,0],P([.3,.12,.36]));Gl(PS,C.glow,[.17*s,hy+.04*s,.07*s],P([.06,.06,.06]));B(PB,'#e8dcc8',[.17*s,hy-.1*s,0],P([.04,.06,.18]));B(PC,'#4a4a4a',[-.15*s,hy,.12*s],P([.04,.4,.04]),[.8,0,.9])}
 T(PB,0,[.31*s,y0+.5*torso,0],P([.02,.08,.5]));T(PC,0,[0,sy-.1*s,.42*s],P([.32,.04,.32]));T(PC,0,[0,sy-.1*s,-.42*s],P([.32,.04,.32]));
 // Waffen
 const wy=y0+.45*torso,wz=.3*s;let muz=[1.2*s,wy,wz];
 const W=C.weap[role]||C.weap.inf;
 if(W==='rifle'){B(PB,C.c2,[.55*s,wy,wz],P([.95,.11,.12]));B(PB,C.c1,[.2*s,wy,wz],P([.32,.18,.14]));B(PB,C.c2,[.45*s,wy-.14*s,wz],P([.09,.22,.08]),[0,0,.25]);if(C.bayonet)B(PK,'#c8c8c8',[1.15*s,wy,wz],P([.04,.35,.04]),[0,0,-Math.PI/2]);muz=[1.08*s,wy,wz]}
 if(W==='saw'){B(PC,'#5a5a5a',[.5*s,wy,wz],P([.14,.4,.14]),[0,0,Math.PI/2]);B(PC8,'#9a9a9a',[.95*s,wy,wz],P([.75,.04,.75]),[Math.PI/2,0,0]);Gl(PTF,C.glow.map(v=>v*.35),[.95*s,wy,wz],P([.76,.76,.76]));muz=[1.1*s,wy,wz]}
 if(W==='flamer'){B(PC,C.c2,[.6*s,wy,wz],P([.1,.9,.1]),[0,0,Math.PI/2]);B(PC,'#6a4020',[-.42*s,y0+.6*torso,.16*s],P([.24,.7,.24]));B(PC,'#6a4020',[-.42*s,y0+.6*torso,-.16*s],P([.24,.7,.24]));Gl(PS,[3.4,1.2,.2],[1.08*s,wy,wz],P([.08,.08,.08]));muz=[1.1*s,wy,wz]}
 if(W==='axe'){B(PC,'#3a2a1a',[.35*s,wy+.2*s,wz],P([.05,1.6,.05]),[0,0,-.3]);B(PB,'#8a8a8a',[.62*s,wy+.88*s,wz],P([.5,.55,.04]),[0,0,-.3]);Gl(PB,C.glow,[.78*s,wy+.82*s,wz],P([.04,.5,.05]),[0,0,-.3]);muz=[.9*s,wy+.8*s,wz]}
 if(W==='blades'){for(const sd of [-1,1]){B(PB,'#b0b0b8',[.85*s,wy-.1*s,sd*wz],P([.9,.05,.08]),[0,0,-.15]);Gl(PB,C.glow,[.85*s,wy-.13*s,sd*wz],P([.8,.015,.09]),[0,0,-.15])}muz=[1.2*s,wy,wz]}
 if(W==='cannon'){B(PC,C.c2,[.7*s,wy,wz],P([.22,1.2,.22]),[0,0,Math.PI/2]);B(PB,C.c1,[.15*s,wy,wz],P([.5,.4,.36]));Gl(PC,C.glow,[1.31*s,wy,wz],P([.18,.02,.18]),[0,0,Math.PI/2]);muz=[1.35*s,wy,wz]}
 if(W==='gatling'){B(PC,C.c2,[.7*s,wy,wz],P([.3,1.1,.3]),[0,0,Math.PI/2]);for(let i=0;i<6;i++){const a=i/6*Math.PI*2;B(PC,'#3a3a3a',[1.1*s,wy+Math.cos(a)*.1*s,wz+Math.sin(a)*.1*s],P([.05,.5,.05]),[0,0,Math.PI/2])}B(PB,C.c1,[-.45*s,y0+.6*torso,0],P([.4,.6,.6]));muz=[1.4*s,wy,wz]}
 // Rückenaufbauten
 if(role==='art'){const k=C.artK||'mortar';if(k==='mortar'){B(PB,C.c2,[-.4*s,sy,0],P([.5,.6,.8]));B(PC,C.c1,[-.3*s,sy+.7*s,0],P([.36,1.3,.36]),[0,0,.35]);Gl(PC,C.glow,[-.07*s,sy+1.33*s,0],P([.3,.02,.3]),[0,0,.35]);muz=[0,sy+1.4*s,0]}
  else if(k==='rack'){for(let i=0;i<3;i++)for(let j=0;j<2;j++){B(PC,C.c2,[-.35*s,sy+.3*s+i*.22*s,(j-.5)*.3*s],P([.18,.7,.18]),[0,0,Math.PI/2-.6]);Gl(PS,C.glow,[-.05*s,sy+.5*s+i*.22*s,(j-.5)*.3*s],P([.06,.06,.06]))}muz=[0,sy+.8*s,0]}
  else if(k==='tank'){for(const sd of [-1,1]){B(PC,'#4a5a2a',[-.45*s,sy-.1*s,sd*.22*s],P([.32,1.2,.32]))}B(PC,C.c2,[-.3*s,sy+.6*s,0],P([.1,.8,.1]),[0,0,.8]);Gl(PS,[3.4,1.4,.2],[-.6*s,sy+.85*s,0],P([.1,.1,.1]));muz=[.9*s,wy,wz]}}
 if(C.back==='chim'){for(const sd of [-1,1]){B(PC,'#2a2624',[-.42*s,sy+.35*s,sd*.18*s],P([.12,.7,.12]));Gl(PS,C.glow,[-.42*s,sy+.72*s,sd*.18*s],P([.08,.04,.08]))}}
 if(C.back==='chains'){for(let i=0;i<5;i++)B(PTF,'#5a5a5a',[.05*s,sy-.3*s-i*.08*s,(i-2)*.12*s],P([.16,.16,.5]),[0,Math.PI/2,0])}
 if(C.back==='skulls'){for(const sd of [-1,0,1])B(PS,'#d8d0c0',[-.45*s,sy+.1*s+Math.abs(sd)*-.1*s,sd*.22*s],P([.15,.15,.15]))}
 if(C.back==='candles'){for(const sd of [-1,1]){B(PC,'#e8e0d0',[-.35*s,sy+.35*s,sd*.25*s],P([.05,.3,.05]));Gl(PK,[3.4,1.6,.4],[-.35*s,sy+.55*s,sd*.25*s],P([.04,.1,.04]))}}
 if(C.back==='arms'){for(const sd of [-1,1]){B(PCP,C.c2,[.05*s,y0+.3*torso,sd*.46*s],P([.07,.4,.07]),[sd*.4,0,-1]);B(PK,'#b0b0b8',[.5*s,y0+.12*torso,sd*.56*s],P([.04,.5,.04]),[sd*.3,0,-1.6])}}
 if(role==='hero'){T(PB,0,[-.4*s,y0+.4*s,0],P([.05,1.2,.8]),[0,0,.1]);if(C.crown)for(let i=-2;i<=2;i++)B(PK,C.c3,[0,hy+.38*s,i*.09*s],P([.04,.3,.04]),[i*.25,0,0])}
 return{body:{},top,L,muz,h:hy+.6*s}}
const CON={
 1:{name:'Eiserne Legion',c1:'#3a3d42',c2:'#1c1d20',c3:'#8a1a14',c4:'#2a0c0a',glow:[3.4,.3,.15],head:'skull',pauld:'big',spikes:1,torso:1.15,back:'chains',crown:1,weap:{inf:'rifle',hero:'axe',heavy:'gatling',art:'cannon'},artK:'rack'},
 2:{name:'Schlachthaus-Cyborgs',c1:'#6a6258',c2:'#2a2420',c3:'#9a9a9a',glow:[1,3.2,.4],head:'flesh',pauld:'plate',flesh:1,back:'chim',thin:0,weap:{inf:'saw',hero:'saw',heavy:'saw',art:'flamer'},artK:'mortar'},
 3:{name:'Gasmasken-Sturmtrupp',c1:'#4a4230',c2:'#24201a',c3:'#5a5a48',glow:[3.4,1.4,.3],head:'gas',pauld:'none',coat:1,bayonet:1,back:'none',weap:{inf:'rifle',hero:'flamer',heavy:'cannon',art:'flamer'},artK:'tank'},
 4:{name:'Henkersorden',c1:'#1a1616',c2:'#3a3434',c3:'#7a6a50',c4:'#0c0a0a',glow:[3.4,.2,.1],head:'hood',pauld:'plate',cape:1,back:'candles',crown:0,weap:{inf:'axe',hero:'axe',heavy:'axe',art:'cannon'},artK:'mortar'},
 5:{name:'Todesmaschinen',c1:'#16181c',c2:'#3a3e46',c3:'#8a8e96',glow:[3.4,.15,.1],head:'eye',pauld:'plate',thin:1,leg:1.45,stance:.16,torso:.9,back:'arms',weap:{inf:'blades',hero:'blades',heavy:'cannon',art:'gatling'},artK:'rack'}};
window.__conceptName=()=>CON[window.__concept||1].name;
window.__defHook=(f,role,lo)=>{if(f!=='hum'||!['inf','hero','heavy','art'].includes(role))return null;return make(CON[window.__concept||1],role,lo)};})();
