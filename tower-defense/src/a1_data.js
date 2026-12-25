/* ========== ARENA: data ========== */
DT.T={n:'Toxin',c:'#7aff3a'};
Object.assign(ET.sc,{rng:24});Object.assign(ET.ru,{rng:22});Object.assign(ET.br,{rng:105,mel:30,fm:.6,nm:1.15});Object.assign(ET.sh,{rng:85,mel:26,fm:1.05,nm:.55});Object.assign(ET.fl,{rng:30});
ET.gh={n:'Kollektiv-Ghul',d:'Halb Leiche, halb Maschine. Zäh, langsam. Gift zersetzt sein Fleisch.',hp:120,sp:40,b:8,r:12,atk:12,iv:1,bio:'r',wk:'T',g:'h',rng:24,m:'cy'};
const OWNC=['#5ae0ff','#ff9a3a','#ff4ad0','#9aff5a'],NPCC='#b45cff',FOEC=['#ff3a2c','#ffb21e','#ff4fb4'],FRC=['#5ae0ff','#4dff9a','#a8ffcf','#d8fff0'];
/* Farben immer aus eigener Sicht: ich türkis, Verbündete grün, Gegner rot, gelb, pink */
function setOWN(me,team){let f=0,a=1;for(let i=0;i<4;i++)OWNC[i]=i===me?FRC[0]:team[i]===team[me]?FRC[a++]:FOEC[f++]}
// tower archetypes (shared mechanics), faction decides damage type + name
const AT={gat:{dmg:6,range:175,rate:.13,air:1,cost:60},roc:{dmg:36,range:225,rate:1.5,splash:62,cost:100},las:{dmg:20,range:190,rate:0,ramp:2,air:1,cost:120},cry:{dmg:9,range:140,rate:1.1,slow:.35,air:1,cost:80},bar:{dmg:9,range:170,rate:.8,cost:90},
 art:{dmg:85,range:430,rate:4.4,splash:72,cost:180,min:90},wal:{dmg:0,range:0,rate:9,cost:60},gen:{dmg:0,range:0,rate:9,cost:150},rep:{dmg:0,range:0,rate:9,cost:120},cmp:{dmg:0,range:0,rate:9,cost:190},rec:{dmg:0,range:0,rate:9,cost:140}};
