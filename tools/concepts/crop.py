import sys
from PIL import Image,ImageChops
tag=sys.argv[1]
for r in ['inf','scout','sup','elite','art','heavy','titan','hero']:
    try:a=Image.open(f'f_{tag}_{r}.png').convert('RGB')
    except Exception: continue
    bg=Image.new('RGB',a.size,(0x9a,0x94,0x88))
    d=ImageChops.difference(a,bg).convert('L').point(lambda v:255 if v>38 else 0)
    bb=d.getbbox() or (0,0,a.width,a.height)
    x0,y0,x1,y1=bb;side=int(max(x1-x0,y1-y0)*1.06)+6;cx,cy=(x0+x1)//2,(y0+y1)//2
    c=Image.new('RGB',(side,side),(0x9a,0x94,0x88));c.paste(a.crop((cx-side//2,cy-side//2,cx+side//2,cy+side//2)),(0,0))
    c.resize((720,720)).save(f'c_{tag}_{r}.jpg',quality=86)
print('ok',tag)
