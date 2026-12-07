import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """Too much on your plate? Pick one thing. Discipline is just that, repeated.

Looked at the whole list and froze. Did the first line only. The rest got easier.

Follow for more.

#motivation #discipline #consistency #selfdiscipline #positivity"""
def pile(S,x,gy):
    for i,(dx,w,h,yy) in enumerate(((0,230,150,0),(250,200,130,0),(40,190,130,150),(240,150,110,130),(120,170,120,280))):
        block(S,x+dx,gy-h/2-yy,w,h,0)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:            # MEDIUM: surrounded
        S.ground(gy); pile(S,640,gy); bear_side(S,300,gy,480,STAND,1,"tired"); S.text(300,["ALL OF IT?"],180)
    elif t<3.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.5,0.6)); S.text(300,["TOO MUCH."],180)
    elif t<5.5:          # WIDE: just one block
        g=1100; S.ground(g,0,W,0.7); k=ease((t-3.7)/1.4)
        for dx,w,h in ((650,120,80),(790,110,75),(900,100,70)): block(S,dx,g-h/2,w,h,0)
        block(S,lerp(520,330,k),g-45,110,90,0); bear_side(S,lerp(380,200,k),g,180,STAND,1,"neutral"); S.text(300,["PICK ONE."],180)
    elif t<6.8:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(-0.4,0.4)); S.text(300,["JUST THIS."],180)
    else:                # MEDIUM: one block, done
        S.ground(gy); block(S,700,gy-110,220,220,0)
        if t>7.6: star(S,700,gy-330,40)
        bear_side(S,330,gy,480,STAND,1,"happy"); S.text(240,["ONE THING","AT A TIME."],175)
    return S.out()
