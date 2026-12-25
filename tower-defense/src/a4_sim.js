/* ========== ARENA: simulation ========== */
const entG=new THREE.Group();scene.add(entG);
const rocketPool=[];function rocketMesh(){let m=rocketPool.pop();if(!m){m=new THREE.Group();P(Cy(.13,.13,.9,6),MT.white,0,0,0,m).rotation.z=Math.PI/2;P(Sp(.18,6,4),MT.eOr,-.5,0,0,m)}if(window.HDX)HDX.rocket(m);entG.add(m);return m}
const addMat=c=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.8),transparent:true,opacity:.85,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false,side:THREE.DoubleSide});
const HWF={st:{n:'Strahlgewehr',ty:'E',dmg:44,rate:.7,range:175},kt:{n:'Sensenklauen',ty:'T',dmg:44,rate:.45,range:50,cleave:55},sk:{n:'Flammenwerfer',ty:'F',dmg:13,rate:.12,range:115,cone:1},
 ar:{n:'Nadelharfe',ty:'T',dmg:40,rate:.55,range:155,slow:.4,thorn:1,tc:'#c880ff'},lu:{n:'Funkenzepter',ty:'E',dmg:32,rate:.6,range:165,chain:2,bolt:1,fc:'#ffd040'}};
/* Handwaffen des Stahlbunds: Fernschuss, Mittelstrecke, Nahkampf */
const HWS={rifle:HWF.st,gat:{n:'Rotationskanone',ty:'K',dmg:7.6,rate:.1,range:140},blade:{n:'Plasmaklinge',ty:'F',dmg:62,rate:.75,range:58,cleave:60,hpm:1.35}},HWK=['rifle','gat','blade'];
/* Handwaffen der Koenigin: Nahkampf mit Lebensraub, Fernschuss mit Durchschlag, aetzender Kegel */
Object.assign(HWS,{klaue:HWF.kt,dorn:{n:'Dornenwerfer',ty:'K',dmg:23,rate:.36,range:160,thorn:1,pierce:2},schlund:{n:'Säureschlund',ty:'T',dmg:11.5,rate:.13,range:105,cone:1,slow:.2,fc:'#a8ff30'}});
/* Handwaffen des Haeuptlings: Flammenkegel, schwere Zweihandaxt (haelt mehr aus), Moerser mit Flaechenschaden */
Object.assign(HWF.sk,{n:'Drachenschlund'});Object.assign(HWS,{flamm:HWF.sk,spalter:{n:'Knochenspalter',ty:'K',dmg:70,rate:.95,range:60,cleave:68,hpm:1.15},schaedel:{n:'Schädelmörser',ty:'F',dmg:38,rate:1,range:165,splash:46,lob:1}});
/* Handwaffen der Matriarchin: Giftnadeln, Doppelsichel, Netze. Alles verlangsamt, dafuer etwas weniger Schaden */
Object.assign(HWS,{harfe:HWF.ar,spindel:{n:'Schicksalsspindel',ty:'K',dmg:52,rate:.62,range:58,cleave:64,slow:.3,hpm:1.12},netz:{n:'Netzwerfer',ty:'T',dmg:30,rate:.95,range:145,splash:52,slow:.55,lob:1}});
/* Handwaffen des Aion: Kettenblitz, Lichtsense, Lichtkugeln mit Flaechenschaden */
Object.assign(HWS,{funke:HWF.lu,sense:{n:'Sonnensense',ty:'F',dmg:58,rate:.7,range:62,cleave:68,hpm:1.12},prisma:{n:'Singularitätslinse',ty:'E',dmg:36,rate:1,range:158,splash:50,slow:.2,lob:1}});
/* wechselbare Handwaffen je Volk (erste = Startwaffe) */
const HWA={st:HWK,kt:['klaue','dorn','schlund'],sk:['flamm','spalter','schaedel'],ar:['harfe','spindel','netz'],lu:['funke','sense','prisma']},HWD={rifle:'Distanz',gat:'mittlere Distanz',blade:'Nahkampf',klaue:'Nahkampf, heilt',dorn:'Distanz, durchschlägt',schlund:'Kegel, verlangsamt',flamm:'Flammenkegel',spalter:'Nahkampf, trifft breit',schaedel:'Distanz, Flächenschaden',harfe:'Distanz, verlangsamt',spindel:'Nahkampf, verlangsamt',netz:'Flächenschaden, fesselt',funke:'Distanz, springt über',sense:'Nahkampf, trifft breit',prisma:'Flächenschaden, bremst'},hwOf=p=>HWA[p.fac]?p.hw||HWA[p.fac][0]:null;
const ABL={st:{n:'Waffensalve',d:'Je Handwaffe eine andere: Sonnenlanze (Strahlgewehr), Kugelhagel (Rotationskanone) oder Zerstörungstornado (Plasmaklinge). Fahrzeuge mit Bordkanone feuern Raketen.'},kt:{n:'Brutsalve',d:'Je Handwaffe eine andere: Sensentanz (Sensenklauen), Fressschwarm (Dornenwerfer) oder Todesschrei (Säureschlund). Dabei schlüpfen immer 3 Schwarmkrieger. Reittiere mit eigener Waffe schleudern Säurekugeln.'},sk:{n:'Kriegsschrei',d:'Je Handwaffe eine andere Salve: Feuersturm (Drachenschlund), Erdspalter (Knochenspalter) oder Totenregen (Schädelmörser). Dabei brüllt Grath: Eigene Einheiten in der Nähe heilen 20 % und machen 6 s lang +50 % Schaden. Reittiere mit eigener Waffe schleudern brennende Schädel.'},
 ar:{n:'Großes Netz',d:'Je Handwaffe eine andere Salve: Schicksalsfäden (Nadelharfe), Seidenwirbel (Schicksalsspindel) oder Weltennetz (Netzwerfer). Dabei werden alle Feinde im Umkreis verlangsamt und vergiftet. Reittiere mit eigener Waffe schleudern Netze.'},lu:{n:'Blitzsturm',d:'Je Handwaffe eine andere Salve: Himmelszorn (Funkenzepter), Lichtsprung (Sonnensense) oder Schwarze Sonne (Singularitätslinse). Zum Auftakt springt ein Blitz über bis zu 6 Feinde. Reittiere mit eigener Waffe schleudern Lichtkugeln.'}};
const tStats=tw=>{const A=AT[tw.type],F=FA[tw.fac],s={ty:F.ty[tw.type]||'K',dmg:A.dmg,range:A.range,rate:A.rate,splash:A.splash||0,slow:A.slow||0,air:A.air||0,ramp:A.ramp||0,chain:0};
 s.dmg*=Math.pow(1.45,tw.lvl-1)*F.td*(1+.12*(tw.mk||0));if(tw.type==='art'){s.ty=F.ty.roc;s.air=0}s.range*=(1+.08*(tw.lvl-1))*F.tr;if(tw.br===0)s.dmg*=1.7;if(tw.br===1){s.range*=1.2;s.rate*=.72;s.ramp*=1.4;if(tw.type==='las')s.chain=2}if(tw.rad)s.range*=1.15;s.max=({wal:1500,cmp:620,art:460}[tw.type]||420)*Math.pow(1.4,tw.lvl-1)*(tw.br!=null?1.3:1)*(1+.12*(tw.mk||0));s.fs=F.slow||0;return s};
/* nur Einheimische fliegen; `air` bei Volkstruppen heisst: trifft Flieger */
const flies=u=>!!u.t.fl||(u.own<0&&!!u.t.air);
/* Fern- und Nahkampf: fm/nm = Schadensfaktor, mel = Nahkampfabstand, ch = stuermt lieber in den Nahkampf */
const inMel=(u,tg)=>!!(u.t.mel&&hyp(tg.x-u.x,tg.y-u.y)-tR(tg)<=u.t.mel);
const uStats=(fk,tl)=>{const U=FA[fk].u,F=FA[fk];return{n:U.n,m:U.m,hp:U.hp*Math.pow(1.22,tl)*F.uhp,dmg:U.dmg*Math.pow(1.2,tl),rate:U.rate,rng:U.rng,sp:U.sp,ty:U.ty,wk:U.wk,air:U.air||0,r:11,b:6+2*tl,slow:(U.slow||0)+(F.slow||0),bb:F.sb,mel:U.mel,fm:U.fm,nm:U.nm,ch:U.ch,bio:fk==='lu'?null:fk==='st'?'r':'g',g:fk==='kt'?'t':fk==='sk'?'s':fk==='ar'?'h':fk==='lu'?'w':'o',fly:fk==='lu'}};
const JN={st:'Belagerungs-Mech',kt:'Brutkoloss',sk:'Sumpfhydra',ar:'Brutmutter',lu:'Sternenkern'};
const jugStats=(fk,tl)=>{const s=uStats(fk,tl);return{...s,n:JN[fk],hp:s.hp*7*FA[fk].j.k,dmg:s.dmg*2.4*FA[fk].j.k,rate:s.rate*1.3,sp:s.sp*.62,r:24,b:40+8*tl,jug:1,mel:36,...FA[fk].j}};
/* Flieger und Heiler: gleiche Grundwerte fuer alle Voelker, dazu je eine kleine Eigenart (hp, dmg, sp, Reichweite) */
const SPC={st:{fl:'Abfangjäger',md:'Kampfpriester',f:[1,.95,1,95]},kt:{fl:'Libelle',md:'Leuchtkäfer',f:[.88,1,1.15,80]},sk:{fl:'Flugechse',md:'Knochenschamane',f:[1.08,.95,.92,80]},ar:{fl:'Spinnendrohne',md:'Seidenpflegerin',f:[1,.88,1,85]},lu:{fl:'Lichtschwinge',md:'Lichtweber',f:[.88,1.12,1,88]}};
const cStats=(fk,tl,c)=>{const s=uStats(fk,tl),q=SPC[fk],f=q.f,h=Math.pow(1.22,tl),m=Math.pow(1.2,tl);return c==='fl'?{...s,n:q.fl,cls:c,fl:1,air:1,fly:0,hp:72*h*f[0],dmg:9*m*f[1],rate:.8,sp:92*f[2],rng:f[3],mel:0,fm:1,nm:1,ch:0,bb:.6,r:9,b:8+2*tl,slow:fk==='ar'?.2:0}
 :{...s,n:q.md,cls:c,md:1,hp:88*h,dmg:0,heal:9*m,rate:1,rng:0,mel:0,ch:0,sp:Math.min(s.sp,62),r:10,b:10+2*tl,hv:fk==='kt'?3:0}};
/* wen heilt der Heiler? der Verletzteste in Reichweite */
const HLR=125;function patient(u){let b=null,bs=.985;for(const v of G.un){if(v===u||!v.alive||!(v.own===u.own||(u.own>=0&&v.own>=0&&ally(u.own,v.own)))||v.t.md&&v.hp>v.max*.6)continue;const q=v.hp/v.max;if(q<bs&&hyp(v.x-u.x,v.y-u.y)<HLR){bs=q;b=v}}return b}
const heroStats=(p)=>{const b=heroStats0(p),V=p.veh&&p.veh.on?VD(p):null;if(!V)return b;const m=1+.1*(p.hero.lvl-1);return V.w?{...b,sp:b.sp*V.sp,w:V.w,dmg:V.w.dmg*m*(sk(p,'a')>=1?1.15:1),rate:V.w.rate*(sk(p,'a')>=2?.8:1),rng:V.w.range,ty:V.w.ty}:{...b,sp:b.sp*V.sp}};
const heroStats0=(p)=>{const h=p.hero,F=FA[p.fac],w=HWS[hwOf(p)]||HWF[p.fac],m=1+.1*(h.lvl-1);return{n:F.hero,hp:900*F.hhp*(w.hpm||1)*(1+.1*(h.lvl-1))*(sk(p,'s')>=1?1.2:1),dmg:w.dmg*m*(sk(p,'a')>=1?1.15:1),rate:w.rate*(sk(p,'a')>=2?.8:1),rng:w.range,sp:125*(sk(p,'m')>=1?1.2:1),ty:w.ty,wk:null,air:1,r:20,b:60,w,extra:has3(p,'a',0)?1:0,sb:has3(p,'a',1)?1.6:1,exe:sk(p,'a')>=4?1.5:1,arm:sk(p,'s')>=4?.75:1}};
const SKT=[{k:'a',n:'Angriff',c:'#ff6a3a',s:[['Scharfschütze','+15 % Waffenschaden'],['Schnellfeuer','+25 % Feuerrate'],[['Durchschlag','Trifft ein weiteres Ziel'],['Gebäudebrecher','+60 % gegen Türme und Gebäude']],['Exekution','+50 % Schaden gegen Gegner unter 30 % Leben']]},
 {k:'s',n:'Überleben',c:'#5aff8a',s:[['Panzerplatten','+20 % Leben'],['Nanoheilung','Regeneriert 2 % Leben pro Sekunde außer Gefecht'],[['Schnelle Rückkehr','Respawn 35 % schneller'],['Notschild','Unter 30 % Leben 4 s lang −60 % Schaden']],['Schildgenerator','−25 % erlittener Schaden']]},
 {k:'m',n:'Taktik',c:'#5ae0ff',s:[['Sprintservos','+20 % Lauftempo'],['Überladung','Spezialfähigkeit lädt 30 % schneller'],[['Teleport','Sprung an einen sichtbaren Ort (alle 25 s)'],['Kommandeur','Truppen in der Nähe +25 % Schaden']],['Beutejäger','+20 % Schrott aus allen Abschüssen']]}];
/* Fraktions-Ast: verbessert die Spezialfähigkeit (3 Stufen, ohne Abzweigung) */
const SKF={st:[['Überladung','Salve dauert 30 % länger'],['Brandkern','+40 % Salvenschaden'],['Entfesselt','20 % mehr Radius und Breite']],
 kt:[['Große Brut','Bei jeder Salve schlüpfen 5 statt 3 Krieger'],['Zähe Brut','Krieger bleiben 35 statt 20 s'],['Elitebrut','Krieger mit +40 % Leben und Schaden']],
 sk:[['Weiter Schrei','Reichweite 360 statt 260'],['Blutdurst','Heilt 35 % statt 20 %'],['Kriegsrausch','Schadensbonus 10 statt 6 s']],
 ar:[['Weites Netz','Reichweite 320 statt 230'],['Nervengift','90 statt 40 Giftschaden'],['Klebfäden','Gegner zusätzlich 1,5 s betäubt']],
 lu:[['Kettenreaktion','Auftaktblitz springt 9 statt 6 Mal'],['Überspannung','Auftaktblitz: 70 statt 45 Schaden'],['Weiter Bogen','Sprungweite 360 statt 260']]};
const sk=(p,b)=>p.sk[b]||0,fkOfS=(p,b)=>p.fk&&p.fk[b]!=null?p.fk[b]:-1,has3=(p,b,i)=>sk(p,b)>=3&&fkOfS(p,b)===i,skMax=b=>b==='f'?3:4;
function learn(p,b,f){if(p.pts<=0||sk(p,b)>=skMax(b))return false;if(b!=='f'&&sk(p,b)===2){if(f!==0&&f!==1)return false;(p.fk||(p.fk={}))[b]=f}p.pts--;p.sk[b]=sk(p,b)+1;const h=p.hero,m=h.hp/h.max;h.t=heroStats(p);h.max=h.t.hp;h.hp=h.max*m;return true}
function gainXP(pi,n,why){if(pi<0)return;const p=G.pl[pi],h=p.hero;p.st.xp+=n;h.xp+=n;let need=80+h.lvl*70;while(h.xp>=need&&h.lvl<12){h.xp-=need;h.lvl++;p.pts++;const m=h.hp/h.max;h.t=heroStats(p);h.max=h.t.hp;h.hp=Math.min(h.max,h.max*m+h.max*.3);need=80+h.lvl*70;
 ftx(pi,{x:h.x,y:h.y,h:9,s:'STUFE '+h.lvl+' · +1 SKILLPUNKT',c:'#5ae0ff',l:2});say(pi,'Stufe '+h.lvl+'! Skillpunkt im Heldenmenü verteilen (Taste K).');hint(pi,'a_skill');if(pi===G.me)sparks(h.x,h.y,3,40,'#5ae0ff',10,.8,.8)
 if(p.ai){const o=['a','s','m','f'].filter(b=>sk(p,b)<skMax(b));const b=o.sort((x,y)=>sk(p,x)-sk(p,y))[p.i%2&&o.length>1?1:0];if(b)learn(p,b,(p.i+b.charCodeAt(0))%2)}}}
