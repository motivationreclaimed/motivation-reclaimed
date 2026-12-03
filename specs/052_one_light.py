import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import numpy as np
from engine_sketch.sketch import *
from engine_sketch.rig import ARMS_UP, FLOOR_SIT, KNEEL, joints, ground_offset
DUR = 9.6
CAPTION = """One small habit can light up a dark week.

I couldn't fix all of it tonight. I could make the bed. So I started there.

Save this for a heavy evening.

#motivation #habits #mentalhealth #hope #selfimprovement"""
_R=np.random.default_rng(21)
DARK=[(float(a),float(b),float(c)) for a,b,c in zip(_R.uniform(20,1060,520),_R.uniform(540,1285,520),_R.uniform(-0.5,0.5,520))]
def dark(S,cx,cy,r):
    """scratchy hatching = the dark; nothing inside radius r of the light"""
    for x,y,a in DARK:
        if math.hypot(x-cx,y-cy)>r:
            S.stroke([(x-26,y+22+a*18),(x+26,y-22)],2.0,1.4,1,a=95)
def candle(S,x,gy,k,t,s=1.0):
    S.shape([(x-22*s,gy),(x+22*s,gy),(x+22*s,gy-100*s),(x-22*s,gy-100*s)])
    S.stroke([(x,gy-100*s),(x,gy-118*s)],3,0.5,2)
    if k>0:
        f=k*(1+0.08*math.sin(t*17)); fy=gy-118*s
        pts=[(x,fy),(x-24*s*f,fy-28*s*f),(x-10*s*f,fy-58*s*f),(x+2*s,fy-92*s*f),(x+16*s*f,fy-52*s*f),(x+24*s*f,fy-26*s*f)]
        S.fill(pts,WHITE); S.stroke(pts,3,1.0,2,closed=True)
        for i in range(9):
            a=math.pi*(1.0+i/8); r0=105*s; r1=(105+55*k)*s; cy=fy-42*s
            S.stroke([(x+math.cos(a)*r0,cy+math.sin(a)*r0),(x+math.cos(a)*r1,cy+math.sin(a)*r1)],2.6,0.8,2)
def hand(x,gy,h,P):
    J=joints(P,1); u=h/560.0; return (x+J['hF'][0]*u, gy+(J['hF'][1]-ground_offset(J))*u)
def frame(t):
    S=Sk(t); gy=1300; cx=700
    if t<2.0:            # MEDIUM: sitting in the dark
        S.ground(gy); dark(S,330,1050,300); candle(S,cx,gy,0,t)
        bear_side(S,300,gy,480,FLOOR_SIT,1,"sad"); S.text(300,["TOO DARK?"],180)
    elif t<3.2:          # CLOSE
        bear_front(S,W/2,2500,1900,"tired",(0.4,0.7)); S.text(300,["CAN'T SEE."],170)
    elif t<5.0:          # MEDIUM: kneels and strikes one light
        S.ground(gy); k=ease((t-4.1)/0.5); dark(S,cx,1100,120+180*k); candle(S,cx,gy,k,t)
        P=KNEEL if t<3.5 else mix(KNEEL,dict(KNEEL,uaF=70,faF=96),ease((t-3.5)/0.5))
        bear_side(S,cx-230,gy,480,P,1,"neutral" if k<0.5 else "hopeful"); S.text(300,["TRY ONE."],180)
    elif t<6.3:          # CLOSE: the light in his eyes
        bear_front(S,W/2,2500,1900,"hopeful",(0.6,0.5)); S.text(300,["OH."],200)
        for i,(x,y,r) in enumerate(((130,660,28),(950,620,34))): star(S,x,y,r)
    elif t<8.0:          # WIDE: the dark backs away
        g=1100; S.ground(g,0,W,0.7); k=ease((t-6.3)/1.5); dark(S,540,1000,lerp(130,760,k)); candle(S,590,g,1,t,0.6)
        bear_side(S,450,g,180,STAND,1,"hopeful"); S.text(300,["IT SHRINKS."],160)
    else:                # MEDIUM: warm and calm beside it
        S.ground(gy); candle(S,cx+60,gy,1,t,1.3)
        bear_side(S,330,gy,480,FLOOR_SIT,1,"happy")
        for i,(x,y,r) in enumerate(((140,680,26),(930,640,32),(540,620,20))):
            if t>8.2+i*0.25: star(S,x,y,r)
        S.text(240,["START WITH","ONE LIGHT."],160)
    return S.out()