AT.dri={dmg:0,range:0,rate:9,cost:80};
const AK=['gat','roc','las','cry','bar'];const XB=6,XT=4;
const FA={
 st:{n:'Stahlbund',r:'Menschen',lead:'Kommandantin Serra Vahn',hero:'ARES-7',c:'#5ae0ff',ty:{gat:'K',roc:'F',las:'E',cry:'C',bar:'K'},
  tn:{gat:'Gatling',roc:'Raketen',las:'Laser',cry:'Kryo',bar:'Exo-Kaserne'},
  u:{n:'Exo-Soldat',m:'sol',hp:150.92,dmg:14.31,rate:.8,rng:70,mel:24,fm:1,nm:.6,sp:52,ty:'K',wk:'T',n0:3,air:1},j:{k:1,rng:95,fm:1.1,nm:.75},perk:'Fernkampf: Türme +12 % Reichweite, Soldaten schießen auf Abstand. Drei wechselbare Handwaffen mit eigener Salve. Vier Schadensarten.',weak:'Im Nahkampf nur 60 % Schaden – wer sie stellt, bricht sie. Keine Gift-Waffen, schwach gegen Toxin.',
  d:'Die letzten Menschen. Exo-Rüstungen, Kampfrahmen und für jede Bedrohung das passende Geschütz.',tr:1.12,td:.8,sb:.8,uhp:1,hhp:1},
 kt:{n:"Kh'tar-Schwarm",r:'Insektoide',lead:'Schwarmkönigin Ixa',hero:'Königin Ixa',c:'#b8e030',ty:{gat:'K',roc:'T',las:'T',cry:'C',bar:'T'},
  tn:{gat:'Stachelwerfer',roc:'Säurespucker',las:'Giftstrahl',cry:'Frostnest',bar:'Brutstock'},
  u:{n:'Schwarmkrieger',m:'mantis',hp:66,dmg:5.15,rate:.55,rng:58,mel:22,fm:.35,nm:1.1,ch:1,sp:78,ty:'T',wk:'F',n0:5},j:{k:1.37,rng:80,fm:.5,nm:1.25},perk:'Nahkampf und Belagerung: Trupps aus 5 schnellen Kriegern stürmen auf den Gegner und zerlegen Gebäude. Aufrüstung 25 % billiger. Die Königin heilt sich mit jedem Hieb.',weak:'Auf Distanz nur 35 % Schaden – halte sie auf Abstand. Einzelne Krieger sind zerbrechlich. Kein Feuer, keine Energie.',
  d:'Gottesanbeterartige Jäger mit Sensenarmen. Sie überrennen alles durch schiere Masse.',tr:1.1,td:1.75,sb:2.6,uhp:1.15,hhp:1.95,uc:.75},
 sk:{n:'Skarr-Horde',r:'Echsen',lead:'Kriegshäuptling Grath',hero:'Grath',c:'#e0a040',ty:{gat:'T',roc:'F',las:'F',cry:'K',bar:'K'},
  tn:{gat:'Giftspeier',roc:'Feuerschleuder',las:'Flammenlanze',cry:'Erdstampfer',bar:'Kriegslager'},
  u:{n:'Skarr-Schlächter',m:'lizard',hp:122,dmg:9.1,rate:.9,rng:66,mel:24,fm:.35,nm:1.15,ch:1,sp:54,ty:'F',wk:'C',n0:3},j:{k:.82,rng:75,fm:.4,nm:1.35},perk:'Nahkampf: zähe Schlächter mit wuchtigen Hieben, Truppen +22 % Leben. Der Sumpfhydra kommt keiner zu nah. Stark gegen Gebäude.',weak:'Auf Distanz nur 35 % Schaden, Türme −10 % Reichweite. Keine Energie, kein Kryo.',
  d:'Hässliche, zähe Echsenkrieger. Sie lieben den Nahkampf und Feuer – und hassen die Kälte.',tr:.9,td:1.12,sb:1.9,uhp:1.22,hhp:1.25},
 ar:{n:'Arachnae',r:'Spinnenwesen',lead:"Matriarchin Sel'Vyra",hero:"Sel'Vyra",c:'#c080ff',ty:{gat:'T',roc:'K',las:'E',cry:'C',bar:'T'},
  tn:{gat:'Netzwerfer',roc:'Stachelmörser',las:'Seelenstrahl',cry:'Frostweber',bar:'Brutkammer'},
  u:{n:'Weberin',m:'spider',hp:102.9,dmg:10.96,rate:.8,rng:62,mel:24,fm:.85,nm:.95,sp:60,ty:'T',wk:'F',n0:3,slow:.18,air:1},j:{k:1,rng:70,fm:.85,nm:1},perk:'Allrounder: Weberinnen kämpfen nah und fern fast gleich gut und verlangsamen, was sie treffen. Türme ebenso.',weak:'In keiner Distanz die Beste. Kein Feuer, Truppen brennen leicht.',
  d:'Achtbeinige Weberinnen, die ihre Beute einspinnen und vergiften. Geduldig und tödlich.',tr:1.05,td:1.17,sb:1.6,uhp:1,hhp:1.55,slow:.1},
 lu:{n:'Lumen-Chor',r:'Energiewesen',lead:'Aion, der erste Funke',hero:'Aion',c:'#fff070',ty:{gat:'E',roc:'E',las:'E',cry:'C',bar:'E'},
  tn:{gat:'Funkenwerfer',roc:'Blitzschlag',las:'Lichtlanze',cry:'Stillstand',bar:'Lichtchor'},
  u:{n:'Funkengeist',m:'spark',hp:105,dmg:17.06,rate:.9,rng:80,mel:24,fm:1.1,nm:.45,sp:58,ty:'E',wk:'C',n0:3,air:1},j:{k:.97,rng:100,fm:1.2,nm:.5},perk:'Größter Fernkampfschaden und weiteste Truppenreichweite. Gleitet über den Boden.',weak:'Hilflos im Nahkampf (45 % Schaden) – stürmen! Fast nur Energie: Psi-Schilde blocken sie. Erstarrt unter Kryo.',
  d:'Wesen aus Blitzen und Licht. Sie kennen keinen Körper, nur Hunger nach Energie.',tr:1,td:1.09,sb:.85,uhp:1,hhp:1}
};
const FK=Object.keys(FA);
const AMAPS=[
 {n:'Kessel von Thar',d:'Ein Krater voller Schlacke. In der Mitte pulsiert der Brutkern des Kollektivs. Seitlich führen enge Flankenschluchten mit Lava direkt zu den Nachbarn.',
  nat:'Kollektiv',natL:'der Synod',pal:{lo:'#2a1a14',hi:'#a8683c',cl:'#3a2418',fl:'#5e4430'},seed:71,w:'embers',lt:{sky:0xffc0a0,gr:0x30140c,sun:0xffd0b0,si:2.7,fog:0x1e100a},hz:'lava',
  waves:[['sc',6],['sc',8],['sc',6,'gh',2],['gh',4,'sc',6],['br',1,'sc',8],['gh',5,'sc',8],['br',2,'gh',4],['sc',12,'br',2],['gh',8,'br',2],['br',3,'gh',6,'sc',10]]},
 {n:'Kristallkrater Veyra',d:'Ein eisiger Krater, in dessen Mitte die Vael-Brut nistet. Ihre Flieger ignorieren Schluchten. Die Flankenwege sind vergiftet.',
  nat:'Vael-Brut',natL:"Brutmutter Ysh'Kara",pal:{lo:'#0c1a26',hi:'#8ab6c8',cl:'#1a3040',fl:'#243a48'},seed:83,w:'snow',lt:{sky:0xa0d8ff,gr:0x0a1a2a,sun:0xd0f0ff,si:2.4,fog:0x08141e},hz:'acid',alien:1,
  waves:[['ru',6],['ru',8],['ru',6,'sh',1],['fl',3,'ru',6],['sh',2,'ru',8],['fl',4,'sh',2],['ru',12,'fl',3],['sh',3,'fl',4,'ru',6],['sh',4,'ru',12],['fl',6,'sh',4,'ru',10]]}
];
const HIVE={x:1600,y:900};
const BASES=[[330,1500],[330,300],[2870,300],[2870,1500]];
// route network, built for base 0 (SW) and mirrored → identical for all four players
const mir=(p,i)=>[i===2||i===3?W-p[0]:p[0],i===1||i===2?H-p[1]:p[1]];
const T_BJ=[[330,1500],[560,1400],[760,1250],[1000,1190]],T_JC=[[1000,1190],[1210,1060],[1400,1010],[1530,940],[1600,900]];
const T_BW=[[330,1500],[200,1260],[290,1060],[170,900]],T_BS=[[330,1500],[620,1650],[1000,1560],[1350,1670],[1600,1580]];
const T_JW=[[1000,1190],[800,1070],[560,1000],[340,930],[170,900]],T_JS=[[1000,1190],[1160,1360],[1380,1470],[1600,1580]];
// nodes: 0-3 bases, 4 centre, 5-8 junctions, 9 west, 10 north, 11 east, 12 south
const NODES=[...BASES,[HIVE.x,HIVE.y],...[0,1,2,3].map(i=>mir(T_BJ[3],i)),[170,900],[1600,220],[3030,900],[1600,1580]];
const NN=['Basis','Basis','Basis','Basis','Zentrum','Gabelung','Gabelung','Gabelung','Gabelung','Westschlucht','Nordschlucht','Ostschlucht','Südschlucht'];
const FW=[9,9,11,11],FS=[12,10,10,12];
const EDGES=[];[0,1,2,3].forEach(i=>{const m=t=>t.map(p=>mir(p,i)),J=5+i;
 EDGES.push({a:i,b:J,pts:m(T_BJ),k:'lane'},{a:J,b:4,pts:m(T_JC),k:'lane'},{a:i,b:FW[i],pts:m(T_BW),k:'flank'},{a:i,b:FS[i],pts:m(T_BS),k:'flank'},{a:J,b:FW[i],pts:m(T_JW),k:'cross'},{a:J,b:FS[i],pts:m(T_JS),k:'cross'})});
const outE=n=>EDGES.map((e,k)=>e.a===n||e.b===n?k:-1).filter(k=>k>=0);
const other=(e,n)=>EDGES[e].a===n?EDGES[e].b:EDGES[e].a;