const respT=p=>Math.min(60,20+3*p.hero.lvl)*(has3(p,'s',0)?.65:1);
function spawnPts(pi){const p=G.pl[pi],o=[];if(p.alive)o.push({n:'Basis',x:p.base[0],y:p.base[1]});for(const q of L.ops)if(q.st==='on'&&q.own===pi)o.push({n:q.name,x:q.x,y:q.y,op:q});return o}
function respawn(p,pt){const h=p.hero;h.alive=1;h.hp=h.max;h.ready=0;const a=R(0,6.28);h.x=pt.x+Math.cos(a)*70;h.y=pt.y+Math.sin(a)*70;h.hx=h.x;h.hy=h.y;h.order=0;h.tg=null;h.obj.visible=true;if(p.i===G.me){$('resp').style.display='none';G.resp=0}if(NETFX)netEv(['z',Math.round(h.x),Math.round(h.y),p.i])}
let PLN=['Du','KI Nord','KI Ost','KI Süd'];
function newArena(cfg){const team=cfg.mode==='team'?[0,0,1,1]:cfg.mode==='coop'?[0,0,0,0]:[0,1,2,3];setOWN(cfg.me||0,team);for(const k in FMC)delete FMC[k];buildArena(cfg.map);while(entG.children.length)entG.remove(entG.children[0]);
 G={cfg,mode:cfg.mode,me:cfg.me||0,net:cfg.net||0,team,pl:[],un:[],tw:[],pr:[],fx:[],tx:[],fire:[],strikes:[],t:0,spd:1,pause:false,over:false,shake:0,badges:[],vs:[],eid:0,sel:null,pick:null,orbMode:false,hiveW:0,hiveT:30,aiT:0,offT:0,ctl:{mx:0,my:0,ax:0,ay:0,fire:false,aim:false},ended:false};
 L.cen.max=cfg.mode==='coop'?45000:4200;L.cen.hp=L.cen.max;L.cen.st='hive';L.cen.own=-1;
 cfg.slots.forEach((s,i)=>{const hum=s.hum!=null?!!s.hum:i===0;const p={i,fac:s.fac,ai:!hum,rc:hum&&i!==G.me,name:String(s.n||FA[s.fac].n).slice(0,16),ctl:{mx:0,my:0,ax:0,ay:0,fire:false,aim:false},scrap:320,xen:0,hp:3000,max:3000,alive:1,base:BASES[i],tl:0,sqT:6+i*.7,split:{},acc:{},focus:null,orbCd:20,abCd:8,kills:0,place:0,pers:i%2,aiT:i*.25,buf:0,sk:{},pts:0,bl:0,rs:{h:0,w:0,n:0,e:0},st:{kills:0,xp:0,tb:0,td:0,op:0,bd:0,deaths:0}};
  p.veh=garInit({},VEHF[p.fac],TESTALL&&hum?5:1);if(!hum&&p.fac!=='st'&&HWA[p.fac])p.hw=HWA[p.fac][Math.random()*3|0];G.pl.push(p);p.hero=mkHero(p)});G.ownSites=[];
 for(let i=0;i<4;i++){const o=L.bobj[i];if(G.pl[i]){styleBase(i,G.pl[i].fac);baseHD(i)}o.getObjectByName('core').visible=true;o.getObjectByName('ruin').visible=false}
 for(const o of L.ops){o.lv=0;o.sh=0;if(!o.c){o.st='site';o.own=-1;o.hp=0}setOpVis(o)}
 for(const v of L.veins){v.dr=null;v.seen=0;v.obj=mkVein(v.rich);V3(v.x,v.y,0,v.obj.position);entG.add(v.obj)}
 if(window.HDX)needPk(facPk());hideAll();for(const id of['top','bot','heroP','mini','pstrip'])$(id).style.display='';$('bSpd').style.display=G.net?'none':'';$('bPau').style.display=G.net?'none':'';cam.z=1;cam.ox=cam.oz=0;const h=G.pl[G.me].hero;cam.tx=WX(h.x);cam.tz=WZ(h.y);updHud();
 toast(L.n+' – halte deine Basis, nimm die Mitte, sei der Letzte!',4500);setTimeout(()=>G&&tip('a_intro','a_fac_'+G.pl[G.me].fac,'a_lanes','a_build','a_mark','a_stick','a_troops','a_hive'),600)}
function bodyObj(own,t,hero,code){const fk=own>=0?G.pl[own].fac:null;if(hero)return makeHeroModel(fk,own);if(window.HDX){if(own<0&&code){const h=HDX.enemy(code);if(h)return h}if(fk==='st'&&!t.jug){const h=t.md?HDX.troop('md'):t.gd&&HDX.troop('guard')||HDX.troop(t.fl?'air':'inf');if(h)return h}if(fk){const h=HDX.unit(fk,t.jug?'jug':t.cls||(t.gd?'guard':null));if(h)return h}}return(own>=0&&rtsUnit(fk,t.jug?'titan':t.fl?'scout':t.md?'sup':'inf',OWNC[own],tplH(t.m)*(t.jug?1.1:t.fl?.8:1.05)))||cloneT(t.m)}
function unitObj(own,t,hero,code){const o=bodyObj(own,t,hero,code),foe=hostile(own,G.me);return markUnit(o,own<0?NPCC:OWNC[own],foe?'foe':hero?'hero':'fr',(hero?26:t.r*(t.jug?1.05:1.25))/(hero?SC*1.2:9)*1.12,flies({t,own})?-.4:.16)}
function mkUnit(own,t,x,y,extra){const o=unitObj(own,t,extra&&extra.hero,extra&&extra.code);entG.add(o);const u={id:++G.eid,own,t,x,y,a:0,hp:t.hp,max:t.hp,e:-1,dir:1,d:0,off:R(-13,13),alive:1,cd:R(0,.5),re:0,tg:null,free:0,mode:'path',walk:R(0,6),slow:0,slowT:0,stun:0,cor:0,buffT:0,obj:o,vis:false,...extra};G.un.push(u);return u}
function mkHero(p){const t0={n:'',hp:900,dmg:1,rate:1,rng:100,sp:125,ty:'K',wk:null,air:1,r:20,b:60};const[bx,by]=p.base,a=Math.atan2(HIVE.y-by,HIVE.x-bx);
 const h=mkUnit(p.i,t0,bx+Math.cos(a)*90,by+Math.sin(a)*90,{hero:1,mode:'hero',lvl:1,xp:0,rt:0,hx:null,hy:null});p.hero=h;h.t=heroStats(p);h.hp=h.max=h.t.hp;h.hx=h.x;h.hy=h.y;return h}
function startEdge(u,n){const e=chooseEdge(u.own,n,-1);if(e<0){u.e=-1;return}u.e=e;u.dir=EDGES[e].a===n?1:-1;u.d=0;u.from=n}
function epos(u){const p=L.edges[u.e].p,dd=u.dir>0?u.d:p.total-u.d;const r=posOn(p,dd);if(u.dir<0)r[2]+=Math.PI;return r}
// route choice at node n
function defW(own,n,e){const t=other(e,n),pl=G.pl[own];
 if(t<4){if(ally(t,own))return 0;return G.pl[t].alive?100:5}
 if(n<4)return EDGES[e].k==='lane'?100:0; // from a base: main lane by default
 if(t===4)return n===5+own?100:20; // own junction → centre
 if(n===4){const j=t-5;if(t>=5&&t<=8){if(ally(j,own))return 0;return G.pl[j].alive?100:0}}
 if(t>=5&&t<=8){const j=t-5;return ally(j,own)?0:G.pl[j].alive?30:0}
 return 0}
function splitW(own,n){const p=G.pl[own],es=outE(n),o={};for(const e of es){const s=p.split[n];o[e]=s&&s[e]!=null?s[e]:defW(own,n,e)}return o}
function chooseEdge(own,n,came){if(own<0)return -1;const p=G.pl[own],w=splitW(own,n),es=outE(n).filter(e=>e!==came);if(!es.length)return -1;
 let sum=0;for(const e of es)sum+=w[e];if(sum<=0){return es.find(e=>{const t=other(e,n);return t<4&&!ally(t,own)&&G.pl[t].alive})??es[0]}
 const acc=p.acc[n]||(p.acc[n]={});let best=-1,bv=-1e9;for(const e of es){acc[e]=(acc[e]||0)+w[e]/sum;if(acc[e]>bv){bv=acc[e];best=e}}acc[best]-=1;return best}
// structures
function structs(){const S=[];for(const tw of G.tw)S.push({k:'tw',x:tw.x,y:tw.y,r:22,own:tw.own,ref:tw});
 for(const o of L.ops)if(o.st==='on'||o.st==='hive')S.push({k:'op',x:o.x,y:o.y,r:o.c?95:45,own:o.st==='hive'?-1:o.own,ref:o});
 for(const p of G.pl)if(p.alive)S.push({k:'base',x:p.base[0],y:p.base[1],r:70,own:p.i,ref:p});return S}
const sAlive=s=>s.k==='tw'?G.tw.includes(s.ref):s.k==='op'?(s.ref.st==='on'||s.ref.st==='hive'):s.ref.alive;
function hurtU(u,d,ty,src){if(!u.alive)return;u.calm=0;if(ty){if(u.t.wk===ty)d*=1.8;else if(u.t.rs===ty)d*=.45;if(ty==='T')u.cor=Math.max(u.cor,1.5)}if(u.cor>0)d*=1.3;if(u.hero){d*=.85*(u.t.arm||1);const P=G.pl[u.own];if(P&&P.sv)d*=P.sv.k==='blade'?.35:P.sv.k==='klaue'||P.sv.k==='spalter'||P.sv.k==='spindel'?.45:.65;if(P&&has3(P,'s',1)){if((u.nsT||0)<=0&&(P.nsCd||0)<=0&&u.hp-d<u.max*.3){u.nsT=4;P.nsCd=40;G.fx.push({k:'ring',x:u.x,y:u.y,r:60,l:.5,m:.5,c:'#5aff8a'});if(NETFX)netEv(['r',Math.round(u.x),Math.round(u.y),60,'5aff8a'])}if(u.nsT>0)d*=.4}}if(u.hero&&vehAbsorb(u,d))return;if(!u.hero&&u.own>=0&&!u.t.jug)for(const p of G.pl)if(ally(p.i,u.own)&&covIn(p.veh,VD(p),p.hero,u)){d=garCover(p.veh,VD(p),d);if(d<=0)return}u.hp-=d;if(u.hp<=0)killU(u,src);else if(u.vis){const q=u.obj.userData;if(q.hda&&!u.hero)HDX.hit(u);else if(!q.hda&&!q.hdt)goreHit(u.obj,u.hp,u.max,ubk(u))}}
function killU(u,src){u.alive=0;if(u.vis)uGore(u);u.obj.visible=false;
 if(src>=0&&src!==u.own){const p=G.pl[src],bb=Math.round(u.t.b*(sk(p,'m')>=4?1.2:1));p.scrap+=bb;p.kills++;p.st.kills++;gainXP(src,u.hero?150:u.t.b);
  if(src===G.me&&u.vis)G.tx.push({x:u.x,y:u.y,h:4,s:'+'+bb,c:'#ffc15a',l:1})}
 if(NETFX)netEv(['k',u.id],1);if(u.vis||u.hero){const bio=u.t.bio,bc=bio==='g'?'#6aff3a':'#ff3020';gore(u.x,u.y,u.t.r*(u.hero?2:1.3),bio,flies(u)?7:1.5,u.own===-1||bio?bc:'#ffe070')}
 if(u.hero){const p=G.pl[u.own];u.rt=respT(p);p.st.deaths++;say(u.own,FA[p.fac].hero+' ist gefallen – Rückkehr in '+Math.ceil(u.rt)+' s. Danach wählst du, wo er erscheint.',4000);if(u.own===G.me)G.shake=.6;hint(u.own,'a_resp')}
 else if(u.tw)u.rt=10;else entG.remove(u.obj)}
function gore(x,y,r,bio,h,c){if(hdOn()&&bio){splat(x,y,r,bio);return}G.nb=1;boom(x,y,r,bio?c:'#ff9a40',h);G.nb=0;if(bio){sparks(x,y,1.5,16,c,7,.6,.45);V3(x,y,1.5,_v);for(let k=0;k<6;k++)PSN.add(_v.x,_v.y,_v.z,R(-6,6),R(3,8),R(-6,6),R(.6,1),R(.5,.9),bio==='g'?'#3a6a1a':'#5a0a08',1,18)}
 else{V3(x,y,1.5,_v);for(let k=0;k<7;k++)PSN.add(_v.x,_v.y,_v.z,R(-8,8),R(4,10),R(-8,8),R(.6,1.1),R(.4,.7),'#606468',1,20)}splat(x,y,r,bio)}
function splat(x,y,r,bio){ax.save();for(let k=0;k<(bio?14:9);k++){const a=R(0,6.28),d=R(0,r*1.6);ax.fillStyle=bio==='r'?`rgba(${R(110,170)|0},0,0,${R(.35,.7)})`:bio==='g'?`rgba(${R(40,80)|0},${R(120,170)|0},${R(20,40)|0},${R(.35,.6)})`:`rgba(${R(10,30)|0},${R(10,25)|0},${R(5,15)|0},${R(.35,.6)})`;ax.beginPath();ax.ellipse(x+Math.cos(a)*d,y+Math.sin(a)*d,R(2,r*.55),R(1.5,r*.4),a,0,7);ax.fill()}
 if(!bio){ax.fillStyle='rgba(0,0,0,.25)';ax.beginPath();ax.arc(x,y,r*1.3,0,7);ax.fill()}ax.restore();albDirty=1}
function boom(x,y,r,c,h=1.5){if(NETFX&&!G.nb)netEv(['b',Math.round(x),Math.round(y),Math.round(r),c.slice(1),+h.toFixed(1)]);V3(x,y,h,_v);if(!visible(x,y))return;if(hdOn()){{const[k0,q]=blmC(c),k1=blmK(),k=k0*k1;HDX.boom(_v,r*(.55+.45*k1),q);plight(_v,parseInt(q.slice(1),16),Math.min(75,r)*60*k,.45);flash(_v,r*.22*k,'#fff0c0',.12,3)}sfx('boom');return}flash(_v,r*.35,c,.45,3);flash(_v,r*.18,'#fff0c0',.25,3);plight(_v,parseInt(c.slice(1),16),r*40,.4);
 for(let k=0;k<r*.6;k++){const a=R(0,6.28),s=R(3,r*.45);PSA.add(_v.x,_v.y,_v.z,Math.cos(a)*s,R(2,r*.5),Math.sin(a)*s,R(.3,.8),R(.3,.7),c,2.2,14)}
 smoke(x,y,h,Math.max(2,r*.15),r*.06);sfx('boom')}
function hurtS(s,d,src){if(!sAlive(s))return;d*=(1-shieldOf(s))*(G.endP&&s.k!=='base'?1.7:1);if(s.k==='op'&&s.ref.sh>0)d*=.2;d*=s.k==='base'?(G.endP?1.35:.55):1;const o=s.ref;o.hp-=d;o.hit=2;if(s.k==='base'&&s.own>=0&&G.t-(o.baseHitT||0)>6){o.baseHitT=G.t;say(s.own,'Deine Basis wird angegriffen!');hint(s.own,'a_def')}
 if(o.hp<=0)destroyS(s,src)}
