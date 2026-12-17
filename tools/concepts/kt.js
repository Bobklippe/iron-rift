/* Kh'tar – 5 brutale Insekten-Konzepte (Vorschau). window.__concept = 1..5 */
(()=>{let PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF;
function make(C,role){({PB,PC,PC8,PS,PK,PO,PCP,PTP,PHM,PTF}=window.__G);
 const s={inf:1,hero:1.45,art:1.3,heavy:2.3}[role]||1;const L=[];const top={b:[],t:[],g:[]};const B=(...a)=>top.b.push(a),T=(...a)=>top.t.push(a),Gl=(...a)=>top.g.push(a);const P=(v,k=s)=>v.map(x=>x*k);
 const by=(C.lift||.75)*s;
 // Beine (6 bzw. 4 bei aufrechten)
 const nl=C.upright?4:6;for(let i=0;i<nl;i++){const sd=i%2?1:-1,row=Math.floor(i/2),x=(nl===6?(.35-row*.35):(.15-row*.45))*s;const d={b:[]};const t=C.legT||.08;
  d.b.push([PC,C.c2,P([0,.08,sd*.3]),P([t,.7,t]),[sd*1.1,0,0]]);d.b.push([PS,C.c1,P([0,.3,sd*.6]),P([t*1.6,t*1.6,t*1.6])]);d.b.push([PC,C.c2,P([0,-.12,sd*.78]),P([t*.8,.9,t*.8]),[-sd*.35,0,0]]);d.b.push([PK,C.c3,P([0,-.62,sd*.9]),P([t*.9,.35,t*.9]),[Math.PI,0,0]]);if(C.spikes)d.b.push([PK,C.c3,P([0,.42,sd*.62]),P([.05,.3,.05]),[sd*-.6,0,0]]);
  L.push({def:d,x,y:by,z:sd*.12*s,ph:i*1.1,amp:.35,ax:'y',parent:'body'})}
 // Hinterleib
 const ab=C.abd||1;B(PS,C.c1,[-.75*s,by+.15*s,0],P([1.1*ab,.7*ab,.75*ab]));if(C.stripes)for(let i=0;i<3;i++)B(PS,C.c3,[(-.5-i*.28)*s,by+.17*s,0],P([.2,.62*ab,.66*ab]));
 if(C.sacs)for(let i=0;i<4;i++)Gl(PS,C.glow.map(v=>v*.45),[(-.6-(i%2)*.4)*s,by+(.38+(i>>1)*.1)*s,((i%2)-.5)*.4*s],P([.28,.28,.28]));
 if(C.stinger){B(PK,C.c3,[-1.42*s,by+.3*s,0],P([.14,.6,.14]),[0,0,1.9]);Gl(PS,C.glow,[-1.68*s,by+.4*s,0],P([.07,.07,.07]))}
 // Thorax
 if(C.upright){B(PCP,C.c1,[.05*s,by+.55*s,0],P([.28,.5,.28]),[0,0,-.25]);}else B(PS,C.c2,[0,by+.12*s,0],P([.62,.45,.5]));
 if(C.shell){B(PS,C.c1,[-.1*s,by+.35*s,0],P([1.3,.6,.95]));if(C.horn)B(PK,C.c3,[.62*s,by+.6*s,0],P([.16,.9,.16]),[0,0,-1.1])}
 // Kopf
 const hx=(C.upright?.32:.55)*s,hy=by+(C.upright?1.05:.25)*s;
 if(C.head==='mantis'){B(PK,C.c1,[hx,hy,0],P([.34,.36,.5]),[0,0,-Math.PI/2]);Gl(PS,C.glow,[hx+.02*s,hy+.06*s,.16*s],P([.1,.12,.1]));Gl(PS,C.glow,[hx+.02*s,hy+.06*s,-.16*s],P([.1,.12,.1]));B(PC,C.c3,[hx+.1*s,hy+.25*s,.08*s],P([.02,.5,.02]),[.4,0,-.5]);B(PC,C.c3,[hx+.1*s,hy+.25*s,-.08*s],P([.02,.5,.02]),[-.4,0,-.5])}
 if(C.head==='maw'){B(PS,C.c1,[hx,hy,0],P([.42,.38,.4]));for(const sd of [-1,1]){B(PK,C.c3,[hx+.3*s,hy-.05*s,sd*.12*s],P([.07,.4,.07]),[sd*.5,0,-Math.PI/2+.3*sd*0]);B(PK,'#e8dcc0',[hx+.22*s,hy-.15*s,sd*.05*s],P([.03,.14,.03]),[0,0,Math.PI])}Gl(PS,C.glow,[hx+.15*s,hy+.12*s,0],P([.08,.05,.22]))}
 if(C.head==='long'){B(PCP,C.c1,[hx-.1*s,hy+.12*s,0],P([.22,.45,.2]),[0,0,1.25]);Gl(PB,C.glow,[hx+.15*s,hy,0],P([.03,.05,.16]));B(PB,'#d8d0c0',[hx+.34*s,hy-.08*s,0],P([.12,.04,.08]))}
 if(C.head==='horned'){B(PS,C.c2,[hx,hy,0],P([.36,.3,.34]));B(PK,C.c3,[hx+.25*s,hy+.25*s,0],P([.12,.6,.12]),[0,0,-.7]);for(const sd of [-1,1])B(PK,C.c3,[hx,hy+.15*s,sd*.18*s],P([.06,.35,.06]),[sd*.6,0,-.3]);Gl(PS,C.glow,[hx+.15*s,hy+.03*s,.12*s],P([.05,.05,.05]));Gl(PS,C.glow,[hx+.15*s,hy+.03*s,-.12*s],P([.05,.05,.05]))}
 if(C.head==='skull'){B(PS,'#e8e0cc',[hx,hy,0],P([.34,.32,.32]));Gl(PS,C.glow,[hx+.12*s,hy+.04*s,.09*s],P([.07,.07,.07]));Gl(PS,C.glow,[hx+.12*s,hy+.04*s,-.09*s],P([.07,.07,.07]));B(PK,'#e8e0cc',[hx+.2*s,hy-.14*s,0],P([.1,.2,.1]),[0,0,Math.PI])}
 // Arme
 const ay=C.upright?by+.85*s:by+.3*s,ax=(C.upright?.25:.5)*s;let muz=[hx+.4*s,hy,0];
 if(C.arms==='scythe')for(const sd of [-1,1]){B(PC,C.c2,[ax+.12*s,ay,sd*.2*s],P([.06,.5,.06]),[0,0,-.6]);const bg=C.big||1;B(PCP,C.c2,[ax+.3*s,ay+.32*s,sd*.22*s],P([.07,.35,.07]),[0,0,-.5]);B(PK,C.c3,[ax+.62*s,ay+.05*s,sd*.22*s],P([.1,1.15*bg,.035]),[0,0,2.5]);Gl(PK,C.glow.map(v=>v*.5),[ax+.6*s,ay+.03*s,sd*.24*s],P([.03,1.05*bg,.02]),[0,0,2.5])}
 if(C.arms==='claws')for(const sd of [-1,1]){B(PCP,C.c2,[ax+.2*s,ay,sd*.28*s],P([.1,.3,.1]),[0,0,-1.2]);B(PK,C.c3,[ax+.55*s,ay,sd*.33*s],P([.1,.4,.1]),[0,sd*.2,-1.5]);B(PK,C.c3,[ax+.5*s,ay-.08*s,sd*.22*s],P([.07,.3,.07]),[0,-sd*.3,-1.6])}
 if(C.arms==='tentacles')for(let i=0;i<4;i++){const sd=i%2?1:-1;B(PCP,C.c3,[ax+.25*s,ay-.05*s*i,sd*(.15+.08*i)*s],P([.06,.45,.06]),[sd*.3,0,-1.2-i*.1]);Gl(PS,C.glow,[ax+.55*s,ay-.12*s-.05*s*i,sd*(.18+.1*i)*s],P([.05,.05,.05]))}
 if(C.wings)for(const sd of [-1,1]){const d={b:[[PS,C.wc||'#d8d0c0',P([-.45,.05,sd*.42]),P([1.1,.02,.32]),[0,sd*.55,0]],[PS,C.wc||'#d8d0c0',P([-.55,.0,sd*.3]),P([.8,.02,.22]),[0,sd*.95,0]]],g:[[PC,C.glow.map(v=>v*.3),P([-.45,.06,sd*.42]),P([.02,1,.02]),[0,sd*.55,Math.PI/2]]]};L.push({def:d,x:0,y:by+.45*s,z:0,ph:sd>0?0:Math.PI,amp:.5,ax:'flap'})}
 T(PS,0,[-.2*s,by+.3*s,0],P([.38,.12,.6]));
 if(role==='art'){for(let i=0;i<3;i++){Gl(PS,C.glow,[(-.55-i*.22)*s,by+.85*s,(i-1)*.25*s],P([.3,.4,.3]))}B(PC,C.c3,[-.4*s,by+.65*s,0],P([.2,.6,.2]),[0,0,.4]);muz=[-.2*s,by+1.2*s,0]}
 if(role==='heavy'&&C.horn!==0){B(PK,C.c3,[.2*s,by+.75*s,.3*s],P([.1,.6,.1]),[.4,0,-.4]);B(PK,C.c3,[.2*s,by+.75*s,-.3*s],P([.1,.6,.1]),[-.4,0,-.4])}
 if(role==='hero'){for(let i=0;i<5;i++)B(PK,C.c3,[(-.1-i*.18)*s,by+(.75-i*.04)*s,0],P([.06,.4,.06]),[0,0,.3]);for(let i=0;i<5;i++)B(PK,C.c3,[hx-.05*s,hy+.25*s,(i-2)*.1*s],P([.05,.35,.05]),[(i-2)*.3,0,.2])}
 return{body:{},top,L,muz,h:hy+.5*s}}
const CON={
 1:{name:'Klingenbrut',c1:'#1a0c0a',c2:'#3a1410',c3:'#b8a890',glow:[3.4,.2,.1],head:'mantis',upright:1,arms:'scythe',big:1.3,spikes:1,lift:.7,abd:.9},
 2:{name:'Parasitenschwarm',c1:'#5a4a3a',c2:'#2a2018',c3:'#8a6a5a',glow:[1.2,3.4,.3],head:'maw',arms:'tentacles',sacs:1,abd:1.35,lift:.55,legT:.1},
 3:{name:'Panzerkäfer-Horde',c1:'#3a2a10',c2:'#1a1208',c3:'#c89030',glow:[3.4,1.8,.2],head:'horned',arms:'claws',shell:1,horn:1,lift:.6,legT:.11,stripes:0},
 4:{name:'Knochenwespen',c1:'#d8ccb0',c2:'#5a1010',c3:'#e8e0cc',glow:[3.4,.3,.2],head:'skull',arms:'claws',wings:1,stinger:1,stripes:1,lift:.95,legT:.06,wc:'#4a0e0c'},
 5:{name:'Tiefenbrut',c1:'#0c0c10',c2:'#1a1a22',c3:'#3a3a48',glow:[.4,1.6,3.4],head:'long',arms:'scythe',big:.9,upright:1,spikes:1,stinger:1,lift:.8,legT:.07}};
window.__conceptName=()=>CON[window.__concept||1].name;
window.__defHook=(f,role,lo)=>{if(f!=='kt'||!['inf','hero','heavy','art'].includes(role))return null;return make(CON[window.__concept||1],role)};})();
