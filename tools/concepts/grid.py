import sys
from PIL import Image,ImageDraw,ImageFont
# grid.py out.png title tagCur tagA tagB
out,title,*tags=sys.argv[1:]
rs=[('inf','Infanterie'),('scout','Späher'),('sup','Heiler'),('elite','Elite'),('art','Artillerie'),('heavy','Schwer'),('titan','Titan')]
f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',20);fb=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',26)
cell=230;cols=['Aktuell','Neu A','Neu B'][:len(tags)]
W=Image.new('RGB',(130+cell*len(tags),60+cell*len(rs)),'#120e0c');d=ImageDraw.Draw(W);d.text((10,14),title,font=fb,fill='#ffd166')
for j,c in enumerate(cols):d.text((130+j*cell+10,34),c,font=f,fill='#d8cfc4')
for i,(r,n) in enumerate(rs):
    d.text((8,60+i*cell+cell//2-10),n,font=f,fill='#d8cfc4')
    for j,t in enumerate(tags):
        try:im=Image.open(f'p_{t}_{r}.png').resize((cell-6,cell-6))
        except Exception: continue
        W.paste(im,(130+j*cell+3,60+i*cell+3))
W.save(out)
