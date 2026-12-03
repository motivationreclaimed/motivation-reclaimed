import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """A blocked path can still lead somewhere. Keep that mindset.

The straight way was shut, so I took the slow one round. Still got there.

Where have you had to take the long way round?

#motivation #mindset #nevergiveup #growthmindset"""
PATH=[(60,1100),(230,1100),(430,850),(720,850),(900,1100),(1030,1100)]
def path_y(x): return float(np.interp(x,[p[0] for p in PATH],[p[1] for p in PATH]))
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:            # MEDIUM: walks up to a wall and stops
        S.ground(gy); k=ease(t/1.1); x=lerp(230,420,k); wall(S,700,gy,170,640)
        bear_side(S,x,gy,480,walk(t*5,20) if k<1 else STAND,1,"sad"); S.text(300,["BLOCKED?"],180)
    elif t<3.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.7,0.2)); S.text(300,["NO WAY IN?"],170)
    elif t<4.6:          # CLOSE: he spots something
        bear_front(S,W/2,2500,1900,"hopeful",(0.5,-0.8)); S.text(300,["LOOK UP."],180)
    elif t<7.9:          # WIDE: a longer path draws itself over the wall, he takes it
        S.ground(1100,0,W,0.7); wall(S,515,1100,120,190)
        d=ease((t-4.6)/0.9); xe=lerp(230,900,d)
        pts=[p for p in PATH[1:5] if p[0]<xe]+[(xe,path_y(xe))]
        if len(pts)>1: S.stroke(pts,4,1.0,3)
        x=lerp(130,960,min(1,max(0,(t-5.2)/2.6))); moving=t>5.2 and x<960
        bear_side(S,x,path_y(x),170,walk((t-5.2)*7,20) if moving else STAND,1,"neutral")
        sun(S,930,640,50,1); S.text(300,["GO ROUND."],160)
    else:                # MEDIUM: on the other side, arms up
        S.ground(gy); wall(S,110,gy,150,620); k=ease((t-7.9)/0.5)
        bear_side(S,640,gy,480,mix(STAND,ARMS_UP,k),1,"happy"); sun(S,900,720,60,(t-7.9))
        S.text(240,["THERE'S","ANOTHER WAY."],160)
    return S.out()
