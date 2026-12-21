import math, random, subprocess, sys, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from engine import paths
V=str(paths.FONT_BOLD)
L=str(paths.FONT_DISPLAY)
W,H,FPS,DUR=1080,1920,30,55.0
INK=(23,28,77);WHITE=(255,255,255);CREAM=(255,250,240);RED=(229,56,59);GREEN=(19,166,107);BLUE=(30,123,242)
PURPLE=(123,63,228);ORANGE=(255,138,31);YEL=(255,214,70);PINK=(230,60,115);GOLD=(212,160,60);GRAY=(160,165,185)
def clamp(x): return max(0.,min(1.,x))
def out(x): return 1-(1-clamp(x))**3
def io(x): x=clamp(x); return 3*x*x-2*x*x*x
def back(x): x=clamp(x); return 1+2.6*(x-1)**3+1.6*(x-1)**2
def lerp(a,b,k): return a+(b-a)*k
@lru_cache(None)
def T(s,size,color=INK,lal=True,d='rtl'):
    f=ImageFont.truetype(L if lal else V,size,layout_engine=ImageFont.Layout.RAQM)
    l,t,r,b=f.getbbox(s,anchor='ls',direction=d)
    im=Image.new('RGBA',(r-l+8,b-t+8))
    ImageDraw.Draw(im).text((4-l,4-t),s,font=f,fill=color,anchor='ls',direction=d)
    im._text=s   # lets the timing report count on-screen words
    return im
def sprite(w,h,fn,S=3):
    im=Image.new('RGBA',(w*S,h*S)); d=ImageDraw.Draw(im)
    class P:
        def r(_,b,rad,f,o=None,wd=0): d.rounded_rectangle([v*S for v in b],rad*S,fill=f,outline=o,width=wd*S)
        def e(_,b,f,o=None,wd=0): d.ellipse([v*S for v in b],fill=f,outline=o,width=wd*S)
        def l(_,pts,f,wd): d.line([(x*S,y*S) for x,y in pts],fill=f,width=wd*S,joint='curve')
        def p(_,pts,f): d.polygon([(x*S,y*S) for x,y in pts],fill=f)
        def a(_,b,s,e,f,wd): d.arc([v*S for v in b],s,e,fill=f,width=wd*S)
    fn(P()); return im.resize((w,h),Image.LANCZOS)
@lru_cache(None)
def box(w,h,rad,fill,edge=None,ew=0): return sprite(w,h,lambda p:p.r((1,1,w-2,h-2),rad,fill,edge,ew))
@lru_cache(None)
def dot(r,c): return sprite(r*2,r*2,lambda p:p.e((0,0,r*2-1,r*2-1),c))
@lru_cache(None)
def ring(r,c,wd): return sprite(r*2,r*2,lambda p:p.e((1,1,r*2-2,r*2-2),None,c,wd))
def flower(p,x,y,r):
    for i in range(5):
        a=i*math.tau/5; cx,cy=x+math.cos(a)*r,y+math.sin(a)*r; p.e((cx-r*.7,cy-r*.7,cx+r*.7,cy+r*.7),(240,90,130))
    p.e((x-r*.6,y-r*.6,x+r*.6,y+r*.6),YEL)
@lru_cache(None)
def invite():
    def f(p):
        p.r((20,20,859,1179),60,CREAM,GOLD,10); p.r((48,48,831,1151),44,None,GOLD,3)
        for x,y,r in ((90,90,44),(172,62,27),(70,182,25),(800,1100,44),(718,1130,27),(820,1010,25)): flower(p,x,y,r)
        p.e((280,120,460,300),None,GOLD,18); p.e((420,120,600,300),None,GOLD,18)
    return sprite(880,1200,f)
def icon(w,h):
    def deco(fn): return lru_cache(None)(lambda:sprite(w,h,fn))
    return deco
@icon(300,300)
def apk(p): p.r((20,20,280,280),60,GREEN)
@icon(440,440)
def magnifier(p): p.l([(285,285),(410,410)],PURPLE,52); p.e((20,20,330,330),None,PURPLE,30)
@icon(300,340)
def trashbin(p):
    p.r((40,80,260,330),34,INK); p.r((20,50,280,90),18,INK); p.r((105,12,195,60),16,None,INK,14)
    for x in (95,150,205): p.l([(x,130),(x,285)],WHITE,14)
@icon(300,300)
def mom_sad(p):
    p.e((20,20,280,280),PURPLE); p.e((66,56,234,250),(245,200,165))
    p.a((50,34,250,240),180,360,INK,40)
    for x in (120,180): p.e((x-10,135,x+10,155),INK)
    p.a((120,190,180,230),200,340,INK,9)
@icon(300,300)
def mom_happy(p):
    p.e((20,20,280,280),PURPLE); p.e((66,56,234,250),(245,200,165))
    p.a((50,34,250,240),180,360,INK,40)
    for x in (120,180): p.a((x-16,135,x+16,165),180,360,INK,9)
    p.a((110,150,190,215),25,155,INK,10)
@icon(160,160)
def contact(p):
    p.e((2,2,157,157),WHITE); p.e((52,28,108,84),INK); p.r((32,92,128,146),27,INK)
