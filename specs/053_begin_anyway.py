import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """Begin before you're ready. That's how most habits actually start.

I waited for the perfect moment for months. The line was always right there.

What are you about to begin?

#motivation #habits #selfimprovement #progress #youvegotthis"""
def line(S,x,gy):
    S.stroke([(x,gy+30),(x,gy-230)],4,1.2,3); S.stroke([(x-70,gy-230),(x+70,gy-230)],3,1,2)
def frame(t):
    S=Sk(t); gy=1300; lx=620
    if t<2.2:            # MEDIUM: waiting at the line
        S.ground(gy); line(S,lx,gy); bear_side(S,330,gy,480,STAND,1,"tired")
        n=3 if int(t*2.5)%2==0 else 2; S.text(300,["NOT READY?"],170); S.text(560,[str(n)+"..."],130)
    elif t<3.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.7,0.1)); S.text(300,["JUST A BIT MORE?"],150)
    elif t<5.4:          # WIDE: the first step over the line
        g=1100; S.ground(g,0,W,0.7); line(S,560,g); u=(t-3.6)/1.8
        bear_side(S,lerp(380,560,ease(u)),g,180,walk(u*4,12) if u<0.95 else STAND,1,"neutral"); S.text(300,["STEP."],190)
    elif t<6.6:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,0.3)); S.text(300,["OH. OK."],180)
    else:                # MEDIUM: walking on
        S.ground(gy); u=t-6.6; x=lerp(230,640,min(1,u/3)); line(S,150,gy)
        bear_side(S,x,gy,480,walk(u*5,18),1,"happy"); S.text(240,["BEGIN","ANYWAY."],185)
    return S.out()