function destroyS(s,src){const o=s.ref;
 if(s.k==='tw'){G.tw=G.tw.filter(t=>t!==o);entG.remove(o.obj);for(const g of o.gd||[]){g.alive=0;entG.remove(g.obj);if(NETFX)netEv(['k',g.id,0],1)}G.un=G.un.filter(u=>u.tw!==o);if(NETFX)netEv(['K',o.id],1);boom(o.x,o.y,40,'#ff8a3a',3);
  if(src>=0){G.pl[src].scrap+=Math.round(o.spent*.35);G.pl[src].st.td++;gainXP(src,40);ftx(src,{x:o.x,y:o.y,h:8,s:'+'+Math.round(o.spent*.35),c:'#ffc15a',l:1.2})}say(o.own,tName(o)+' zerstört!')}
 else if(s.k==='op'){if(o.st==='hive'){captureHive(src);return}const was=o.own;o.lv=0;o.st='ruin';o.own=-1;o.hp=0;setOpVis(o);boom(o.x,o.y,o.c?110:60,'#ff8a3a',3);G.shake=.8;sfx('big');
  if(was>=0)say(was,o.name+' gefallen! Türme ohne Versorgung gehen offline.',4000);if(src>=0&&src!==was)say(src,o.name+' zerstört!');if(o.c&&src>=0)sayAll(()=>'Das Zentrum ist gefallen – wer baut es als Erster wieder auf?',4000)}
 else if(s.k==='base')eliminate(o,src)}
function captureHive(src){const o=L.cen;boom(o.x,o.y,140,'#c060ff',4);G.shake=1.5;sfx('big');for(let k=0;k<10;k++)setTimeout(()=>G&&boom(o.x+R(-90,90),o.y+R(-90,90),50,'#ffb040'),k*120);
 for(const u of G.un)if(u.own===-1&&u.alive)killU(u,-1);
 if(G.mode==='coop'){o.st='ruin';setOpVis(o);G.winP=7;return victory(true)}
 if(src<0){o.st='ruin';o.own=-1}else{o.st='on';o.own=src;o.lv=0;o.max=3200;o.hp=2200;o.sh=20}setOpVis(o);
 if(src>=0)gainXP(src,250);sayAll(i=>`${src<0?'':src===i?'Du hast':G.pl[src].name+' hat'} das Hauptlager vernichtet! Die ${L.nat} schicken keine Wellen mehr.`,5000);hintAll('a_centre')}
function claimOp(o,pi){if(G.pl[pi].veh&&G.pl[pi].veh.on)return false;const p=G.pl[pi],c=o.c?CPR:o.st==='site'?OPC:OPR;if(!(o.st==='site'||o.st==='ruin')||p.scrap<c)return false;const h=p.hero;if(!h.alive||hyp(h.x-o.x,h.y-o.y)>150)return false;
 const ws=o.st;p.scrap-=c;o.st='on';o.own=pi;o.lv=0;o.sh=30;o.max=opMax(o);o.hp=o.c?2400:ws==='site'?o.max:o.max*.8;setOpVis(o);sfx('build');
 if(NETFX)netEv(['c',Math.round(o.x),Math.round(o.y),pi]);V3(o.x,o.y,2,_v);for(let k=0;k<40;k++){const a=k/40*6.28;PSA.add(_v.x,_v.y,_v.z,Math.cos(a)*12,R(1,6),Math.sin(a)*12,.7,.7,OWNC[pi],2)}flash(_v,8,OWNC[pi],.4,2);
 p.st.op++;gainXP(pi,30);if(pi!==G.me&&visible(o.x,o.y))toast(G.pl[pi].name+' übernimmt '+o.name);hint(pi,'a_op');updHud();return true}
function eliminate(p,src){if(!p.alive)return;p.alive=0;if(src>=0){G.pl[src].st.bd++;gainXP(src,300)}p.place=G.pl.filter(q=>q.alive).length+1;const b=L.bobj[p.i];b.getObjectByName('core').visible=false;b.getObjectByName('ruin').visible=true;
 for(let k=0;k<8;k++)setTimeout(()=>G&&boom(p.base[0]+R(-60,60),p.base[1]+R(-60,60),60,'#ffb040',3),k*150);G.shake=1.6;sfx('big');
 for(const tw of G.tw.filter(t=>t.own===p.i))destroyS({k:'tw',ref:tw,x:tw.x,y:tw.y,own:p.i},-1);
 for(const u of G.un)if(u.own===p.i&&u.alive)killU(u,-1);p.hero.alive=0;p.hero.rt=1e9;
 for(const o of L.ops)if(o.own===p.i&&o.st==='on'){o.st='ruin';o.own=-1;setOpVis(o)}
 const bo={id:L.ops.length,x:p.base[0],y:p.base[1],st:'ruin',own:-1,hp:0,max:1200,hit:0,cd:0,ang:0,name:'Basis-Ruine '+p.name,bs:1};L.ops.push(bo);mkOpObj(bo);setOpVis(bo);
 sayAll(i=>p.i===i?'Deine Basis ist gefallen!':`${p.name} (${FA[p.fac].n}) ist ausgelöscht!`,4500);checkEnd()}
function checkEnd(){if(G.over)return;const me=G.pl[G.me];
 if(G.mode==='coop'){if(!G.pl.some(p=>p.alive)){G.winP=6;victory(false)}return}
 const teams=new Set(G.pl.filter(p=>p.alive).map(p=>G.team[p.i]));
 if(!me.alive&&!G.spec){G.spec=1;setTimeout(()=>{if(G&&!G.over)endScreen(false,true)},1800)}
 if(teams.size<=1){const w=G.pl.find(p=>p.alive);G.winP=w?w.i:6;victory(w&&ally(w.i,G.me))}}
function victory(win){if(G.over)return;G.over=true;closePop();setTimeout(()=>endScreen(win,false),1200)}
function tName(tw){return BD2[tw.type]?BD2[tw.type].n:tw.type==='dri'?'Xenit-Bohrturm':FA[tw.fac].tn[tw.type]}
// economy + squads + hive waves
const opN=(i,k)=>L.ops.reduce((a,o)=>a+(o.st==='on'&&o.own===i&&o.bo===k?1:0),0),radOn=(x,y,i)=>L.ops.some(o=>o.st==='on'&&o.own===i&&o.bo==='rad'&&hyp(o.x-x,o.y-y)<SRO);
function opHeal(o,p,dt){const h=p.hero,v=p.veh;if(h&&h.alive&&hyp(h.x-o.x,h.y-o.y)<SRO*.6){if(v&&v.on)v.hp=Math.min(VEHF[p.fac][v.lvl].hull,v.hp+VEHF[p.fac][v.lvl].hull*.03*dt);else h.hp=Math.min(h.max,h.hp+h.max*.03*dt)}
 for(const t of G.tw)if(t.own===p.i&&t.hp<t.max&&hyp(t.x-o.x,t.y-o.y)<SRO)t.hp=Math.min(t.max,t.hp+t.max*.015*dt)}
function econ(dt){for(const p of G.pl){if(!p.alive)continue;let inc=3+(p.bl||0)*.8;for(const o of L.ops)if(o.st==='on'&&o.own===p.i){inc+=(o.lv||0)*.5+o.c?3:o.bo==='scr'?2.7:1.2;if(o.bo==='rep')opHeal(o,p,dt)}p.buf+=inc*dt;if(p.buf>=1){const n=Math.floor(p.buf);p.scrap+=n;p.buf-=n}
  p.orbCd=Math.max(0,p.orbCd-dt);p.tpCd=Math.max(0,(p.tpCd||0)-dt);p.nsCd=Math.max(0,(p.nsCd||0)-dt);p.abCd=Math.max(0,p.abCd-dt);
  p.sqT-=dt;if(p.sqT<=0){p.sqT=16;const st=rsF(p,uStats(p.fac,p.tl)),esc=1+Math.max(0,G.t-240)/220;st.hp*=esc;st.dmg*=Math.sqrt(esc);const n=FA[p.fac].u.n0+Math.min(4,Math.floor(G.t/180))+Math.min(2,opN(p.i,'trp'))+p.rs.n;p.sqN=(p.sqN||0)+1;
   if(G.t>200&&p.sqN%3===0){const e0=chooseEdge(p.i,p.i,-1);if(e0>=0){const J=rsF(p,jugStats(p.fac,p.tl));J.hp*=esc;const u=mkUnit(p.i,J,p.base[0],p.base[1],{jug:1});u.e=e0;u.dir=EDGES[e0].a===p.i?1:-1;u.d=-n*16-20;u.from=p.i;hint(p.i,'a_jug')}}
   for(let k=0;k<n;k++){const e0=chooseEdge(p.i,p.i,-1);if(e0<0)break;const u=mkUnit(p.i,{...st},p.base[0],p.base[1]);u.e=e0;u.dir=EDGES[e0].a===p.i?1:-1;u.d=-k*16;u.from=p.i}
   for(let k=0;k<p.rs.e;k++){const e0=chooseEdge(p.i,p.i,-1);if(e0<0)break;const c=rsF(p,eStats(p.fac,p.tl));c.hp*=esc;c.dmg*=Math.sqrt(esc);const u=mkUnit(p.i,c,p.base[0],p.base[1]);u.e=e0;u.dir=EDGES[e0].a===p.i?1:-1;u.d=12+k*14;u.from=p.i}
   /* jeder zweite Trupp bringt zwei Flieger mit, die anderen einen Heiler */
   const cl=G.t>45?(p.sqN%2?'md':'fl'):null;if(cl)for(let k=0;k<(cl==='fl'?2:1);k++){const e0=chooseEdge(p.i,p.i,-1);if(e0<0)break;const c=rsF(p,cStats(p.fac,p.tl,cl));c.hp*=esc;c.dmg*=Math.sqrt(esc);if(c.heal)c.heal*=esc;const u=mkUnit(p.i,c,p.base[0],p.base[1]);u.e=e0;u.dir=EDGES[e0].a===p.i?1:-1;u.d=-n*16-k*22;u.from=p.i;hint(p.i,cl==='fl'?'a_fly':'a_med')}}}}
function hiveWaves(dt){if(L.cen.st!=='hive')return;G.hiveT-=dt;if(G.hiveT>0)return;G.hiveT=G.mode==='coop'?20:24;const n=G.hiveW++,W0=L.waves,c=W0[Math.min(n,W0.length-1)],extra=Math.min(6,Math.floor(Math.max(0,n-W0.length+1)/2));
 const hm=(1+.08*n)*(G.mode==='coop'?1.6:1);
 for(const p of G.pl){if(!p.alive)continue;const e=p.i*6+1;let dd=0;for(let q=0;q<c.length;q+=2){const T=ET[c[q]],m=c[q+1]+extra;for(let k=0;k<m;k++){const t={...T,hp:T.hp*hm,dmg:T.atk,b:T.b,rate:.8,ty:null,m:T.m||c[q]};t.dmg=T.atk*.8;
  const u=mkUnit(-1,t,HIVE.x,HIVE.y,{code:c[q]});u.e=e;u.dir=-1;u.d=-dd;u.from=4;dd+=T.iv*T.sp*.9}}}
 if(n===0)hintAll('a_waves')}
// targeting
function acquire(u,S){let best=null,bd=1e9;const own=u.own,p=own>=0?G.pl[own]:null;
 if(p&&p.focus&&u.mode==='path'){const f=p.focus;if(sAlive(f)&&hostile(own,f.own)&&hyp(f.x-u.x,f.y-u.y)<1200)return f;if(!sAlive(f))p.focus=null}
 if(u.t.jug){let bs=null,bd=1e9;for(const s of S){if(!hostile(own,s.own))continue;const d=hyp(s.x-u.x,s.y-u.y)-s.r;if(d<u.t.rng+120&&d<bd){bd=d;bs=s}}if(bs)return bs}
 const ag=u.mode==='guard'?160:u.hero?u.t.rng+60:Math.max(u.t.rng+70,120),cx=u.mode==='guard'?u.gx:u.x,cy=u.mode==='guard'?u.gy:u.y;
 for(const v of G.un){if(!v.alive||!hostile(own,v.own))continue;if(flies(v)&&!u.t.air&&!v.t.fl)continue;const d=hyp(v.x-cx,v.y-cy)*(u.hero&&v===u.tt?.72:1);if(d<ag&&d<bd){bd=d;best=v}}
 if(best)return best;if(u.mode==='guard')return null;
 for(const s of S){if(!hostile(own,s.own))continue;const d=hyp(s.x-u.x,s.y-u.y)-s.r;if(d<ag+20&&d<bd){bd=d;best=s}}return best}
const tAlive=t=>t&&(t.k?sAlive(t):t.alive);
const tR=t=>t.k?t.r:t.t.r*.8;
function attack(u,tg,s){const isS=!!tg.k,far=u.t.rng>40&&!inMel(u,tg),ch=u.own>=0&&!u.hero?G.pl[u.own].hero:null,aura=ch&&ch.alive&&has3(G.pl[u.own],'m',1)&&hyp(ch.x-u.x,ch.y-u.y)<260?1.25:1,dmg=u.t.dmg*(u.buffT>0?1.5:1)*aura*((far?u.t.fm:u.t.nm)??1),ty=u.t.ty,tx=tg.x,ty2=tg.y;
 if(isS)hurtS(tg,dmg*(u.hero?.6*u.t.sb:(u.t.jug?4:2.2)*(u.t.bb||1)),u.own);else{hurtU(tg,dmg,ty,u.own);if(u.t.slow){tg.slow=Math.max(tg.slow,u.t.slow);tg.slowT=1.2}}
 const c=ty?DT[ty].c:'#ff7060',fk=u.own>=0?G.pl[u.own].fac:null;u.lf=performance.now()/1000;if(NETFX)netEv(['t',Math.round(u.x+Math.cos(u.a)*10),Math.round(u.y+Math.sin(u.a)*10),Math.round(tx),Math.round(ty2),c.slice(1),far?(u.t.fly?2:1):0,fk?FKF.indexOf(fk):-1,u.id]);if(!u.vis)return;const mz=far&&unitMz(u,u.a,false)||[u.x+Math.cos(u.a)*10,u.y+Math.sin(u.a)*10,gy(u.x,u.y)+(u.t.fly?3:1.8)];if(far)unitHot(u,mz,c);if(fk&&far)factFx(fk,new THREE.Vector3(WX(mz[0]),mz[2],WZ(mz[1])),V3(tx,ty2,isS?3:eh(tg)),!!u.t.jug);
 if(far){G.fx.push({k:'tr',a:mz,b:ab(tx,ty2,isS?3:eh(tg)),l:.07,m:.07,c,w:u.t.fly?.12:.06});sfx(ty==='E'?'beam':'gat')}
 else{sparks(tx,ty2,1.5,4,c,5,.25,.35);if(!isS&&tg.t.bio)sparks(tx,ty2,1.6,3,tg.t.bio==='g'?'#6aff3a':'#c01010',6,.4,.4);sfx('hit')}}
