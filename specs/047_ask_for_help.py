import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """Asking for help is part of a strong mindset.

Some things were never meant to be lifted by one person.

Send this to someone who carries too much alone.

#motivation #mindset #mentalhealth #youvegotthis"""
BW,BH=330,260
REACH=dict(STAND,lean=14,head=6,thF=14,shF=0,thB=-14,shB=-18,uaF=48,faF=86,uaB=40,faB=80)
LOW=dict(KNEEL,uaF=62,faF=78,uaB=54,faB=70)
def hand(x,gy,h,P,f=1):
    J=joints(P,f); u=h/560.0; return (x+J['hF'][0]*u, gy+(J['hF'][1]-ground_offset(J))*u)
def friend(S,x,gy,h,hands=None,step=0.0):
    """a simple sketched outline helper; hands = point the arms reach to"""
    u=h/500.0; hip=(x,gy-170*u); sh=(x-12*u,gy-315*u)
    for d in (-1,1):
        foot=(x+d*(45+25*math.sin(step)*d)*u,gy); S.stroke([hip,((hip[0]+foot[0])/2-14*u,(hip[1]+gy)/2),foot],4,1,3)
    S.stroke([hip,sh],4,1,3); S.stroke(S.circle_pts(sh[0]-8*u,sh[1]-82*u,66*u,68*u,28),3.5,1,3,closed=True)
    for dx in (-36,2): S.ell(sh[0]+dx*u,sh[1]-90*u,7*u,8*u,WHITE,outline=False)
    S.stroke(S.circle_pts(sh[0]-24*u,sh[1]-66*u,22*u,14*u,10,math.pi*0.15,math.pi*0.85),2.2,0.5,2)
    for d in (0,1):
        e=hands if hands else (x-(70-130*d)*u,gy-180*u)
        S.stroke([sh,((sh[0]+e[0])/2,(sh[1]+e[1])/2+30*u),(e[0],e[1]+d*22*u)],4,1,3)
def frame(t):
    S=Sk(t); gy=1300
    if t<2.1:            # MEDIUM: straining at a block that won't move
        S.ground(gy); P=mix(LOW,REACH,0.12*max(0,math.sin(t*5))); hx,hy=hand(330,gy,480,P)
        block(S,hx+BW/2+math.sin(t*30)*3,gy-BH/2,BW,BH,0); bear_side(S,330,gy,480,P,1,"tired"); S.text(300,["TOO HEAVY?"],180)
    elif t<3.4:          # CLOSE
        bear_front(S,W/2,2500,1900,"sad",(0.5,0.5)); S.text(300,["ON MY OWN."],170)
    elif t<5.0:          # WIDE: he calls out, someone comes
        g=1100; S.ground(g,0,W,0.7); u=ease((t-3.6)/1.3)
        block(S,470,g-48,125,96,0); bear_side(S,300,g,180,mix(STAND,ARMS_UP,0.8 if t<4.5 else 0.2),1,"hopeful")
        friend(S,lerp(1010,610,u),g,160,step=u*14); S.text(300,["SO ASK."],180)
    elif t<7.0:          # MEDIUM: lifting together
        S.ground(gy); k=ease((t-5.2)/1.3); P=mix(LOW,REACH,k); hx,hy=hand(250,gy,480,P)
        _,low=hand(250,gy,480,LOW); lift=max(0,low-hy)
        cy=gy-BH/2-lift; left=hand(250,gy,480,REACH)[0]; bear_x=250+left-hx
        friend(S,left+BW+150,gy,450,hands=(left+BW,cy+40))
        block(S,left+BW/2,cy,BW,BH,0); bear_side(S,bear_x,gy,480,P,1,"neutral" if k<0.7 else "happy"); S.text(300,["TOGETHER."],180)
    elif t<7.9:          # CLOSE
        bear_front(S,W/2,2500,1900,"happy",(0.5,-0.1)); S.text(300,["LIGHTER."],180)
    else:                # MEDIUM-WIDE: carrying it along, side by side
        g=1250; S.ground(g); u=t-7.9; x=240+90*u; h=360
        P=dict(walk(u*5,18),uaF=48,faF=86,uaB=40,faB=80); hx,hy=hand(x,g,h,dict(REACH))
        left=hx; bw,bh=250,170; cy=hy-20
        friend(S,left+bw+110,g,340,hands=(left+bw,cy+20),step=u*10)
        block(S,left+bw/2,cy,bw,bh,0); bear_side(S,x,g,h,P,1,"happy")
        S.text(250,["ASK FOR","HELP."],185)
    return S.out()
