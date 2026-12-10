import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """Feeling small today? Be gentle. Kindness to yourself is real self improvement.

Even flowers droop after a long week. Give yourself a little light, the way you'd give it to one.

Save this for tomorrow.

#motivation #selfimprovement #healing #positivity #hope"""
COMMENT = "What's one gentle thing you can do for yourself today?"

def dflower(S,x,gy,k,size=44):
    """droopy flower: k 0 = head hanging low, k 1 = standing tall"""
    H=330; hx=x+(1-k)*190; hy=gy-H*(0.42+0.58*k); cx,cy=x+(1-k)*10,gy-H*0.85
    pts=[((1-s)**2*x+2*(1-s)*s*cx+s*s*hx,(1-s)**2*gy+2*(1-s)*s*cy+s*s*hy) for s in np.linspace(0,1,14)]
    S.stroke(pts,4,1,3)
    S.stroke([(x+4,gy-H*0.15),(x+60,gy-H*0.28),(x+8,gy-H*0.24)],3,0.8,2)
    r=size
    for i in range(6):
        a=i*2*math.pi/6; S.ell(hx+math.cos(a)*r*1.0,hy+math.sin(a)*r*1.0,r*0.62,r*0.62,BLACK,outline=True,w=3)
    S.ell(hx,hy,r*0.55,r*0.55,WHITE,outline=False)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:            # MEDIUM: drooping flower, sad bear beside it
        S.ground(gy); dflower(S,800,gy,0.0); bear_front(S,330,gy,430,"sad",(0.8,0.5)); S.text(300,["FEELING SMALL?"],170)
    elif t<3.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.6,0.6)); S.text(300,["A LITTLE CARE."],160)
    elif t<6.0:          # MEDIUM: kneels, a little sun, flower rises
        S.ground(gy); u=t-3.5; k=ease((u-0.9)/1.4); dflower(S,820,gy,k)
        sun(S,820,520,62,ease((u-0.3)/0.6))
        bear_side(S,480,gy,470,mix(STAND,KNEEL,ease(u/0.5)),1,"neutral" if k<0.6 else "happy"); S.text(240,["A LITTLE LIGHT."],150)
    elif t<7.1:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,-0.2)); S.text(300,["IT STOOD UP."],170)
    else:                # MEDIUM: both standing tall
        S.ground(gy); dflower(S,830,gy,1.0); flower(S,640,gy,1.0,30); flower(S,990,gy,1.0,24)
        bear_front(S,330,gy,470,"happy",(0.6,-0.3)); S.text(240,["BE","GENTLE."],185)
    return S.out()
