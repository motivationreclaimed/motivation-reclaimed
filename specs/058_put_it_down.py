import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6

CAPTION = """Put it down. A lighter mindset starts with letting go.

I dragged one old mistake around for a year. Setting it down didn't erase it. It just let me walk.

#motivation #mindset #mentalhealth #healing #positivity"""
COMMENT = "What's one thing you're ready to put down this week?"

def hand(x,gy,h,P,f=1):
    J=joints(P,f); u=h/560.0; return (x+J['hF'][0]*u, gy+(J['hF'][1]-ground_offset(J))*u)
def rope(S,a,b,sag):
    pts=[(lerp(a[0],b[0],s),lerp(a[1],b[1],s)+sag*4*s*(1-s)) for s in np.linspace(0,1,16)]
    S.stroke(pts,4,1.2,3)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.2:            # MEDIUM: dragging a heavy block on a rope
        S.ground(gy); x=560+30*t; P=walk(t*3.2,12); hx,hy=hand(x,gy,480,P)
        bx=x-470; bw,bh=270,200; block(S,bx,gy-bh/2,bw,bh,0)
        rope(S,(bx+bw/2,gy-bh*0.55),(hx,hy),30)
        bear_side(S,x,gy,480,P,1,"tired"); S.text(300,["CARRYING IT?"],180)
    elif t<3.6:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.5,0.6)); S.text(300,["SO HEAVY."],180)
    elif t<5.5:          # MEDIUM: stops, lets the rope fall
        S.ground(gy); u=t-3.6; x=640; P=STAND; hx,hy=hand(x,gy,480,P)
        bx=190; bw,bh=270,200; block(S,bx,gy-bh/2,bw,bh,0)
        a=(bx+bw/2,gy-bh*0.55); d=ease((u-0.7)/0.5)
        end=(lerp(hx,hx-60,d),lerp(hy,gy-8,d)); rope(S,a,end,lerp(30,6,d))
        bear_side(S,x,gy,480,P,1,"neutral" if u<0.9 else "hopeful"); S.text(300,["LET GO."],190)
    elif t<6.7:          # CLOSE
        bear_front(S,W/2,2500,1900,"hopeful",(0.5,-0.2)); S.text(300,["LIGHTER."],190)
    else:                # WIDE: walks on, block far behind
        g=1100; S.ground(g,0,W,0.7); u=t-6.7
        block(S,150,g-36,110,72,0); S.stroke([(205,g-40),(300,g-6),(330,g-4)],3,1,2)
        bear_side(S,330+170*u,g,180,walk(t*6,22),1,"happy"); S.text(300,["PUT IT","DOWN."],185)
    return S.out()
