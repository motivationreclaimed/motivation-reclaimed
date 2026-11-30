import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """You are allowed to start over. Today counts as a fresh page.

I used to think starting again meant I'd failed. Now it just means I'm still here.

Save this for the messy days.

#motivation #comeback #mindset #selfimprovement #hope"""
_R=np.random.default_rng(11)
MESS=[(float(a),float(b)) for a,b in zip(_R.uniform(0,1,150),_R.uniform(0,1,150))]
def mess(S,x0,x1,y0,y1,cut=-1e9):
    """a tangled scribble; only the part right of cut survives"""
    for s in range(0,150,10):
        seg=MESS[s:s+11]; pts=[]
        for (a,b),(c,d) in zip(seg,seg[1:]):
            for q in np.linspace(0,1,8):
                x=x0+(a+(c-a)*q)*(x1-x0); y=y0+(b+(d-b)*q)*(y1-y0)
                if x>cut: pts.append((x,y))
                else:
                    if len(pts)>1: S.stroke(pts,3,1.2,1,a=200)
                    pts=[]
        if len(pts)>1: S.stroke(pts,3,1.2,1,a=200)
def hand(x,gy,h,P):
    J=joints(P,1); u=h/560.0; return (x+J['hF'][0]*u, gy+(J['hF'][1]-ground_offset(J))*u)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a big tangled mess in front of him
        S.ground(gy); mess(S,470,1030,720,1250); bear_side(S,220,gy,480,STAND,1,"sad"); S.text(300,["MESSED UP?"],180)
    elif t<3.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.6,0.3)); S.text(300,["ALL WRONG?"],170)
    elif t<6.0:          # MEDIUM: he wipes it away as he walks
        S.ground(gy); k=ease((t-3.5)/2.3); x=lerp(200,900,k); sw=math.sin((t-3.5)*14)
        P=dict(walk((t-3.5)*5,16),uaF=84+26*sw,faF=100+30*sw); hx,hy=hand(x,gy,480,P)
        mess(S,470,1030,720,1250,cut=hx+30 if t>3.6 else -1e9)
        bear_side(S,x,gy,480,P,1,"neutral"); block(S,hx+16,hy,56,84,0.2*sw); S.text(300,["WIPE IT."],180)
    elif t<7.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.4,-0.3)); S.text(300,["CLEAN PAGE."],170)
    else:                # MEDIUM: one fresh line draws itself, he walks it
        u=t-7.3; tip=lerp(560,W,ease(u/1.2)); S.ground(gy,0,tip,1.0); x=230+150*u
        bear_side(S,x,gy,480,walk(u*5,22),1,"happy"); sun(S,W-200,760,56,1)
        S.text(240,["START OVER.","IT'S ALLOWED."],160)
    return S.out()
