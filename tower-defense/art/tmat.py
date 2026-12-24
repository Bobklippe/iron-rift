"""Gemeinsame Materialien der Bauwerke (ARES-Legion)"""
from kit import *
def mats():
    material('co','#6f5f50',0,.88,wear='#a08c74',wearAmt=.4,grime=.75,bump=.9,panel=.9,seed=1)
    material('gm','#4c5159',.75,.42,wear='#b9bec6',wearAmt=.65,grime=.7,panel=1.5,bump=.35,seed=2)
    material('dk','#26292f',.65,.46,wear='#7d828a',wearAmt=.6,grime=.55,bump=.25,seed=3)
    material('st','#959ba4',.92,.28,wear='#d6dade',wearAmt=.4,grime=.65,seed=4)
    material('rd','#8a1c14',.25,.45,wear='#a3a7ad',wearAmt=.7,grime=.65,bump=.3,seed=5)
    material('bo','#b5a688',.05,.5,wear='#8f9298',wearAmt=.55,grime=.75,bump=.3,seed=6)
    material('br','#b08434',.9,.3,wear='#f0d490',wearAmt=.45,grime=.6,seed=7)
    material('cb','#15161a',.1,.6,wearAmt=.15,grime=.4,seed=8)
    material('or','#b8500f',.2,.45,wear='#a3a7ad',wearAmt=.7,grime=.75,bump=.3,seed=9)
    material('ic','#a8d4e4',.05,.18,wear='#f0fbff',wearAmt=.5,grime=.12,bump=.5,seed=10,dust='#3a5a68')
    material('gl','#101418',0,.35,wearAmt=0,grime=0,emis=1)
    material('gs','#1a2026',.1,.2,wearAmt=0,grime=.1,emis=.28)
def skull(pos,s,b,ry=0):
    """Totenkopf-Zier der Legion, Blick nach +X (gedreht um ry Grad)"""
    c,q=math.cos(math.radians(ry)),math.sin(math.radians(ry)); P=lambda x,y,z:(pos[0]+s*(x*c+z*q),pos[1]+s*y,pos[2]+s*(-x*q+z*c))
    sph(.5*s,P(0,.1,0),'bo',b,rot=(0,ry,0),sc=(1.05,.95,.9),u=16,v=11); box((.45*s,.35*s,.5*s),P(.25,-.35,0),'bo',b,rot=(0,ry,0),bot=(.85,.75))
    for z in(-.19,.19): sph(.15*s,P(.43,.05,z),'cb',b,sc=(1,1,1),u=9,v=7); sph(.07*s,P(.5,.05,z),'gl',b,u=8,v=6)
    for z in(-.12,-.04,.04,.12): box((.04*s,.15*s,.05*s),P(.48,-.45,z),'cb',b,rot=(0,ry,0))
def strip(sz,pos,b,rot=(0,0,0)):
    """Leuchtstreifen in dunkler Fassung"""
    box((sz[0]*1.0+.05,sz[1]+.07,sz[2]+.07),pos,'dk',b,rot=rot); box((sz[0]+.09,sz[1],sz[2]),pos,'gl',b,rot=rot)
