import re,sys,os
src=open(os.path.dirname(os.path.abspath(__file__))+'/../index.html').read().split('\n')
css=src[src.index('<style>')+1:src.index('</style>')]
head='\n'.join(src[:src.index('<style>')]).replace('<title>Iron Rift – Tower Defense</title>','<title>Iron Rift – Arena</title>')
head=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="Iron Rift Arena: a 3D sci-fi tower defense battle for four factions. A native hive in the map centre sends waves down a route network to four corner bases; players pick humans, insectoids, lizards, spiders or energy beings, stream troops through junctions with percentage splits, build towers near their hero, capture outposts and the centre, and fight to be the last base standing. Twin-stick hero control, skill tree, AI opponents.">',head)
i0=[i for i,l in enumerate(src) if l.startswith('<script type="importmap">')][0]
i1=[i for i,l in enumerate(src) if l.startswith('/* ---------- fog of war')][0]
d=os.path.dirname(os.path.abspath(__file__))+'/'
js=''.join(open(d+f).read() for f in ['a0_heads.js','a1_data.js','a2_world.js','a3_models.js','a4_sim.js','a4b_build.js','a5_render.js','a6_ui.js','a6b_bau.js','a7_net.js','a8_hd.js'])
out=head+'\n<style>\n'+'\n'.join(css)+'\n'+open(d+'extra.css').read()+'</style>\n</head>\n<body>\n'+open(d+'body.html').read()+'\n'.join(src[i0:i1])+'\n'+js+'</script>\n</body>\n</html>\n'
out=out.replace("new THREE.PerspectiveCamera(36,1,1,700)","new THREE.PerspectiveCamera(36,1,1,2200)")
open(os.path.dirname(os.path.abspath(__file__))+'/../arena.html','w').write(out)
print(len(out))