/* Lauf einer Einheit erhitzen + Mündungsblitz und Rauch (auch beim Mitspieler) */
function unitHot(u,mz,c){const fk=u.own>=0?G.pl[u.own].fac:null,r=u.hero?u.t.rate:u.t.rate||.8;hot(u,r,BHC[fk],u.t.jug||u.hero?1:.7);_v.set(WX(mz[0]),mz[2],WZ(mz[1]));flash(_v,u.t.jug?2.2:u.hero?1.6:.8,c,.06,3);if((fk==='st'||fk==='sk')&&Math.random()<(r>.8?.9:.25))puff(_v,u.a,r>.8?4:1,u.t.jug?1.3:.7)}
const eh=e=>e.t.fl?5.5:e.t.hv?e.t.hv+1:flies(e)?7.5:e.t.fly?2.5:e.t.r*.12+1;
const ab=(x,y,h)=>[x,y,gy(x,y)+h];
function updUnit(u,dt,S){
 if(!u.alive){if(u.hero&&G.pl[u.own].alive){const p=G.pl[u.own];u.rt-=dt;if(u.rt<=0){const pts=spawnPts(u.own);if(!pts.length)return;
   if((u.own===G.me&&!window.__sim)||(p.rc&&!p.ai)){if(!u.ready){u.ready=1;u.rw=12;if(u.own===G.me)showResp()}u.rw-=dt;if(u.rw<=0)respawn(p,pts[0])}
   else{const fr=pts.filter(q=>q.op&&q.op.hp>q.op.max*.5).sort((a,b)=>hyp(a.x-HIVE.x,a.y-HIVE.y)-hyp(b.x-HIVE.x,b.y-HIVE.y))[0];respawn(p,p.hp<p.max*.6||!fr?pts[0]:fr)}}}
  else if(u.tw&&u.tw.on){u.rt-=dt;if(u.rt<=0){u.alive=1;u.hp=u.max;u.x=u.tw.x;u.y=u.tw.y;u.obj.visible=true}}return}
 u.stun-=dt;u.cor-=dt;u.buffT-=dt;if(u.nsT>0)u.nsT-=dt;if(u.hero){u.calm=(u.calm||0)+dt;if(u.calm>3&&sk(G.pl[u.own],'s')>=2)u.hp=Math.min(u.max,u.hp+u.max*.02*dt)}if(u.slowT>0)u.slowT-=dt;else u.slow=0;u.cd-=dt;
 const pc=u.hero?ctlOf(u.own):null,me=!!pc,c=pc||G.ctl,stick=me&&(Math.abs(c.mx)+Math.abs(c.my)>.15),aim=me&&c.aim;
 if(u.hero&&G.pl[u.own].sv&&svHero(u,G.pl[u.own],c,stick,aim,dt))return;
 const sp=u.t.sp*(1-u.slow)*(u.stun>0?0:1);
 if(aim){u.a=Math.atan2(c.ay,c.ax);if(c.fire&&u.cd<=0){u.cd=u.t.rate;heroShot(u)}}
 if(aim&&!stick){u.moving=0;return}
 if(stick){const l=Math.min(1,hyp(c.mx,c.my));u.x=clamp(u.x+c.mx/Math.max(1,hyp(c.mx,c.my))*l*sp*dt,40,W-40);u.y=clamp(u.y+c.my/Math.max(1,hyp(c.mx,c.my))*l*sp*dt,40,H-40);if(!aim)u.a=Math.atan2(c.my,c.mx);u.walk+=sp*dt*.12;u.moving=1;u.hx=u.x;u.hy=u.y;u.order=0;if(!aim)autoFire(u,S,dt,true);return}
 if(u.t.md){u.re-=dt;if(u.re<=0){u.re=.35;u.pt=patient(u);u.nr=G.un.some(v=>v.alive&&hostile(u.own,v.own)&&hyp(v.x-u.x,v.y-u.y)<115)}const q=u.pt;u.hl=!!(q&&q.alive&&q.hp<q.max&&hyp(q.x-u.x,q.y-u.y)<HLR+20);u.moving=0;if(u.hl){q.hp=Math.min(q.max,q.hp+u.t.heal*dt);if(!q.moving){u.a=Math.atan2(q.y-u.y,q.x-u.x);return}}if(u.nr)return;u.tg=null}
 else{u.re-=dt;if(u.re<=0||!tAlive(u.tg)){u.re=.3;u.tg=acquire(u,S)}}
 if(u.hero&&u.order){const dx=u.hx-u.x,dy=u.hy-u.y,d=hyp(dx,dy);if(d>4){const st=Math.min(d,sp*dt);u.x+=dx/d*st;u.y+=dy/d*st;u.a=Math.atan2(dy,dx);u.walk+=st*.12;u.moving=1;if(!aim)autoFire(u,S,dt,true);return}u.order=0}
 u.moving=0;const tg=u.tg;
 if(tg&&tAlive(tg)){const d=hyp(tg.x-u.x,tg.y-u.y)-tR(tg);
  const chg=u.t.ch&&d>u.t.mel&&(!tg.k||d>u.t.mel+6);
  if(d<=u.t.rng&&!chg){if(!aim)u.a=Math.atan2(tg.y-u.y,tg.x-u.x);if(u.cd<=0&&!aim){u.cd=u.t.rate;if(u.hero)heroShot(u,tg);else attack(u,tg,S)}return}
  if(chg&&d<=u.t.rng&&u.cd<=0){u.a=Math.atan2(tg.y-u.y,tg.x-u.x);u.cd=u.t.rate;attack(u,tg,S)}
  if(u.hero&&u.mode==='hero'&&hyp(tg.x-u.hx,tg.y-u.hy)>220){u.tg=null}
  else{const dx=tg.x-u.x,dy=tg.y-u.y,dd=hyp(dx,dy),st=Math.min(sp*dt,dd);u.x+=dx/dd*st;u.y+=dy/dd*st;u.a=Math.atan2(dy,dx);u.walk+=st*.12;u.moving=1;u.free=1;return}}
 if(u.mode==='guard'){const dx=u.gx-u.x,dy=u.gy-u.y,d=hyp(dx,dy);if(d>3){const st=Math.min(d,sp*dt);u.x+=dx/d*st;u.y+=dy/d*st;u.a=Math.atan2(dy,dx);u.walk+=st*.12;u.moving=1}return}
 if(u.mode==='hero'){const dx=u.hx-u.x,dy=u.hy-u.y,d=hyp(dx,dy);if(d>4){const st=Math.min(d,sp*dt);u.x+=dx/d*st;u.y+=dy/d*st;u.a=Math.atan2(dy,dx);u.walk+=st*.12;u.moving=1}return}
 if(u.e<0)return;
 if(u.free){const[px,py]=epos(u),qx=px-Math.sin(u.a0||0)*u.off,dx=px-u.x,dy=py-u.y,d=hyp(dx,dy);if(d<10){u.free=0}else{const st=Math.min(d,sp*dt);u.x+=dx/d*st;u.y+=dy/d*st;u.a=Math.atan2(dy,dx);u.walk+=st*.12;u.moving=1;return}}
 const p=L.edges[u.e].p;u.d+=sp*dt;u.walk+=sp*dt*.18;u.moving=1;
 if(u.d>=p.total){const n=u.dir>0?EDGES[u.e].b:EDGES[u.e].a;
  if(u.own<0){if(n>=5&&n<=8){u.e=(n-5)*6;u.dir=-1;u.d=0}else u.d=p.total}else if(n<4&&hostile(n,u.own)&&G.pl[n].alive){u.d=p.total}
  else{const e=chooseEdge(u.own,n,u.e);if(e<0){u.d=p.total}else{u.e=e;u.dir=EDGES[e].a===n?1:-1;u.d=0;u.from=n}}}
 if(u.d<0){const[x0,y0]=epos({...u,d:0});u.x=x0;u.y=y0;return}
 const[x,y,a]=epos(u),f=flies(u)?.3:1;u.x=x-Math.sin(a)*u.off*f;u.y=y+Math.cos(a)*u.off*f;let da=((a-u.a+Math.PI*3)%(Math.PI*2))-Math.PI;u.a+=da*Math.min(1,dt*8)}
function autoFire(u,S,dt,moving){if(u.cd>0){if(u.tt&&tAlive(u.tt)&&G.t-(u.at??-9)<Math.max(.6,u.t.rate*1.2)&&hyp(u.tt.x-u.x,u.tt.y-u.y)-tR(u.tt)<=u.t.rng+20)u.a=Math.atan2(u.tt.y-u.y,u.tt.x-u.x);return}const t=acquire(u,S);if(t&&hyp(t.x-u.x,t.y-u.y)-tR(t)<=u.t.rng){u.cd=u.t.rate;u.tt=t;u.at=G.t;heroShot(u,t)}}
// hero weapon: tg given → aimed at it, else straight along u.a (twin stick)
function heroShot(u,tg){const w=u.t.w,own=u.own,dmg=u.t.dmg*(u.buffT>0?1.5:1);let a=tg?Math.atan2(tg.y-u.y,tg.x-u.x):u.a;if(tg)u.a=a;
 const vis=u.vis,vh=G.pl[own]&&G.pl[own].veh,mz=(vis&&!(w.cleave)&&!(vh&&vh.on&&w.st)&&unitMz(u,a,u.moving))||[u.x+Math.cos(a)*22,u.y+Math.sin(a)*22,gy(u.x,u.y)+3];
 const hits=[];const ray=(len,wd)=>{for(const v of G.un){if(!v.alive||!hostile(own,v.own))continue;const dx=v.x-u.x,dy=v.y-u.y,t=dx*Math.cos(a)+dy*Math.sin(a);if(t<0||t>len)continue;const off=Math.abs(-dx*Math.sin(a)+dy*Math.cos(a));if(off<wd+v.t.r*.5)hits.push([t,v])}
  for(const s of structs()){if(!hostile(own,s.own))continue;const dx=s.x-u.x,dy=s.y-u.y,t=dx*Math.cos(a)+dy*Math.sin(a);if(t<0||t>len+s.r)continue;if(Math.abs(-dx*Math.sin(a)+dy*Math.cos(a))<s.r)hits.push([t-s.r,s])}hits.sort((p,q)=>p[0]-q[0])};
 const hit=(v,d)=>{if(v.k)hurtS(v,d*.6*u.t.sb,own);else{hurtU(v,v.hp<v.max*.3?d*(u.t.exe||1):d,w.ty,own);if(w.slow){v.slow=Math.max(v.slow,w.slow);v.slowT=1.5}}};
 if(vis&&u.obj.userData.hda&&!(vh&&vh.on&&w.st)){const q=HDX.heroFire(u,mz);if(q){mz[0]=q[0];mz[1]=q[1];mz[2]=q[2]}}
 if(NETFX)netEv(['w',Math.round(u.x),Math.round(u.y),+a.toFixed(2),w.cleave?1:w.cone?2:0,u.own]);if(w.cleave){ray(w.range,w.cleave*.6);const hs=hits.slice(0,5+u.t.extra*2);for(const[,v]of hs)hit(v,dmg);if(hs.length&&w===HWS.klaue)u.hp=Math.min(u.max,u.hp+dmg*.35*hs.length);if(vis&&!u.obj.userData.hda){V3(u.x+Math.cos(a)*30,u.y+Math.sin(a)*30,2,_v);for(let k=0;k<18;k++){const b=a+R(-1.2,1.2);PSA.add(_v.x,_v.y,_v.z,Math.cos(b)*14,R(1,5),Math.sin(b)*14,.3,.6,w===HWS.klaue?'#b8ff30':w===HWS.spindel?'#c080ff':'#ff8a2a',2.5)}sfx('hit')}return}
 if(w.cone){ray(w.range,26);for(const[,v]of hits.slice(0,6+u.t.extra*3))hit(v,dmg);if(u.own>=0)vehMain(u,hits[0]?hits[0][1].x:u.x+Math.cos(a)*w.range*1.4,hits[0]?hits[0][1].y:u.y+Math.sin(a)*w.range*1.4);if(vis){const gc=w.fc?1:0;unitHot(u,mz,w.fc||'#ff8a2a');_v.set(WX(mz[0]),mz[2],WZ(mz[1]));for(let k=0;k<6;k++){const b=a+R(-.25,.25),s=R(28,40);PSA.add(_v.x,_v.y,_v.z,Math.cos(b)*s,R(-.5,1.5),Math.sin(b)*s,R(.25,.4),R(.6,1.2),gc?k%2?'#7ad018':'#d8ff70':k%2?'#ff7a1a':'#ffd040',2.2,0,1.2)}if(gc)for(let k=0;k<2;k++){const b=a+R(-.2,.2),s=R(16,26);PSN.add(_v.x,_v.y,_v.z,Math.cos(b)*s,R(0,3),Math.sin(b)*s,R(.35,.6),R(.3,.7),'#6aa818',1.1,14)}sfx(gc?'splat':'las')}return}
 ray(w.range,10);const first=tg||(hits[0]&&hits[0][1]);let end=first?[first.x,first.y]:[u.x+Math.cos(a)*w.range,u.y+Math.sin(a)*w.range];if(first&&!w.lob)hit(first,dmg);if(w.pierce){for(const[,v]of hits.filter(q=>q[1]!==first).slice(0,w.pierce-1)){hit(v,dmg*.8);end=[v.x,v.y]}}if(w.splash&&first&&!w.lob)aoeW(u,first.x,first.y,w.splash,dmg*.6,w.ty);if(u.own>=0)vehMain(u,first?first.x:end[0],first?first.y:end[1]);if(u.t.extra){const sec=hits.map(q=>q[1]).find(v=>v!==first);if(sec){hit(sec,dmg*.7);end=[sec.x,sec.y]}}
 if(w.chain&&first&&!first.k){let last=first;const done=[first];for(let c=0;c<w.chain;c++){let nb=null,nd=110;for(const v of G.un)if(v.alive&&hostile(own,v.own)&&!done.includes(v)){const d=hyp(v.x-last.x,v.y-last.y);if(d<nd){nd=d;nb=v}}if(!nb)break;hurtU(nb,dmg*.6,'E',own);if(w.st||w.bolt)vehShot('zz',last.x,last.y,2,nb.x,nb.y,2,w.fc,.8);else{if(NETFX)netEv(['t',Math.round(last.x),Math.round(last.y),Math.round(nb.x),Math.round(nb.y),'fff070',3]);if(vis)G.fx.push({k:'tr',a:ab(last.x,last.y,2),b:ab(nb.x,nb.y,2),l:.12,m:.12,c:'#fff070',w:.15})}done.push(nb);last=nb}}
 if(w.lob){const L=first?0:w.range*.85,tx=first?first.x:u.x+Math.cos(a)*L,ty=first?first.y:u.y+Math.sin(a)*L;G.pr.push({x:mz[0],y:mz[1],h0:mz[2]-gy(mz[0],mz[1]),a,v:240,tg:first&&!first.k?first:null,tx,ty,dt2:w.ty,dmg,sp:w.splash,own,air:1,hs:1,l:3,tr:0,tot:hyp(tx-mz[0],ty-mz[1]),fs:w.slow,...prLook(G.pl[own].fac)});if(NETFX)netEv(['p',Math.round(mz[0]),Math.round(mz[1]),Math.round(tx),Math.round(ty),own]);u.lf=performance.now()/1000;if(vis)sfx('roc');return}
 if(w.bolt){vehShot('zz',mz[0],mz[1],mz[2],end[0],end[1],first?(first.k?3:eh(first)):1.6,w.fc,1);u.lf=performance.now()/1000;return}
 if(w.thorn){const tc=w.tc||'#b8ff40';vehShot('nd',mz[0],mz[1],mz[2],end[0],end[1],first?(first.k?3:eh(first)):1.6,tc,1.15);u.lf=performance.now()/1000;if(vis){_v.set(WX(mz[0]),mz[2],WZ(mz[1]));flash(_v,1.6,tc,.08,3);sfx('gat')}return}
 if(w.st){const n=w.fn||(w.st==='ar'?2:1),[zf,zh,zs]=vehMz(u),tw=w.tw?zs:0,hh=first?(first.k?3:eh(first)):1.6;u.lf=performance.now()/1000;u.sd=-(u.sd||1);for(let k=0;k<(w.st==='pu'?2:n);k++){const o=w.st==='pu'?(k?1:-1)*tw:tw?u.sd*tw:(k-(n-1)/2)*7,sx=-Math.sin(a)*o,sy=Math.cos(a)*o,j=n>1&&w.st!=='pu'?1.6:1;const vt=vis&&vehTip(u,G.pl[own].vo,a,vma(own,a),w.st==='pu'?(k?1:-1):tw?u.sd:0),m=vt||[u.x+Math.cos(a)*zf+sx,u.y+Math.sin(a)*zf+sy,zh];vehShot(w.st,m[0],m[1],m[2],end[0]+sx*j,end[1]+sy*j,hh,w.fc,w.sz||1,null,own)}
  vehHot(own,w.rate);vh.lf=G.t;
  if(vis){V3(u.x+Math.cos(a)*zf,u.y+Math.sin(a)*zf,zh,_v);flash(_v,w.rate>.3?2.2:1.4,w.fc,.08,3);sfx(w.st==='zz'||w.st==='pu'?'beam':'gat')}return}
 if(NETFX)netEv(['t',Math.round(mz[0]),Math.round(mz[1]),Math.round(end[0]),Math.round(end[1]),DT[w.ty].c.slice(1),4,FKF.indexOf(G.pl[own].fac)]);u.lf=performance.now()/1000;if(vis){const c=DT[w.ty].c;unitHot(u,mz,c);factFx(G.pl[own].fac,new THREE.Vector3(WX(mz[0]),mz[2],WZ(mz[1])),V3(end[0],end[1],2),w.rate>.9);G.fx.push({k:'tr',a:mz,b:ab(end[0],end[1],first&&!first.k?eh(first):2),l:.14,m:.14,c,w:.2});_v.set(WX(mz[0]),mz[2],WZ(mz[1]));flash(_v,1.6,c,.1,3);sfx(w.ty==='E'?'beam':'gat')}}
