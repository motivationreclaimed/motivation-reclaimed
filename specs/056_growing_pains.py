import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """It hurts because you're growing. That counts as progress.

Everything that gets bigger stretches first. Be patient with the ache.

Send this to someone in a stretching season.

#motivation #personalgrowth #patience #progress #nevergiveup"""
def post(S,x,gy,upto):
    S.stroke([(x,gy),(x,gy-720)],4,1,3)
    for i in range(1,8):
        yy=gy-i*90; S.stroke([(x,yy),(x+(50 if i%2 else 30),yy)],3,0.6,2)
    S.stroke([(x-34,gy-upto),(x+90,gy-upto)],4,0.8,2)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:            # MEDIUM: tripped, hurting
        S.ground(gy); post(S,860,gy,430); bear_front(S,420,gy,430,"sad",(0.5,0.3)); S.text(300,["IT HURTS?"],180)
    elif t<3.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.0,0.6)); S.text(300,["EVERYTHING ACHES."],150)
    elif t<5.6:          # MEDIUM: grows against the post
        S.ground(gy); k=ease((t-3.7)/1.6); h=lerp(430,540,k); post(S,860,gy,h)
        bear_front(S,420,gy,h,"neutral" if k<0.6 else "hopeful",(0.6,-0.1)); S.text(300,["STRETCHING."],180)
    elif t<6.9:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.5,-0.3)); S.text(300,["TALLER."],190)
    else:                # MEDIUM: standing tall
        S.ground(gy); post(S,860,gy,540); bear_front(S,420,gy,540,"happy",(0.6,-0.4))
        for i,(x,y,r) in enumerate(((140,700,26),(640,640,32))):
            if t>7.2+i*0.25: star(S,x,y,r)
        S.text(240,["YOU'RE","GROWING."],185)
    return S.out()
