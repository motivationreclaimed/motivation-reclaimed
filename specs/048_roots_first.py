import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Growth you can't see yet is still growth.

Nothing showing doesn't mean nothing's happening. Habits grow their roots first.

What are you quietly working on?

We animate for brands too: mr@pixevon.com

#motivation #growthmindset #patience #habits"""
def soil(S,gy,x0=0,x1=W):
    r=np.random.default_rng(8)
    for i in range(46):
        x=float(r.uniform(x0+40,x1-40)); y=float(r.uniform(gy+30,1385)); S.stroke([(x,y),(x+16,y+2)],2.0,0.5,1,a=110)
def roots(S,x,gy,k,sc=1.0):
    S.ell(x,gy+34*sc,24*sc,18*sc,WHITE,outline=False)
    def grow(pts,k0,w):
        q=min(1,max(0,(k-k0)/(1-k0)))
        if q<=0: return
        out=[pts[0]]; n=(len(pts)-1)*q
        for i in range(1,len(pts)):
            f=min(1,n-(i-1))
            if f<=0: break
            a,b=pts[i-1],pts[i]; out.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f))
        S.stroke([(x+px*sc,gy+py*sc) for px,py in out],w,0.9,3)
    grow([(0,46),(14,130),(-12,230),(8,330),(-6,430)],0.0,6)
    for pts,k0 in (([(8,110),(-80,150),(-150,230),(-250,260)],0.15),([(2,170),(90,200),(150,290),(260,320)],0.25),
                   ([(-8,230),(-70,300),(-90,380),(-170,420)],0.4),([(2,300),(80,350),(100,420)],0.55),
                   ([(-90,170),(-170,150),(-290,180)],0.5),([(100,215),(190,180),(300,200)],0.6)):
        grow(pts,k0,3.5)
def frame(t):
    S=Sk(t)
    if t<2.0:            # MEDIUM: bare ground, one seed under it
        gy=1130; S.ground(gy); soil(S,gy); roots(S,730,gy,0.06,0.55); bear_side(S,330,gy,420,STAND,1,"sad")
        S.text(220,["NOTHING'S","HAPPENING?"],170)
    elif t<3.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.3,0.8)); S.text(300,["STILL WAITING."],155)
    elif t<6.2:          # CUTAWAY: the roots spreading under his feet
        gy=850; S.ground(gy); soil(S,gy); k=0.06+0.94*ease((t-3.4)/2.5); roots(S,640,gy,k,1.12)
        bear_side(S,260,gy,250,STAND,1,"neutral" if t<5.0 else "hopeful"); S.text(300,["LOOK UNDER."],175)
    elif t<7.3:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.2,0.7)); S.text(300,["OH."],220)
    else:                # MEDIUM: the sprout breaks through
        gy=1130; S.ground(gy); soil(S,gy); u=t-7.3; roots(S,730,gy,1.0,0.55)
        g=0.22*ease((u-0.1)/0.9)
        if g>0.005: plant(S,730,gy,g)
        k=ease((u-0.7)/0.4); bear_side(S,330,gy,420,mix(STAND,ARMS_UP,k),1,"happy"); sun(S,W-170,700,52,1)
        S.text(240,["ROOTS","FIRST."],190)
    return S.out()