function ability(p){const h=p.hero;if(!h.alive||p.abCd>0||p.sv)return false;const fk=p.fac,own=p.i,F=sk(p,'f');const near=r=>G.un.filter(v=>v.alive&&hostile(own,v.own)&&hyp(v.x-h.x,v.y-h.y)<r);
 if(fk==='st'){if(!salvoA(p))return false}
 else if(fk==='kt'){if(!salvoA(p))return false;const st={...uStats('kt',p.tl)};if(F>=3){st.hp*=1.4;st.dmg*=1.4}for(let k=0;k<(F>=1?5:3);k++){const u=mkUnit(own,st,h.x+R(-30,30),h.y+R(-30,30),{mode:'hero',hx:h.x+R(-40,40),hy:h.y+R(-40,40),sum:F>=2?35:20});u.mode='hero';u.hx=u.x;u.hy=u.y}sparks(h.x,h.y,2,40,'#b8ff30',12,.7,.7)}
 else if(fk==='sk'){if(!salvoA(p))return false;const rr=F>=1?360:260;for(const v of G.un)if(v.alive&&ally(v.own,own)&&hyp(v.x-h.x,v.y-h.y)<rr){v.buffT=F>=3?10:6;v.hp=Math.min(v.max,v.hp+v.max*(F>=2?.35:.2))}G.fx.push({k:'ring',x:h.x,y:h.y,r:rr,l:.5,m:.5,c:'#ffa040'});if(NETFX)netEv(['r',Math.round(h.x),Math.round(h.y),rr,'ffa040']);G.shake=.4}
 else if(fk==='ar'){if(!salvoA(p))return false;const rr=F>=1?320:230;for(const v of near(rr)){v.slow=.7;v.slowT=4;if(F>=3)v.stun=Math.max(v.stun||0,1.5);hurtU(v,F>=2?60:25,'T',own)}G.fx.push({k:'ring',x:h.x,y:h.y,r:rr,l:.5,m:.5,c:'#c080ff'});if(NETFX)netEv(['r',Math.round(h.x),Math.round(h.y),rr,'c080ff'])}
 else if(fk==='lu'){if(!salvoA(p))return false;let last=h;const done=[];for(let c=0;c<(F>=1?9:6);c++){let nb=null,nd=F>=3?360:260;for(const v of G.un)if(v.alive&&hostile(own,v.own)&&!done.includes(v)){const d=hyp(v.x-last.x,v.y-last.y);if(d<nd){nd=d;nb=v}}if(!nb)break;hurtU(nb,F>=2?70:45,'E',own);if(NETFX)netEv(['t',Math.round(last.x),Math.round(last.y),Math.round(nb.x),Math.round(nb.y),'fff070',5]);G.fx.push({k:'tr',a:ab(last.x,last.y,3),b:ab(nb.x,nb.y,2),l:.3,m:.3,c:'#fff070',w:.35});done.push(nb);last=nb}if(done.length)sfx('rai')}
 p.abCd=22*(sk(p,'m')>=2?.7:1);return true}
function teleport(p,x,y){const h=p.hero;if(!h.alive||!has3(p,'m',0)||(p.tpCd||0)>0)return false;if(hyp(x-h.x,y-h.y)>600){const a=Math.atan2(y-h.y,x-h.x);x=h.x+Math.cos(a)*600;y=h.y+Math.sin(a)*600}
 if(NETFX)netEv(['z',Math.round(h.x),Math.round(h.y),p.i]);sparks(h.x,h.y,3,30,OWNC[p.i],10,.5,.7);h.x=clamp(x,40,W-40);h.y=clamp(y,40,H-40);h.hx=h.x;h.hy=h.y;h.order=0;h.tg=null;sparks(h.x,h.y,3,40,OWNC[p.i],12,.6,.8);V3(h.x,h.y,3,_v);flash(_v,6,OWNC[p.i],.3,3);sfx('rai');p.tpCd=25;return true}
/* Orbitalschlag: ab Heldenstufe 4, 7 und 10 je ein Folgeeinschlag mehr */
function orbital(p,x,y){if(p.orbCd>0)return false;p.orbCd=55;const n=clamp(Math.floor((p.hero.lvl-1)/3),0,3),go=(x,y,l,k)=>{G.strikes.push({x,y,l,own:p.i,k});if(NETFX)netEv(['s',Math.round(x),Math.round(y),+l.toFixed(2),k?1:0])};go(x,y,.8);for(let i=0;i<n;i++){const a=i*2.4+R(-.4,.4);go(x+Math.cos(a)*(75+i*9),y+Math.sin(a)*(75+i*9),1.15+i*.32,.5)}return true}
/* ---------- Waffensalven (Stahlbund, Kh'tar) ---------- */
const globPool=[],globG=new THREE.SphereGeometry(.42,10,8),globM=new THREE.MeshStandardMaterial({color:0x6aa818,emissive:0x7ad010,emissiveIntensity:1.1,roughness:.12,metalness:.1});
/* brennender Schaedel der Skarr */
const skullPool=[],skullM=new THREE.MeshStandardMaterial({color:0x8a7a58,roughness:.7,emissive:0x3a1004,emissiveIntensity:1}),skullD=new THREE.MeshStandardMaterial({color:0x0c0806,roughness:1}),skullE=new THREE.MeshBasicMaterial({color:new THREE.Color('#c060ff').multiplyScalar(2.6),toneMapped:false});
function skullMesh(){let g=skullPool.pop();if(!g&&window.HDX&&HDX.skull){g=HDX.skull();g.scale.setScalar(.85)}if(!g){g=new THREE.Group();const p=(ge,m,x,y,z)=>{const o=new THREE.Mesh(ge,m);o.position.set(x,y,z);g.add(o);return o};p(new THREE.SphereGeometry(.62,14,10),skullM,-.1,.12,0).scale.set(1.15,1,.92);p(new THREE.BoxGeometry(.6,.42,.62),skullM,.34,-.36,0);for(const z of[-.25,.25]){p(new THREE.SphereGeometry(.25,8,6),skullD,.42,.1,z);p(new THREE.SphereGeometry(.12,8,6),skullE,.62,.1,z)}for(const z of[-.6,.6]){const h=p(new THREE.ConeGeometry(.16,.8,7),skullM,-.15,.62,z);h.rotation.x=z*.9}g.scale.setScalar(1.25)}entG.add(g);return g}
/* Netzballen der Arachnae: Seidenknaeuel mit violettem Kern */
const webPool=[],webBG=new THREE.IcosahedronGeometry(.5,1),webBM=new THREE.MeshStandardMaterial({color:0xd8d0e8,emissive:0x3a1a60,emissiveIntensity:1,roughness:.55}),webWM=new THREE.MeshBasicMaterial({color:new THREE.Color('#c080ff').multiplyScalar(1.7),wireframe:true,toneMapped:false});
function webBall(){let g=webPool.pop();if(!g){g=new THREE.Group();g.add(new THREE.Mesh(webBG,webBM));const w=new THREE.Mesh(webBG,webWM);w.scale.setScalar(1.22);g.add(w)}entG.add(g);return g}
/* Lichtkugel der Lumen: schwarzer Kern im goldenen Ring */
const orbPool=[],orbK=new THREE.MeshBasicMaterial({color:0x0a0400}),orbR=new THREE.MeshBasicMaterial({color:new THREE.Color('#ffc23a').multiplyScalar(2.6),toneMapped:false}),orbGe=[new THREE.SphereGeometry(.5,12,9),new THREE.TorusGeometry(.78,.11,6,20),new THREE.TorusGeometry(1.02,.06,5,20)];
function orbMesh(){let g=orbPool.pop();if(!g){g=new THREE.Group();orbGe.forEach((q,i)=>{const m=new THREE.Mesh(q,i?orbR:orbK);if(i)m.rotation.set(i*1.1,i*.8,0);g.add(m)})}entG.add(g);return g}
const prLook=f=>{if(f==='lu')return{o:orbMesh(),pl:orbPool,c:'#ffc23a',arc:6,ac:['#fff0b0','#ff9a20']};if(f==='ar')return{o:webBall(),pl:webPool,c:'#b070ff',arc:9,ac:['#e8dcff','#a040ff']};if(f==='sk')return{o:skullMesh(),pl:skullPool,c:'#ff7a30',arc:11};if(f!=='kt')return{o:rocketMesh()};const m=globPool.pop()||new THREE.Mesh(globG,globM);m.scale.set(1.35,1,1);entG.add(m);return{o:m,pl:globPool,c:'#a8ff30'}};
const svAr=k=>k==='dorn'||k==='schaedel'||k==='netz'||k==='prisma';/* Salven mit Zielkreis */
const svKindA=p=>p.veh&&p.veh.on&&(VD(p)||{}).w?'veh':hwOf(p)||'rifle';
function setHW(p,k){const h=p.hero;if(!(HWA[p.fac]||[]).includes(k)||hwOf(p)===k||p.sv||!h.alive||hyp(h.x-p.base[0],h.y-p.base[1])>BR+60)return false;p.hw=k;hwApply(p);return true}
function hwApply(p){const h=p.hero,m=h.hp/h.max;h.t=heroStats(p);h.max=h.t.hp;h.hp=h.max*m;const a=h.obj.userData.hda;if(a)a.weapon(p.hw);else{h.obj=swapO(h.obj,unitObj(p.i,h.t,1));h.lod=null}if(p.i===G.me)sfx('build')}
function svStart(p,s){const h=p.hero;p.sv=s;s.x=h.x;s.y=h.y;s.a=h.a;if(s.k!=='veh'&&window.HDX&&HDX.on&&visible(h.x,h.y))HDX.salvo.start(p.i,s);if(p.i===G.me)tip('sv_'+s.k)}
function svStop(p,end){const s=p.sv,h=p.hero;p.sv=null;if(!s)return;h.hx=h.x;h.hy=h.y;h.order=0;if(end&&s.k!=='veh'&&visible(h.x,h.y)){if(window.HDX&&HDX.on)HDX.salvo.end(p.i,s);else if(s.k==='blade')boom(h.x,h.y,70,'#ff8a3a',2)}}
function salvoA(p){const h=p.hero,F=p.fac==='st'?sk(p,'f'):0,k=svKindA(p);if(p.sv)return false;if(k==='veh'&&!G.un.some(v=>v.alive&&hostile(p.i,v.own)&&hyp(v.x-h.x,v.y-h.y)<300))return false;const s=svNew(k,Math.floor((h.lvl-1)/3),(1+.1*(h.lvl-1))*(F>=2?1.4:1)*.44,h.t.ty);if(F>=1)s.T*=1.3;if(F>=3){s.r*=1.2;s.w*=1.25;s.len*=1.1}s.r*=.92;s.len*=.62;svStart(p,s);if(NETFX)netEv(['S',p.i,HWA[p.fac].indexOf(k),Math.round(s.r),Math.round(s.len),Math.round(s.w),Math.round(s.T*10)],1);return true}
const svList=own=>G.un.filter(v=>v.alive&&hostile(own,v.own)).concat(G.S.filter(q=>hostile(own,q.own)).map(q=>({alive:1,x:q.x,y:q.y,t:{r:q.r}})));
/* Steuerung und Schaden, rechnet nur der Gastgeber */
function svHero(u,p,c,stick,aim,dt){const s=p.sv,own=p.i;if(s.k!==svKindA(p)){svStop(p);return false}s.x=u.x;s.y=u.y;
 if(s.k==='veh'){s.t+=dt;s.tk-=dt;if(s.tk<=0){s.tk=.16;const ts=G.un.filter(v=>v.alive&&hostile(own,v.own)&&hyp(v.x-u.x,v.y-u.y)<300);if(ts.length){const e=ts[Math.random()*ts.length|0];G.pr.push({x:u.x,y:u.y,h0:7,a:R(0,6.28),v:130,tg:e,tx:e.x,ty:e.y,dt2:s.ty==='T'?'T':'F',dmg:110*s.m,sp:40+s.l*4,own,air:1,l:4,tr:0,tot:hyp(e.x-u.x,e.y-u.y)+60,...prLook(p.fac)});if(NETFX)netEv(['p',Math.round(u.x),Math.round(u.y),Math.round(e.x),Math.round(e.y),own]);if(u.vis)sfx('roc')}}if(s.t>=s.T)svStop(p);return false}
 const sp=u.t.sp*(1-u.slow*.5)*SVD[s.k].mv,dash=SVD[s.k].dash;let mx=0,my=0,t=null,bd=dash?420:s.len+(svAr(s.k)?60:0);u.order=0;u.tg=null;
 for(const v of G.un)if(v.alive&&hostile(own,v.own)){const d=hyp(v.x-u.x,v.y-u.y);if(d<bd){bd=d;t=v}}if(!t)for(const q of G.S)if(hostile(own,q.own)){const d=hyp(q.x-u.x,q.y-u.y);if(d<bd){bd=d;t=q}}
 if(stick){const d=Math.max(1,hyp(c.mx,c.my));mx=c.mx/d;my=c.my/d}else if(dash&&t&&bd>25){const k=Math.min(1,bd/(sp*.25));mx=(t.x-u.x)/bd*k;my=(t.y-u.y)/bd*k}
 if(dash&&s.k==='sense'){/* Lichtsprung: alle .22 s ein Satz */s.jt=(s.jt||0)-dt;if(s.jt>0)mx=my=0;else{if(!stick){/* selbsttaetig: jedes Mal ein anderes Opfer */const A=G.un.filter(v=>v.alive&&hostile(own,v.own)&&v!==s.lt&&hyp(v.x-u.x,v.y-u.y)<230);if(A.length){t=A[Math.random()*A.length|0];s.lt=t;bd=Math.max(1,hyp(t.x-u.x,t.y-u.y));mx=(t.x-u.x)/bd;my=(t.y-u.y)/bd}}}if(s.jt<=0&&(mx||my)){s.jt=.22;const L=sp*.22;if(!stick&&t){const q=Math.min(L,Math.max(0,bd-14));mx=(t.x-u.x)/bd*q/L;my=(t.y-u.y)/bd*q/L}mx*=.22/dt;my*=.22/dt}}
 u.moving=0;if(mx||my){u.x=clamp(u.x+mx*sp*dt,40,W-40);u.y=clamp(u.y+my*sp*dt,40,H-40);u.walk+=sp*dt*.05;u.moving=1}u.hx=u.x;u.hy=u.y;
 if(dash){if(u.moving)u.a=Math.atan2(my,mx)}else{const w=aim?Math.atan2(c.ay,c.ax):t?Math.atan2(t.y-u.y,t.x-u.x):u.a;u.a=turnA(u.a,w,dt*(s.k==='rifle'?(aim?3.2:1.8):7))}
 s.x=u.x;s.y=u.y;s.a=u.a;const ls=s.tk-dt<=0?G.un.filter(v=>v.alive&&hostile(own,v.own)).concat(G.S.filter(q=>hostile(own,q.own)).map(q=>({alive:1,x:q.x,y:q.y,t:{r:q.r*1.6},S:q}))):[];
 if(svAr(s.k))svCore(s,dt,svList(own));
 svTick(s,dt,ls,(e,d)=>{if(e.S)hurtS(e.S,d*.6*u.t.sb,own);else hurtU(e,d,s.ty,own);if(s.k==='klaue')u.hp=Math.min(u.max,u.hp+d*.1)},e=>{if(e.S)return;const pu=s.k==='spindel'?.1:s.k==='netz'?.09:s.k==='prisma'?.17:0;if(pu&&!e.hero&&!e.t.jug){const X=s.cx??s.x,Y=s.cy??s.y;if(hyp(X-e.x,Y-e.y)>22){e.x+=(X-e.x)*pu;e.y+=(Y-e.y)*pu}}if(s.k==='harfe'||pu){e.slow=Math.max(e.slow,e.hero||e.t.jug?.35:.75);e.slowT=.6;return}if(e.hero||e.t.jug){e.slow=Math.max(e.slow,.4);e.slowT=.5}else e.stun=Math.max(e.stun||0,.3)});
 if(s.t>=s.T){if(s.k==='blade')for(const e of G.un)if(e.alive&&hostile(own,e.own)&&hyp(e.x-u.x,e.y-u.y)<s.r*1.25)hurtU(e,130*s.m,s.ty,own);if(s.k==='prisma'){for(const e of G.un)if(e.alive&&hostile(own,e.own)&&hyp(e.x-s.cx,e.y-s.cy)<s.r*1.3)hurtU(e,120*s.m,s.ty,own);for(const q of G.S)if(hostile(own,q.own)&&hyp(q.x-s.cx,q.y-s.cy)<s.r+q.r)hurtS(q,90*s.m*u.t.sb,own)}svStop(p,1)}return true}
