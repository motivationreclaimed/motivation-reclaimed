import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """Good enough for now is a habit worth building. Perfect can wait.

Spent an hour on one circle. Stepped back and it was already fine.

Animation by Pixevon — mr@pixevon.com

#motivation #habits #progress #positivity"""
COMMENT = "What are you still redrawing that's already good enough?"

def wob(cx,cy,r,seed,n=36):
    out=[]
    for a in np.linspace(0,2*math.pi*1.04,n):
        rr=r*(1+0.13*math.sin(3*a+seed)+0.07*math.sin(5*a+seed*2.1)); out.append((cx+math.cos(a)*rr,cy+math.sin(a)*rr))
    return out
def board(S,x,gy,s):
    """easel: panel on two legs; returns circle centre"""
    w,h=420*s,420*s; top=gy-130*s-h; cx=x; cy=top+h/2
    S.stroke([(x-w*0.3,gy),(x-w*0.22,top+h)],4*max(0.5,s),1,3); S.stroke([(x+w*0.3,gy),(x+w*0.22,top+h)],4*max(0.5,s),1,3)
    S.shape([(x-w/2,top),(x+w/2,top),(x+w/2,top+h),(x-w/2,top+h)])
    return cx,cy,w*0.34
def frame(t):
    S=Sk(t); gy=1300
    if t<2.0:            # MEDIUM: a very wobbly circle
        S.ground(gy); cx,cy,r=board(S,820,gy,1.0); S.stroke(wob(cx,cy,r,1.0),4,1.4,3)
        bear_front(S,330,gy,430,"tired",(0.8,-0.1)); S.text(300,["NOT PERFECT?"],165)
    elif t<3.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.7,-0.2)); S.text(300,["TRY AGAIN."],180)
    elif t<5.2:          # MEDIUM: redraws, again and again
        S.ground(gy); cx,cy,r=board(S,820,gy,1.0); u=t-3.4
        for i in range(1+int(u/0.4)): S.stroke(wob(cx,cy,r*(1-0.03*i),1.0+i*1.7),3.2,1.2,2)
        bear_front(S,330,gy,430,"tired" if u<1.2 else "neutral",(0.8,-0.1)); S.text(300,["AND AGAIN."],180)
    elif t<6.8:          # WIDE: steps back and looks from far away
        g=1100; S.ground(g,0,W,0.7); u=ease((t-5.2)/1.0); cx,cy,r=board(S,820,g,0.5)
        S.stroke(wob(cx,cy,r,2.0),3,1.0,3)
        bear_side(S,lerp(640,230,u),g,190,mix(walk(t*6,16),STAND,0.0) if u<0.98 else STAND,-1,"neutral"); S.text(300,["STEP BACK."],185)
    elif t<7.8:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.6,-0.1)); S.text(300,["LOOK AT THAT."],165)
    else:                # MEDIUM: leaves it, smiles
        S.ground(gy); cx,cy,r=board(S,820,gy,1.0); S.stroke(wob(cx,cy,r,2.0),4,1.2,3)
        if t>8.2: star(S,cx,cy-r-95,38)
        bear_front(S,330,gy,470,"happy",(0.8,-0.2)); S.text(240,["GOOD","ENOUGH."],185)
    return S.out()