@icon(200,150)
def envelope(p):
    p.r((5,5,195,145),18,CREAM,PINK,8); p.l([(10,14),(100,88),(190,14)],PINK,8)
@icon(260,260)
def wifioff(p):
    p.e((5,5,255,255),ORANGE)
    for r in (90,60,30): p.a((130-r,170-r,130+r,170+r),225,315,WHITE,17)
    p.e((117,160,143,186),WHITE); p.l([(60,60),(200,200)],INK,20)
@icon(260,260)
def call(p):
    p.e((5,5,255,255),GREEN); p.r((85,45,175,215),22,WHITE); p.r((97,65,163,180),8,GREEN); p.e((120,187,140,207),GREEN)
@icon(260,260)
def bank(p):
    p.e((5,5,255,255),BLUE); p.p([(55,100),(130,52),(205,100)],WHITE)
    for x in (68,112,156): p.r((x,112,x+28,180),5,WHITE)
    p.r((55,188,205,212),6,WHITE)
def asset(path,h):
    im=Image.open(path).convert('RGBA'); im=im.crop(im.getchannel('A').getbbox()); return im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
def asset_opt(path,h):
    try: return asset(str(path),h)
    except FileNotFoundError: return Image.new('RGBA',(h,h))   # transparent placeholder, see brand/assets/README.md
ROBOT=Image.new('RGBA',(2,2))   # robot mascot is NOT used (kept only so old imports do not break)
LOGO=asset(str(paths.LOGO),940)
IGW=asset_opt(paths.IG_WHITE,46); IGC=asset_opt(paths.IG_COLOR,96)

BOXES={}
ACTIVE={}
TEXTS={}   # group -> set of strings seen on screen (for `cli timing`)
_FILL={}
def _fill(s):
    k=id(s)
    if k not in _FILL: _FILL[k]=sum(s.getchannel('A').resize((8,8)).getdata())/(8*8*255)
    return _FILL[k]
def paste(im,s,cx,cy,a=1.,sc=1.,rot=0):
    a=clamp(a)
    if a<=.01 or sc<=.03: return
    if abs(sc-1)>.003: s=s.resize((max(1,round(s.width*sc)),max(1,round(s.height*sc))),Image.BICUBIC)
    if rot: s=s.rotate(rot,Image.BICUBIC,expand=True)
    if a<.999: s=s.copy(); s.putalpha(s.getchannel('A').point(lambda v:int(v*a)))
    x,y=round(cx-s.width/2),round(cy-s.height/2)
    if x<W and y<H and x+s.width>0 and y+s.height>0: im.paste(s,(x,y),s)
def el(im,g,s,cx,cy,t,t0,t1=9999,sc=1.,pop=False):
    k=out((t-t0)/.45); a=k*(1-clamp((t-(t1-.3))/.3))
    if a<=.01: return
    if g and a>.05:
        kk=g if g!='ph' else (g,int(cy//150))
        if kk not in ACTIVE: ACTIVE[kk]=(s.width,s.height,_fill(s))
        if hasattr(s,'_text'): TEXTS.setdefault(kk,set()).add(s._text)
    y=cy+(0 if pop else 40*(1-k)); z=sc*(max(.05,back((t-t0)/.5)) if pop else 1)
    paste(im,s,cx,y,a,z)
    if g and a>.6:
        w,h=s.width*sc,s.height*sc; b=(cx-w/2,cy-h/2,cx+w/2,cy+h/2); o=BOXES.get(g)
        BOXES[g]=b if not o else (min(o[0],b[0]),min(o[1],b[1]),max(o[2],b[2]),max(o[3],b[3]))
@lru_cache(None)
def grad(a,b):
    k=np.linspace(0,1,H)[:,None,None]
    return Image.fromarray((np.array(a)*(1-k)+np.array(b)*k).repeat(W,1).astype(np.uint8)).convert('RGBA')
random.seed(3)
PET=[(random.randrange(W),random.randrange(H),random.uniform(60,150),random.randrange(8,19),random.random()*6) for _ in range(44)]
def petals(im,t,c,speed=1.,a=.8):
    for x,y,v,r,ph in PET: paste(im,dot(r,c),x+math.sin(t*1.4+ph)*30,(y+v*speed*t)%(H+60)-30,a)
def tap(im,t,t0,x,y):
    u=(t-t0)/.5
    if 0<=u<1: paste(im,ring(int(40+90*u),WHITE,9),x,y,1-u)
def finger(im,x,y,a=1.): paste(im,ring(52,INK,9),x,y,a); paste(im,dot(34,(255,255,255,215)),x,y,a)
def pill(im,g,text,size,bg,fg,cx,cy,t,t0,t1=99,w=None,pop=True):
    s=T(text,size,fg); b=box(w or s.width+90,int(size*1.75),int(size*.87),bg)
    el(im,g,b,cx,cy,t,t0,t1,pop=pop); el(im,g,s,cx,cy,t,t0,t1,pop=pop)
def shake(t,t0,d=.7,amp=30):
    u=(t-t0)/d
    return math.sin(u*math.tau*5)*amp*(1-u) if 0<u<1 else 0