// towers
function build(pi,x,y,k){const p=G.pl[pi],A=AT[k];if(!A||p.scrap<A.cost||siteErr(x,y,pi,k))return null;p.st.tb++;gainXP(pi,10);p.scrap-=A.cost;
 const tw={id:++G.eid,own:pi,fac:p.fac,type:k,x,y,gry:gy(x,y),lvl:1,br:null,ang:-1.57,cd:0,mf:0,heat:0,spin:0,re:0,tg:null,spent:A.cost,on:true,hit:0};tw.ty=k==='art'?FA[p.fac].ty.roc:FA[p.fac].ty[k]||'E';tw.hp=tw.max=tStats(tw).max;makeTower(tw);G.tw.push(tw);
 if(k==='bar')makeGuards(tw);sfx(pi===G.me?'build':'');if(visible(x,y))fxBuild(tw);if(NETFX)netEv(['f',Math.round(x),Math.round(y),pi]);hint(pi,BD2[k]?'a_b_'+k:'a_tw_'+k);return tw}
const DRC=80;
function veinVis(dt){if((G.vT=(G.vT||0)-dt)>0)return;G.vT=.4;for(const v of L.veins){if(!v.seen&&visible(v.x,v.y)){v.seen=1;tip('a_xenv')}v.obj.visible=!!v.seen;v.obj.userData.glow.material.opacity=.14+.08*Math.sin(performance.now()/333+v.x)}}
function drillErr(v,pi){const p=G.pl[pi],h=p.hero;if(p.veh&&p.veh.on)return'Im Fahrzeug – erst aussteigen';if(v.dr&&G.tw.includes(v.dr))return'Hier steht schon ein Bohrturm';if(!h.alive)return'Dein Held ist gefallen';if(hyp(h.x-v.x,h.y-v.y)>BR)return'Zu weit vom Helden entfernt';if(!supplied(v.x,v.y,pi))return'Außerhalb deines Versorgungsnetzes – erst den Außenposten daneben errichten';if(p.scrap<DRC)return'Zu wenig Schrott ('+DRC+')';return''}
function buildDrill(pi,vi){const v=L.veins[vi],p=G.pl[pi];if(!v||drillErr(v,pi))return null;p.scrap-=DRC;p.st.tb++;gainXP(pi,15);
 const tw={id:++G.eid,own:pi,fac:p.fac,type:'dri',x:v.x,y:v.y,gry:gy(v.x,v.y),lvl:1,br:null,ang:0,cd:0,mf:0,heat:0,spin:0,re:0,tg:null,spent:DRC,on:true,hit:0,ty:'K',acc:0,vein:vi};tw.hp=tw.max=v.rich?520:420;makeTower(tw);G.tw.push(tw);v.dr=tw;
 if(visible(v.x,v.y)){boom(v.x,v.y,30,'#3fffc8',.6)}if(NETFX)netEv(['f',Math.round(v.x),Math.round(v.y),pi]);sfx(pi===G.me?'build':'');hint(pi,'a_xen');return tw}
function updDrill(tw,dt){const v=L.veins[tw.vein];tw.hit-=dt;tw.spin+=dt*(tw.on?9:1);if(tw.tur)tw.tur.rotation.y=tw.spin;if(!tw.on)return;
 tw.acc+=dt;const per=v&&v.rich?4.5:7;if(tw.acc>=per){tw.acc-=per;const p=G.pl[tw.own];p.xen=Math.min(250,(p.xen||0)+1);ftx(tw.own,{x:tw.x,y:tw.y,h:9,s:'+1 ✦',c:'#3fffc8',l:1.1})}
 const h=G.pl[tw.own].hero;if(h.alive&&hyp(h.x-tw.x,h.y-tw.y)<90&&tw.hp<tw.max)tw.hp=Math.min(tw.max,tw.hp+25*dt)}
function makeGuards(tw){const p=G.pl[tw.own];let best=null,bd=1e9;for(const e of L.edges)for(const q of e.p.pts){const d=hyp(q[0]-tw.x,q[1]-tw.y);if(d<bd){bd=d;best=q}}const st=rsF(p,uStats(p.fac,p.tl));st.hp*=1.3;st.gd=1;tw.gd=[];
 for(let k=0;k<FA[p.fac].u.n0-(p.fac==='kt'?1:0);k++){const a=k*2.1,u=mkUnit(tw.own,{...st},tw.x,tw.y,{mode:'guard',tw,gx:best[0]+Math.cos(a)*16,gy:best[1]+Math.sin(a)*16,rt:0});tw.gd.push(u)}}
function upTower(tw,br){if(tw.type==='dri')return false;const p=G.pl[tw.own],mk=br==null&&canMk(tw);if(br==null&&tw.lvl>=3&&!mk)return false;const c=upCost(tw,br);if(p.scrap<c)return false;if(br!=null&&((p.xen||0)<XB||isSup(tw.type)||tw.lvl<3||tw.br!=null))return false;
 p.scrap-=c;tw.spent+=c;if(br!=null){tw.br=br;p.xen-=XB}else if(mk)tw.mk=(tw.mk||0)+1;else tw.lvl++;const m=tStats(tw).max;tw.hp+=m-tw.max;tw.max=m;makeTower(tw);if(tw.gd)for(const g of tw.gd){g.t={...rsF(p,uStats(p.fac,p.tl)),gd:1};g.t.hp*=1.3*(1+.15*(tw.lvl-1)+.1*(tw.mk||0));g.t.dmg*=1+.1*(tw.mk||0);g.max=g.t.hp;g.hp=g.max}if(tw.own===G.me){sfx('build');fxBuild(tw)}return true}
function sellTower(tw){const p=G.pl[tw.own];p.scrap+=Math.round(tw.spent*.6);G.tw=G.tw.filter(t=>t!==tw);entG.remove(tw.obj);for(const g of tw.gd||[]){g.alive=0;entG.remove(g.obj);if(NETFX)netEv(['k',g.id,0],1)}G.un=G.un.filter(u=>u.tw!==tw);if(NETFX)netEv(['K',tw.id,0],1);if(tw.own===G.me)sfx('sell')}
function fxBuild(tw){V3(tw.x,tw.y,1,_v);for(let k=0;k<30;k++){const a=k/30*6.28;PSA.add(_v.x,_v.y,_v.z,Math.cos(a)*8,R(1,5),Math.sin(a)*8,.5,.5,OWNC[tw.own],2)}flash(_v,4,OWNC[tw.own],.3,2)}
function tIn(tw,s,v){return v.alive&&hostile(tw.own,v.own)&&(s.air||!flies(v))&&hyp(v.x-tw.x,v.y-tw.y)<=s.range+v.t.r*.5}
function updTower(tw,dt){if(tw.type==='dri'){updDrill(tw,dt);return}const s=tStats(tw);if(isSup(tw.type))updSup(tw,dt);tw.cd-=dt;tw.mf=Math.max(0,tw.mf-dt);tw.spin+=dt*(2+tw.lvl);tw.hit-=dt;if(tw.hit<=0&&tw.hp<tw.max)tw.hp=Math.min(tw.max,tw.hp+4*dt);
 if(tw.type==='art'&&tw.on){updArt(tw,s,dt);return}if(tw.type==='bar'||isSup(tw.type)||!tw.on){tw.beam=null;tw.bt=null;tw.heat=0;return}
 const vis=tw.vis;
 if(tw.type==='cry'){if(tw.cd<=0&&G.un.some(v=>tIn(tw,s,v))){tw.cd=s.rate;if(NETFX)netEv(['r',Math.round(tw.x),Math.round(tw.y),Math.round(s.range),DT[s.ty].c.slice(1)]);if(vis){G.fx.push({k:'ring',x:tw.x,y:tw.y,r:s.range,l:.5,m:.5,c:DT[s.ty].c});sfx('cry')}
  for(const v of G.un)if(tIn(tw,s,v)){v.slow=Math.max(v.slow,s.slow);v.slowT=1.3;hurtU(v,s.dmg,s.ty,tw.own)}}return}
 if(!tw.tg||!tIn(tw,s,tw.tg)||tw.re<=0){let b=null,bd=1e9;for(const v of G.un)if(tIn(tw,s,v)){const d=hyp(v.x-tw.x,v.y-tw.y)-(v.hero?60:0);if(d<bd){bd=d;b=v}}if(b!==tw.tg)tw.heat=0;tw.tg=b;tw.re=.2}tw.re-=dt;const e=tw.tg;
 if(!e){tw.heat=Math.max(0,tw.heat-dt);tw.beam=null;tw.bt=null;return}
 const want=Math.atan2(e.y-tw.y,e.x-tw.x);let da=((want-tw.ang+Math.PI*3)%(Math.PI*2))-Math.PI;tw.ang+=clamp(da,-dt*11,dt*11);da=wrapA(want-tw.ang);tw.pt=towerPitch(tw,e);
 const sl=v=>{if(s.fs){v.slow=Math.max(v.slow,s.fs);v.slowT=1}};
 if(tw.type==='las'){tw.heat=Math.min(1,tw.heat+dt*.5);const d=s.dmg*(1+tw.heat*s.ramp)*dt;hurtU(e,d,s.ty,tw.own);sl(e);const ch=[e];
  if(s.chain){let last=e;for(let c=0;c<s.chain;c++){let nb=null,nd=95;for(const o of G.un)if(tIn(tw,{...s,range:1e9},o)&&!ch.includes(o)){const dd=hyp(o.x-last.x,o.y-last.y);if(dd<nd){nd=dd;nb=o}}if(!nb)break;hurtU(nb,d*.6,s.ty,tw.own);ch.push(nb);last=nb}}
  tw.bt=ch[0];tw.beam=vis?ch:null;if(vis){if(Math.random()<dt*25)sparks(e.x,e.y,eh(e),2,DT[s.ty].c,5,.3,.4);sfx('las')}return}
 if(Math.abs(da)>.12||tw.cd>0)return;tw.cd=s.rate;tw.mf=.06;const mz=vis?towerMz(tw):muzzle(tw,22,tw.top+1.6),mh=mz[2],c=DT[s.ty].c;if(vis){towerHot(tw,mz,s.rate);tw.lf=performance.now()/1000;if(tw.type!=='roc'||Math.random()<.6)factFx(tw.fac,new THREE.Vector3(WX(mz[0]),mh,WZ(mz[1])),V3(e.x,e.y,eh(e)),tw.type!=='gat')}
 tw.nf=1;if(tw.type==='gat'){hurtU(e,s.dmg,s.ty,tw.own);sl(e);if(NETFX&&Math.random()<.5)netEv(['t',Math.round(mz[0]),Math.round(mz[1]),Math.round(e.x),Math.round(e.y),c.slice(1),6,-1,tw.id]);if(vis){G.fx.push({k:'tr',a:mz,b:ab(e.x+R(-3,3),e.y+R(-3,3),eh(e)),l:.05,m:.05,c,w:.07});sparks(e.x,e.y,eh(e),2,c,6,.2,.35);sfx('gat')}}
 else if(tw.type==='roc'){const n=tw.lvl>=3?2:1;for(let k=0;k<n;k++)G.pr.push({x:mz[0]-Math.sin(tw.ang)*(k-(n-1)/2)*7,y:mz[1]+Math.cos(tw.ang)*(k-(n-1)/2)*7,h0:mh-gy(mz[0],mz[1]),a:tw.ang+R(-.18,.18),v:180,tg:e,tx:e.x,ty:e.y,dt2:s.ty,dmg:s.dmg,sp:s.splash,own:tw.own,fs:s.fs,air:0,l:4,tr:0,tot:hyp(e.x-tw.x,e.y-tw.y),o:rocketMesh(),c});if(NETFX)netEv(['p',Math.round(mz[0]),Math.round(mz[1]),Math.round(e.x),Math.round(e.y)]);if(vis)sfx('roc')}}
function towerHot(tw,mz,rate){hot(tw,rate,BHC[tw.fac]);_bm.set(WX(mz[0]),mz[2],WZ(mz[1]));if(tw.fac!=='st'&&tw.fac!=='sk')return;if(tw.type!=='gat')puff(_bm,tw.ang,5,1.3);else if(Math.random()<.3)puff(_bm,tw.ang,1,.8)}
function muzzle(o,dist,h){return[o.x+Math.cos(o.ang)*dist,o.y+Math.sin(o.ang)*dist,h]}
// fortified structures shoot back
const fortTur=o=>o.parts?(o.st==='on'?o.parts.tur:null):L.bobj[o.i]?L.bobj[o.i].getObjectByName('tur'):null;
function fortMz(o,own){const t=fortTur(o);if(!t)return null;t.rotation.y=-o.ang-t.parent.rotation.y;const m=brlMz(o,t),fk=own>=0?G.pl[own].fac:null;if(hyp(m[0]-o.x,m[1]-o.y)>90)return null;hot(o,.35,BHC[fk]);_bm.set(WX(m[0]),m[2],WZ(m[1]));flash(_bm,1.3,own>=0?OWNC[own]:'#c060ff',.05,3);if((fk==='st'||fk==='sk')&&Math.random()<.3)puff(_bm,o.ang,1,.9);return m}
function updForts(dt){const sh=(o,own,rng,dmg,rate,c,h)=>{o.cd=(o.cd||0)-dt;let tg=null,bd=rng;for(const v of G.un){if(!v.alive||!hostile(own,v.own))continue;const d=hyp(v.x-o.x,v.y-o.y);if(d<bd){bd=d;tg=v}}
  if(tg){const w=Math.atan2(tg.y-o.y,tg.x-o.x);o.ang=turnA(o.ang||0,w,dt*9);if(o.cd<=0&&Math.abs(wrapA(w-o.ang))<.15){o.cd=rate;hurtU(tg,dmg,null,own);if(NETFX)netEv(['t',Math.round(o.x),Math.round(o.y),Math.round(tg.x),Math.round(tg.y),c.slice(1),7]);if(visible(o.x,o.y)){const mz=fortMz(o,own)||ab(o.x+Math.cos(o.ang)*20,o.y+Math.sin(o.ang)*20,h);G.fx.push({k:'tr',a:mz,b:ab(tg.x,tg.y,eh(tg)),l:.06,m:.06,c,w:.1});sfx('gat')}}}};
 for(const o of L.ops){if(o.st==='hive'){const co=G.mode==='coop';sh(o,-1,co?320:280,co?55:26,co?.35:.5,'#c060ff',10);if(co)o.hp=Math.min(o.max,o.hp+20*dt)}else if(o.st==='on'){o.hit-=dt;if(o.sh>0)o.sh-=dt;sh(o,o.own,(o.c?260:220)+(o.lv||0)*12,(o.c?24:15)*(1+.4*(o.lv||0)),.35,OWNC[o.own],o.c?9:4);if(o.hit<=0)o.hp=Math.min(o.max,o.hp+10*dt);
  const h=G.pl[o.own].hero;if(h.alive&&hyp(h.x-o.x,h.y-o.y)<130&&o.hp<o.max)o.hp=Math.min(o.max,o.hp+40*dt)}}
 for(const p of G.pl)if(p.alive){p.hit=(p.hit||0)-dt;sh(p,p.i,250+(p.bl||0)*12,22*(1+.28*(p.bl||0)),.45,OWNC[p.i],7);if(p.hit<=0&&!G.endP)p.hp=Math.min(p.max,p.hp+3*dt)}}
