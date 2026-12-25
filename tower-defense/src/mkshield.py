# Zieht den Fahrzeugschild (Shader, Netz, Einpassung) aus index.html nach hd/vshield.js, damit Rostfront dieselbe Optik nutzt.
# Nach Aenderungen am Schild in index.html einmal laufen lassen: python3 src/mkshield.py
import os
d=os.path.dirname(os.path.abspath(__file__))+'/../';s=open(d+'index.html').read()
a=s.index('/* Schild als Energieblase');b=s.index('function vehShield(')
open(d+'hd/vshield.js','w').write("/* ERZEUGT von src/mkshield.py aus index.html, nicht von Hand aendern */\nimport * as THREE from 'three';\nconst clamp=(x,a,b)=>Math.max(a,Math.min(b,x));\nexport function shieldKit(mobile){\n"+s[a:b]+"return{SHN,vsMesh,shFit}}\n")
