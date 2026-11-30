import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """The way you talk to yourself shapes your mindset.

Caught myself saying it again. Swapped "useless" for "learning". Small change, lighter day.

Follow for more.

#motivation #mindset #healing #selfimprovement #positivity"""
def bubble(S,cx,cy,w,h,text,size,tail=(-0.35,1.0),a=0.0):
    pts=S.circle_pts(cx,cy,w/2,h/2,40); S.stroke(pts,4,1.2,3,closed=True)
    tx,ty=cx+tail[0]*w/2,cy+h/2*0.86
    S.stroke([(tx,ty),(tx-60,ty+75),(tx+70,ty+14)],4,0.9,3)
    S.text_at(cx,cy-size*0.66,text,size)
def ball(S,cx,cy,r,spin):
    S.fill(S.circle_pts(cx,cy,r,r,24))
    rng=np.random.default_rng(4)
    for i in range(9):
        a=rng.uniform(0,6.28)+spin; b=a+rng.uniform(1.6,4.4); c=b+rng.uniform(1.6,4.4)
        S.stroke([(cx+math.cos(q)*r,cy+math.sin(q)*r) for q in (a,b,c)],3,1.0,1)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:            # MEDIUM: the harsh thought hangs over him
        S.ground(gy); bear_side(S,290,gy,480,STAND,1,"sad"); bubble(S,720,650,560,250,"I'M USELESS",110)
        S.text(250,["THAT VOICE."],180)
    elif t<3.5:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.1,0.7)); S.text(300,["IT STINGS."],180)
    elif t<5.5:          # MEDIUM: it crumples and drops
        S.ground(gy); u=t-3.5
        if u<0.5:
            k=ease(u/0.5); bubble(S,720,650,lerp(560,170,k),lerp(250,150,k),"" ,110)
            if k<0.4: S.text_at(720,578,"I'M USELESS",110)
        else:
            q=min(1,(u-0.5)/0.6); r=75; y=lerp(650,gy-r,q*q); x=720+400*ease((u-1.15)/0.8)
            ball(S,x,y,r,(x-720)/r)
        bear_side(S,290,gy,480,STAND,1,"neutral"); S.text(300,["DROP IT."],180)
    elif t<7.4:          # MEDIUM: a kinder one takes its place
        S.ground(gy); k=ease((t-5.5)/0.5)
        if k>0.1: bubble(S,720,650,600*k,260*k,"I'M LEARNING" if k>0.95 else "",108)
        bear_side(S,290,gy,480,STAND,1,"hopeful" if t<6.3 else "happy"); S.text(300,["SAY THIS."],180)
    else:                # CLOSE
        bear_front(S,W/2,2520,1900,"happy",(0,-0.2)); S.text(210,["BE KIND","TO YOU."],190)
        for i,(x,y,r) in enumerate(((130,640,30),(950,600,38),(985,520,20))): 
            if t>7.7+i*0.3: star(S,x,y,r)
    return S.out()