// AI
function aiStep(p){if(!p.alive)return;const h=p.hero,F=FA[p.fac];{const v=p.veh,c=VC[v.own+1];if(c&&p.scrap>c[0]+260+v.lvl*80&&(p.xen||0)>=c[1]+(v.lvl?4:0))vehBuy(p,true);if(v.lvl&&h.alive){const far=hyp(h.x-p.base[0],h.y-p.base[1])>520;if(far&&!v.on&&!v.cd)vehToggle(p);else if(!far&&v.on&&p.scrap>150)vehToggle(p)}}
 const myOps=L.ops.filter(o=>o.st==='on'&&o.own===p.i),myTw=G.tw.filter(t=>t.own===p.i);
 // threats near my base / supply
 const near=G.un.filter(u=>u.alive&&hostile(p.i,u.own)&&hyp(u.x-p.base[0],u.y-p.base[1])<700);
 // hero
 if(h.alive){const danger=near.filter(u=>hyp(u.x-p.base[0],u.y-p.base[1])<380).length;
  if(p.claim&&!(p.claim.st==='site'||p.claim.st==='ruin'))p.claim=null;
  if(danger>3||p.hp<p.max*.5){p.claim=null;h.hx=p.base[0]+R(-60,60);h.hy=p.base[1]+R(-60,60);h.order=0}
  else if(p.claim){const o=p.claim;if(hyp(h.x-o.x,h.y-o.y)<120){if(p.veh&&p.veh.on)vehToggle(p);if(!claimOp(o,p.i)&&p.scrap<(o.c?CPR:OPC))p.claim=null;else p.claim=null}else{h.hx=o.x;h.hy=o.y;h.order=1}}
  else{const cands=L.ops.filter(o=>(o.st==='site'||o.st==='ruin')&&hyp(o.x-p.base[0],o.y-p.base[1])<(o.c?1600:1150)).sort((a,b)=>hyp(a.x-p.base[0],a.y-p.base[1])-hyp(b.x-p.base[0],b.y-p.base[1]));
   const c=cands[0];if(c&&p.scrap>=(c.c?CPR:OPC)+30&&myTw.length>=3+2*myOps.length)p.claim=c;
   else if((G.t>720||G.pl.filter(q=>q.alive).length<=2)&&h.hp>h.max*.5){const ar=G.un.filter(u=>u.alive&&u.own===p.i&&u.mode==='path'&&!u.hero);let best=null,bd=-1;for(const u of ar){if(u.t.jug){best=u;break}const d=hyp(u.x-p.base[0],u.y-p.base[1]);if(d>bd){bd=d;best=u}}if(best){h.hx=best.x;h.hy=best.y;h.order=hyp(h.x-best.x,h.y-best.y)>200?1:0}
    if(p.orbCd<=0){const es=G.S.filter(s=>hostile(p.i,s.own)&&s.k==='tw'&&hyp(s.x-h.x,s.y-h.y)<400);if(es.length)orbital(p,es[0].x,es[0].y)}}
   else{const ho=myOps.filter(o=>!o.c).sort((a,b)=>a.hp/a.max-b.hp/b.max)[0];const zs=[{x:p.base[0],y:p.base[1]},...myOps];const g=ho&&ho.hp<ho.max*.7?ho:zs[Math.floor(G.t/25+p.i)%zs.length];if(hyp(h.hx-g.x,h.hy-g.y)>80){h.hx=g.x+R(-40,40);h.hy=g.y+R(-40,40)}}}
  if(p.abCd<=0&&G.un.filter(v=>v.alive&&hostile(p.i,v.own)&&hyp(v.x-h.x,v.y-h.y)<230).length>=4)ability(p)}
 if(p.orbCd<=0&&near.length>=6){let cx=0,cy=0;for(const u of near){cx+=u.x;cy+=u.y}orbital(p,cx/near.length,cy/near.length)}
 // auf den nächsten Posten sparen, solange die Basis nicht bedrängt wird
 if(h.alive&&!p.claim&&near.length<9&&p.hp>p.max*.6&&myOps.length<5&&myTw.length>=3+2*myOps.length&&p.scrap<OPC+30&&L.ops.some(o=>!o.c&&(o.st==='site'||o.st==='ruin')&&hyp(o.x-p.base[0],o.y-p.base[1])<1150))return
 if(p.claim&&p.scrap<OPC+60)return;
 // Xenit: drill free veins inside my supply once a few towers stand
 if(h.alive&&p.scrap>=DRC+40&&myTw.length>=3){const v=L.veins.find(v=>!(v.dr&&G.tw.includes(v.dr))&&supplied(v.x,v.y,p.i));if(v){if(hyp(h.x-v.x,h.y-v.y)<=BR-20){if(buildDrill(p.i,v.id))return}else if(!p.claim&&Math.random()<.35){h.hx=v.x+R(-40,40);h.hy=v.y+R(-40,40);h.order=1}}}
 if(aiGrow(p,myTw,myOps))return;
 // choose tower type by weaknesses seen
 const wk={};let air=0;for(const u of G.un)if(u.alive&&hostile(p.i,u.own)&&hyp(u.x-p.base[0],u.y-p.base[1])<1300){wk[u.t.wk]=(wk[u.t.wk]||0)+1;if(flies(u))air++}
 if(L.cen.st==='hive'){const c=L.waves[Math.min(G.hiveW,L.waves.length-1)];for(let q=0;q<c.length;q+=2){const T=ET[c[q]];wk[T.wk]=(wk[T.wk]||0)+c[q+1]*.6;if(T.air)air+=c[q+1]}}
 const have={};for(const t of myTw)have[t.type]=(have[t.type]||0)+1;
 let bestK=null,bs=-1e9;for(const k of AK){const ty=F.ty[k];let s=(wk[ty]||0)*2+R(0,1.5)-(have[k]||0)*1.6;if(k==='bar')s=(have.bar?-5:1.5)+R(0,1);if(air>2&&!AT[k].air)s-=3;if(air>2&&AT[k].air&&!myTw.some(t=>AT[t.type].air))s+=4;if(s>bs){bs=s;bestK=k}}
 const cap=99;
 if(myTw.length<cap&&p.scrap>=AT[bestK].cost){const sites=[{x:p.base[0],y:p.base[1],r:SRB},...myOps.map(o=>({x:o.x,y:o.y,r:o.c?SRC:SRO}))].filter(z=>h.alive&&hyp(z.x-h.x,z.y-h.y)<z.r+BR);if(!sites.length)return;
  // favour the zone with the fewest towers / most threat
  let best=null,bsc=-1e9;for(let q=0;q<36;q++){const z=sites[q%sites.length],a=R(0,6.28),r=R(60,z.r-40),x=z.x+Math.cos(a)*r,y=z.y+Math.sin(a)*r;if(siteErr(x,y,p.i))continue;const np=L.nearPath(x,y);if(np>140)continue;
   let cov=0;for(const e of L.edges)for(let j=0;j<e.p.pts.length;j+=4){const d=hyp(e.p.pts[j][0]-x,e.p.pts[j][1]-y);if(d<190)cov+=1-d/260}
   const crowd=myTw.filter(t=>hyp(t.x-x,t.y-y)<250).length;const sc=cov-crowd*1.5+(hyp(x-HIVE.x,y-HIVE.y)<hyp(p.base[0]-HIVE.x,p.base[1]-HIVE.y)?1:0)+R(0,1);if(sc>bsc){bsc=sc;best=[x,y]}}
  if(best){build(p.i,best[0],best[1],bestK);return}}
 // upgrades
 if(p.scrap>(G.t>300?150:260)&&p.tl<6&&Math.random()<(G.t>300?.6:.3)){const c=Math.round(120*(p.tl+1)*(F.uc||1));if(p.scrap>=c+60&&troopUp(p))return}
 if(p.scrap>160){const t=myTw.filter(t=>t.type!=='dri'&&(t.lvl<3||(t.br==null&&!isSup(t.type)&&(p.xen||0)>=XB))).sort((a,b)=>a.lvl-b.lvl)[0];if(t){if(t.lvl<3)upTower(t);else upTower(t,Math.random()<.5?0:1)}}
 // troop routing: centre → weakest hostile; some through the canyon toward a hostile neighbour
 if(G.t-(p.rtT||-99)>20){p.rtT=G.t;const foes=G.pl.filter(q=>q.alive&&hostile(p.i,q.i));if(!foes.length)return;
  const w={};for(const e of outE(4)){const j=other(e,4)-5;w[e]=0}const tgt=foes.slice().sort((a,b)=>a.hp/a.max-b.hp/b.max||hyp(a.base[0]-p.base[0],a.base[1]-p.base[1])-hyp(b.base[0]-p.base[0],b.base[1]-p.base[1]))[0];for(const e of outE(4))if(other(e,4)-5===tgt.i)w[e]=100;if(G.t<600)for(const e of outE(4)){const j=other(e,4)-5;if(foes.some(q=>q.i===j)&&!w[e])w[e]=35}p.split[4]=w;
  const fl=p.pers&&L.cen.st!=='hive'?30:p.pers?15:0,wb={};for(const e of outE(p.i)){const t=other(e,p.i);wb[e]=EDGES[e].k==='lane'?100:(t>=9&&foes.some(q=>NB_(t).includes(q.i))?fl:0)}p.split[p.i]=wb;
  if(L.cen.st==='on'&&hostile(p.i,L.cen.own)&&Math.random()<.5)p.focus=structs().find(s=>s.ref===L.cen)||null}}
const NB_=n=>[0,1,2,3].filter(i=>FW[i]===n||FS[i]===n);
// main update
function update(dt){if(G.over&&G.ended&&!G.net)return;G.t+=dt;
 for(const p of G.pl)if(p.pend){const h=p.hero,o=p.pend;if(!h.alive||o.st==='on')p.pend=null;else if(hyp(h.x-o.x,h.y-o.y)<130){p.pend=null;if(!claimOp(o,p.i))say(p.i,'Nicht genug Schrott.')}}
 econ(dt);hiveWaves(dt);veinVis(dt);for(const p of G.pl)updVeh(p,dt);
 const S=structs();G.S=S;
 G.offT-=dt;if(G.offT<=0){G.offT=.5;for(const tw of G.tw){tw.on=supplied(tw.x,tw.y,tw.own);tw.rad=radOn(tw.x,tw.y,tw.own)}G.gens=G.tw.filter(t=>t.type==='gen')}
 for(const u of G.un){const x0=u.x,y0=u.y,al=u.alive;updUnit(u,dt,S);if(u.hero&&u.own>=0&&al&&u.alive)heroInert(u,x0,y0,dt);if(u.sum!=null&&u.alive){u.sum-=dt;if(u.sum<=0)killU(u,-1)}}
 for(const u of G.un){if(!u.alive||u.t.fly||u.t.hv||flies(u))continue;for(const h of L.hz)if(hyp(u.x-h.x,u.y-h.y)<h.r){if(h.k==='lava')hurtU(u,16*dt,null,-1);else{hurtU(u,9*dt,null,-1);u.cor=2}if(u.own>=0&&u.hero&&!u.hzT){u.hzT=1;hint(u.own,'a_hazard')}}}
 for(const tw of G.tw)updTower(tw,dt);
 updForts(dt);
 for(const p of G.pr){p.l-=dt;if(p.tg&&p.tg.alive){p.tx=p.tg.x;p.ty=p.tg.y}const want=Math.atan2(p.ty-p.y,p.tx-p.x);let da=((want-p.a+Math.PI*3)%(Math.PI*2))-Math.PI;p.a+=clamp(da,-dt*7,dt*7);p.v=Math.min(520,p.v+dt*700);const st=p.v*dt;p.x+=Math.cos(p.a)*st;p.y+=Math.sin(p.a)*st;p.tr+=st;
  if(hyp(p.tx-p.x,p.ty-p.y)<12||p.l<0){p.dead=1;entG.remove(p.o);(p.pl||rocketPool).push(p.o);boom(p.x,p.y,p.sp*.5,p.c||'#ff8a3a',1.5);if(visible(p.x,p.y))crater(p.x,p.y,p.sp*.3);for(const v of G.un)if(v.alive&&hostile(p.own,v.own)&&(p.air||!flies(v))&&hyp(v.x-p.x,v.y-p.y)<p.sp+v.t.r*.5){hurtU(v,p.dmg,p.dt2,p.own);if(p.fs){v.slow=Math.max(v.slow,p.fs);v.slowT=1}}if(p.hk)for(const q of G.S)if(hostile(p.own,q.own)&&hyp(q.x-p.x,q.y-p.y)<p.sp*.5+q.r)hurtS(q,p.dmg*p.hk,p.own);if(p.hs)for(const q of G.S)if(hostile(p.own,q.own)&&hyp(q.x-p.x,q.y-p.y)<p.sp*.5+q.r)hurtS(q,p.dmg*.6*G.pl[p.own].hero.t.sb,p.own);
   if(visible(p.x,p.y)){ax.fillStyle='rgba(0,0,0,.2)';ax.beginPath();ax.arc(p.x,p.y,p.sp*.45,0,7);ax.fill();albDirty=1}}}
 G.pr=G.pr.filter(p=>!p.dead);
 for(const s of G.strikes){s.l-=dt;if(s.l<=0&&!s.done){s.done=1;for(const v of G.un)if(v.alive&&hostile(s.own,v.own)&&hyp(v.x-s.x,v.y-s.y)<110)hurtU(v,260*(s.k||1),null,s.own);for(const t of G.S)if(hostile(s.own,t.own)&&hyp(t.x-s.x,t.y-s.y)<110+t.r)hurtS(t,320*(s.k||1),s.own);
  boom(s.x,s.y,s.k?58:80,'#ffd090',1);G.shake=Math.max(G.shake||0,s.k?.6:1);sfx('big');ax.fillStyle='rgba(0,0,0,.4)';ax.beginPath();ax.arc(s.x,s.y,70,0,7);ax.fill();albDirty=1}}G.strikes=G.strikes.filter(s=>s.l>-.4);
 stepShots(dt);for(const f of G.fx)f.l-=dt;G.fx=G.fx.filter(f=>f.l>0);
 for(const t of G.tx){t.l-=dt;t.h+=dt*4}G.tx=G.tx.filter(t=>t.l>0);
 G.shake=Math.max(0,G.shake-dt*2);
 G.un=G.un.filter(u=>u.alive||u.hero||(u.tw&&G.tw.includes(u.tw)));
 if(!G.endP&&G.t>720&&G.mode!=='coop'){G.endP=1;sayAll(()=>'ENDPHASE: Alle Schilde versagen – Basen heilen nicht mehr, Gebäude nehmen viel mehr Schaden!',5000);hintAll('a_endp')}
 if(G.t>=1200&&!G.over&&G.mode!=='coop'){const al=G.pl.filter(q=>q.alive).sort((a,b)=>b.hp/b.max-a.hp/a.max);const w=al[0];G.winP=w.i;for(const q of al.slice(1))q.place=0;al.slice(1).forEach((q,i)=>{q.alive=0;q.place=i+2});victory(ally(w.i,G.me));return}
 G.aiT-=dt;if(G.aiT<=0){G.aiT=.25;G.aiI=((G.aiI||0)+1)%4;const p=G.pl[G.aiI];if(p.ai||window.__simAll)aiStep(p)}
 if(G.mode!=='coop'||1)checkEnd()}

