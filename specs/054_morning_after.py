import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """A hard night doesn't get the last word. Mornings are good at resets.

Sat on the floor at 2am sure it was all over. By breakfast it was only Tuesday.

Save this for tonight.

#motivation #hope #mentalstrength #comeback #healing"""
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:            # MEDIUM: night
        S.ground(gy); moon(S,800,760,90); star(S,230,700,26); star(S,950,980,20)
        bear_side(S,330,gy,480,FLOOR_SIT,1,"sad"); S.text(300,["LAST NIGHT"],185)
    elif t<3.6:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(-0.3,0.8)); S.text(300,["SO LONG."],180)
    elif t<5.8:          # WIDE: the sun comes up
        g=1100; S.ground(g,0,W,0.7); k=ease((t-3.6)/2.0)
        sun(S,800,lerp(1180,640,k),70,k); bear_side(S,380,g,180,FLOOR_SIT,1,"neutral" if k<0.6 else "hopeful")
        S.text(300,["THEN LIGHT."],170)
    elif t<7.0:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.5,-0.2)); S.text(300,["MORNING."],190)
    else:                # MEDIUM: stands and stretches
        S.ground(gy); k=ease((t-7.0)/0.8); sun(S,820,720,70,1)
        bear_side(S,330,gy,480,mix(FLOOR_SIT,ARMS_UP,k) if k<1 else ARMS_UP,1,"happy")
        S.text(240,["WAS NOT","THE END."],180)
    return S.out()
