import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Mental strength is remembering what you already got through.

That week you thought would never end? It ended.

Send this to someone facing a hard one.

#motivation #mentalstrength #healing #comeback #hope"""
PAST=((150,"THAT DAY",5.0),(380,"THAT WEEK",5.5),(620,"THAT YEAR",6.0))
def frame(t):
    S=Sk(t); gy=1300
    if t<1.7:            # CLOSE: here we go again
        cloud(S,W/2+260-60*t,640,240,t,False); bear_front(S,W/2,2600,1900,"sad",(0.6,-0.7)); S.text(250,["NOT AGAIN."],180)
    elif t<3.6:          # WIDE: a new rain cloud ahead
        g=1100; S.ground(g,0,W,0.7); cloud(S,760-60*(t-1.7),680,250,t,True)
        bear_side(S,300,g,170,STAND,1,"sad"); S.text(300,["ANOTHER ONE?"],160)
    elif t<6.7:          # WIDE: he turns round and sees the ones he got through
        g=1100; S.ground(g,0,W,0.7)
        for x,word,at in PAST:
            sign(S,x,g,word,52,130)
            if t<at: cloud(S,x,680,150,t,True)
            else: sun(S,x,680,38,(t-at))
        bear_side(S,920,g,170,STAND,-1,"neutral" if t<5.5 else "hopeful"); S.text(300,["LOOK BACK."],170)
    elif t<7.8:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.4,-0.2)); S.text(300,["I GOT THROUGH."],150)
    else:                # MEDIUM: walks calmly on toward the new cloud
        S.ground(gy); u=t-7.8; cloud(S,820+90*u,720,270,t,True)
        bear_side(S,240+150*u,gy,470,walk(u*5,20),1,"happy"); S.text(220,["YOU'VE DONE","THIS BEFORE."],160)
    return S.out()