// messaging helpers (local player or remote via net)
function say(pi,s,ms){if(pi==null||pi<0||!G.pl[pi])return;if(pi===G.me)toast(s,ms);else if(G.pl[pi].rc&&!G.pl[pi].ai&&NETFX)netEv(['m',pi,s,ms||2800],1)}
function sayAll(f,ms){for(const p of G.pl){const s=f(p.i);if(s)say(p.i,s,ms)}}
function hint(pi,id){if(pi==null||pi<0||!G.pl[pi])return;if(pi===G.me)tip(id);else if(G.pl[pi].rc&&!G.pl[pi].ai&&NETFX)netEv(['h',pi,id],1)}
function hintAll(id){for(const p of G.pl)hint(p.i,id)}
function ftx(pi,o){if(pi==null||pi<0||!G.pl[pi])return;if(pi===G.me)G.tx.push(o);else if(G.pl[pi].rc&&!G.pl[pi].ai&&NETFX)netEv(['x',pi,Math.round(o.x),Math.round(o.y),o.s,o.c.slice(1)],1)}
function heroInert(u,x0,y0,dt){const v=G.pl[u.own].veh,c=ctlOf(u.own);inert(u,x0,y0,v&&v.on?v.lvl:0,dt,!!c&&Math.abs(c.mx)+Math.abs(c.my)>.15,u.t.sp,W-40,H-40)}
const ctlOf=i=>i===G.me?G.ctl:(G.pl[i].rc&&!G.pl[i].ai?G.pl[i].ctl:null);
const troopX=p=>p.tl>=2?XT:0;
function troopUp(p){const c=Math.round(120*(p.tl+1)*(FA[p.fac].uc||1));if(p.scrap<c||p.tl>=6||(p.xen||0)<troopX(p))return false;p.xen-=troopX(p);p.scrap-=c;p.tl++;return true}
// ---------- hero vehicles (5 tiers per faction) ----------
const VC=[null,[140,0],[200,3],[300,6],[420,10],[560,14]];
const VEHF={
 st:[null,{n:'Hover-Bike „Sense“',hull:310,sh:0,sp:1.95},{n:'Hover-Quad „Keiler“',hull:540,sh:220,rt:5,rb:5,rs:1.2,sk:.8,br:74,hl:.025,sp:1.7},
  {n:'Hover-Jeep „Henker“',hull:900,sh:0,sp:1.5,w:{n:'Bord-Gatling',st:'tr',sz:1.5,fc:'#ffa52a',ty:'K',dmg:13,rate:.09,range:175}},
  {n:'Mechpanzer „Grabstein“',hull:1400,sh:0,sp:1.3,w:{n:'Zwillingskanone',st:'pu',tw:4.5,fc:'#ff2a0c',ty:'K',dmg:52,rate:.42,range:230,pierce:3}},
  {n:'Schwerer Mechpanzer „Totenkönig“',hull:1900,sh:900,rt:5,rb:12,rs:4,sk:1.15,br:112,hl:.035,sp:1.12,w:{n:'Zwillingskanone',st:'pu',tw:4.5,fc:'#ff2a0c',ty:'K',dmg:60,rate:.42,range:240,pierce:3},m:{dmg:200,rate:1.5,splash:62,ty:'F',c:'#ff8a3a'}}],
 kt:[null,{n:'Aasfliege',hull:290,sh:0,sp:2.0},{n:'Sprungkäfer',hull:600,sh:190,rt:5,rb:5,rs:1.2,sk:.8,br:74,hl:.025,sp:1.65},
  {n:'Säureraupe',hull:950,sh:0,sp:1.45,w:{n:'Säurespucke',st:'bl',fc:'#a8ff30',ty:'T',dmg:40,rate:.35,range:200,splash:22}},
  {n:'Stachelpanzer-Käfer',hull:1450,sh:0,sp:1.28,w:{n:'Gift-Stachel-MG',st:'nd',tw:3,fc:'#9aff30',ty:'T',dmg:24,rate:.2,range:175}},
  {n:'Schwarmmutter',hull:2000,sh:800,rt:5,rb:12,rs:4,sk:1.15,br:112,hl:.035,sp:1.1,w:{n:'Gift-Stachel-MG',st:'nd',tw:3,fc:'#9aff30',ty:'T',dmg:28,rate:.2,range:185},m:{n:'Säureball',dmg:210,rate:2,splash:72,ty:'T',c:'#b8ff30'}}],
 sk:[null,{n:'Sumpfraptor',hull:340,sh:0,sp:2.05},{n:'Panzerkroko',hull:680,sh:150,rt:5,rb:5,rs:1.2,sk:.8,br:74,hl:.025,sp:1.6},
  {n:'Kriegswaran mit Hakenwerfer',hull:1000,sh:0,sp:1.45,w:{n:'Bogenschützen',st:'ar',fc:'#ff9a40',ty:'K',dmg:14,rate:.11,range:180}},
  {n:'Dornenrücken mit Voodoo-Turm',hull:1500,sh:0,sp:1.27,w:{n:'Stachelsalve',st:'nd',fn:3,sz:1.5,fc:'#ffe0a0',ty:'K',dmg:50,rate:.45,range:220,pierce:3}},
  {n:"Gor'Moth mit Kampfturm",hull:2150,sh:700,rt:5,rb:12,rs:4,sk:1.15,br:112,hl:.035,sp:1.1,w:{n:'Feueratem',ty:'F',dmg:22,rate:.1,range:140,cone:1},m:{dmg:180,rate:1.7,splash:66,ty:'F',c:'#ff6a1a'}}],
 ar:[null,{n:'Springspinne',hull:290,sh:0,sp:2.0},{n:'Rennspinne',hull:540,sh:220,rt:5,rb:5,rs:1.2,sk:.8,br:74,hl:.025,sp:1.7},
  {n:'Giftläufer',hull:880,sh:0,sp:1.5,w:{n:'Giftbolzen',st:'nd',sz:1.8,fc:'#c080ff',ty:'T',dmg:30,rate:.28,range:190}},
  {n:'Netzfestung',hull:1400,sh:0,sp:1.28,w:{n:'Netzkanone',st:'wb',fc:'#d8f0ff',ty:'C',dmg:42,rate:.5,range:210,splash:34,slow:.45}},
  {n:'Brutwagen-Koloss',hull:1900,sh:850,rt:5,rb:12,rs:4,sk:1.15,br:112,hl:.035,sp:1.12,w:{n:'Netzkanone',st:'wb',fc:'#d8f0ff',ty:'C',dmg:48,rate:.5,range:220,splash:36,slow:.45},m:{dmg:170,rate:1.6,splash:72,ty:'T',c:'#c080ff'}}],
 lu:[null,{n:'Knochengleiter',hull:270,sh:0,sp:2.0},{n:'Rippenschlitten',hull:460,sh:290,rt:5,rb:5,rs:1.2,sk:.8,br:74,hl:.025,sp:1.7},
  {n:'Gebeinläufer',hull:850,sh:0,sp:1.5,w:{n:'Blitzbogen',st:'zz',sz:.8,fc:'#fff070',ty:'E',dmg:30,rate:.4,range:190,chain:2}},
  {n:'Grabkoloss',hull:1350,sh:0,sp:1.28,w:{n:'Kettenblitz',st:'zz',sz:1.35,fc:'#fff070',ty:'E',dmg:44,rate:.48,range:210,chain:4}},
  {n:'Totenschiff',hull:1700,sh:1100,rt:5,rb:12,rs:4,sk:1.15,br:112,hl:.035,sp:1.12,w:{n:'Kettenblitz',st:'zz',sz:1.35,fc:'#fff070',ty:'E',dmg:50,rate:.48,range:220,chain:4},m:{dmg:210,rate:1.6,splash:60,ty:'E',c:'#fff070'}}]};
const VD=p=>p.veh&&p.veh.lvl?VEHF[p.fac][p.veh.lvl]:null;
function vehAbsorb(u,d){if(!u.hero||u.own<0)return false;const p=G.pl[u.own],v=p.veh;if(!v||!v.on)return false;
 if(garHit(v,VD(p),d)){v.hp=0;v.cd=25;vehSet(p,0);if(NETFX)netEv(['b',Math.round(u.x),Math.round(u.y),40,'ff9a40',2]);if(u.vis)boom(u.x,u.y,40,'#ff9a40',2);say(p.i,'Fahrzeug zerstört – Reparatur 25 s',2500)}return true}
function vehSet(p,on){const v=p.veh,h=p.hero;v.on=on?1:0;const m=h.hp/h.max;h.t=heroStats(p);h.max=h.t.hp;h.hp=h.max*m;h.cd=Math.min(h.cd,.2)}
function vehToggle(p){const v=p.veh,h=p.hero;if(!v.lvl||!h.alive)return false;if(v.on){vehSet(p,0);if(NETFX)netEv(['z',Math.round(h.x),Math.round(h.y),p.i]);return true}if(v.cd>0)return false;vehSet(p,1);if(NETFX)netEv(['z',Math.round(h.x),Math.round(h.y),p.i]);if(h.vis)sparks(h.x,h.y,3,30,OWNC[p.i],10,.5,.7);return true}
function vehBuy(p,anywhere){const v=p.veh,h=p.hero,c=VC[v.own+1];if(!c||p.scrap<c[0]||(p.xen||0)<c[1])return false;if(!anywhere&&(!h.alive||hyp(h.x-p.base[0],h.y-p.base[1])>300))return false;
 p.scrap-=c[0];p.xen-=c[1];v.own++;gainXP(p.i,20);if(p.ai)vehPick(p,v.own,true);return true}
function vehPick(p,l,anywhere){const v=p.veh,h=p.hero;if(!(l>=1&&l<=v.own)||!h.alive)return false;if(!anywhere&&hyp(h.x-p.base[0],h.y-p.base[1])>300)return false;const was=v.on;if(l!==v.lvl){if(was)vehSet(p,0);garSel(v,VEHF[p.fac],l)}if(!v.on&&!(v.cd>0)&&(was||!p.ai))return vehToggle(p);return true}
function updVeh(p,dt){const v=p.veh;if(!v||!v.lvl)return;v.mcd=Math.max(0,(v.mcd||0)-dt);if(v.on&&!p.hero.alive)vehSet(p,0);garTick(v,VEHF[p.fac],dt);if(v.on)garHeal(v,VD(p),p.hero,G.un.filter(u=>!u.hero&&!u.t.jug&&u.own>=0&&ally(p.i,u.own)),dt,u=>u.vis&&!window.__sim)}
/* Fahrgestell-Richtung (steht am Modell) und Hitze des Bordgeschützes */
const vma=(own,a)=>{const o=G.pl[own].vo;return o&&o.userData.ma!=null?vehBody(o,o.userData.ma,a):a};
function vehHot(own,rate,k=1){const p=G.pl[own],v=p&&p.veh;if(v)hot(v,rate,BHC[p.fac],k)}
function vehShot(k,x1,y1,h1,x2,y2,h2,c,w,ev,own){const vis=visible(x1,y1)||visible(x2,y2);if(NETFX)netEv(['v',Math.round(x1),Math.round(y1),+h1.toFixed(1),Math.round(x2),Math.round(y2),+h2.toFixed(1),SHK.indexOf(k),c.slice(1),+w.toFixed(1),own??-1]);shotFx(k,x1,y1,h1,x2,y2,h2,c,ev,w,vis)}
const vehMz=u=>{const o=G.pl[u.own]&&G.pl[u.own].vo,T=o&&gunTip(o);return T?[T[0]*10,T[1],Math.max(T[2]*8,2)]:[30,3.6,4.5]};
function vehMain(u,tx,ty){const p=G.pl[u.own],v=p.veh,V=VD(p);if(!v||!v.on||!V||!V.m||v.mcd>0)return;v.mcd=V.m.rate;v.gf=G.t;const m=1+.1*(u.lvl-1),own=u.own,M=V.m,a=u.a,[zf,zh]=vehMz(u),m0=visible(u.x,u.y)&&vehTip(u,p.vo,a,vma(own,a),0)||[u.x+Math.cos(a)*zf,u.y+Math.sin(a)*zf,zh];vehHot(own,1.5);
 vehShot('sh',m0[0],m0[1],m0[2],tx,ty,.6,M.c,1.1,[[1e9,()=>{
  for(const q of G.un)if(q.alive&&hostile(own,q.own)&&!flies(q)&&hyp(q.x-tx,q.y-ty)<M.splash+q.t.r*.5)hurtU(q,M.dmg*m,M.ty,own);
  for(const s of structs())if(hostile(own,s.own)&&hyp(s.x-tx,s.y-ty)<M.splash+s.r)hurtS(s,M.dmg*m*.5,own);
  if(NETFX)netEv(['b',Math.round(tx),Math.round(ty),M.splash,M.c.slice(1),2]);if(visible(tx,ty)){const nb=G.nb;G.nb=1;boom(tx,ty,M.splash,M.c,2);G.nb=nb;if(M.c==='#b8ff30')acidTrail(tx,ty,9,tx+R(-20,20),ty+R(-20,20));G.shake=Math.max(G.shake,.25);sfx('big')}}]],own);
 if(visible(u.x,u.y)){V3(m0[0],m0[1],m0[2],_v);if(p.fac==='st'||p.fac==='sk')puff(_v,a,7,1.4);flash(_v,4,M.c,.15,3);sfx('rai')}}
function aoeW(u,x,y,r,d,ty){const own=u.own;for(const q of G.un)if(q.alive&&hostile(own,q.own)&&hyp(q.x-x,q.y-y)<r+q.t.r*.5)hurtU(q,d,ty,own);if(NETFX)netEv(['b',Math.round(x),Math.round(y),r,DT[ty].c.slice(1),1.5]);if(visible(x,y))boom(x,y,r,DT[ty].c,1.5)}

/* Rostfront-Gore & Explosionen für Arena-Einheiten */
const FKF=['st','kt','sk','ar','lu'];
function ubk(u){return bkOf(u.t.bio,u.own>=0?G.pl[u.own].fac:null)}
function uGore(u){{const q=u.obj.userData;if(q.hda||q.hdt){if(u.hero){const q=G.pl[u.own];factBoom(q?q.fac:'st',u.x,u.y,2);if(q&&q.fac==='kt')for(let i=0;i<4;i++)splat(u.x+R(-24,24),u.y+R(-24,24),R(7,13),'g');return}HDX.die(u);if(u.tw){u.obj=unitObj(u.own,u.t,0,u.code);u.obj.visible=false;entG.add(u.obj)}return}}const fk=u.own>=0?G.pl[u.own].fac:null,big=u.t.jug||u.hero;goreDie(u.obj,ubk(u),big||Math.random()<.3,big?2:1,u.x,u.y,u.hero||!!u.tw);if(fk&&(big||Math.random()<.25))factBoom(fk,u.x,u.y,big?2:.8)}
