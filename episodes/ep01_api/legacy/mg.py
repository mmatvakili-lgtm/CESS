import math, subprocess, sys, wave, random
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H,FPS,DUR=1080,1920,30,30.0
BG=(11,18,17); PANEL=(21,32,30); LINE=(48,66,62); TXT=(238,244,241); MUT=(134,155,149); ACC=(94,214,170); WARN=(255,122,100)
@lru_cache(None)
def font(s,b=True):
    if b and s>=64: p='fonts/Lalezar-Font-fontyab_com_/Lalezar-Font/TTF/Lalezar-Regular.ttf'
    else: p='fonts/Vazirmatn-ghalamoom_com_/Vazirmatn-ghalamoom.com/static/Vazirmatn-%s.ttf'%('Bold' if b else 'Regular')
    return ImageFont.truetype(p,s,layout_engine=ImageFont.Layout.RAQM)
def clamp(x): return max(0.,min(1.,x))
def out(x): return 1-(1-clamp(x))**4
def io(x): x=clamp(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def back(x): x=clamp(x); c=1.6; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,k): return a+(b-a)*k

# ---- cached sprites ----
@lru_cache(None)
def label(s,size,color=TXT,bold=True,ltr=False):
    f=font(size,bold); kw=dict(direction='ltr') if ltr else dict(direction='rtl',language='fa')
    l,t,r,b=f.getbbox(s,anchor='ls',**kw)
    asc,desc=f.getmetrics()
    im=Image.new('RGBA',(r-l+12,asc+desc+8))
    ImageDraw.Draw(im).text((6-l,asc+4),s,font=f,fill=color,anchor='ls',**kw)
    return im
@lru_cache(None)
def box(w,h,rad,fill=PANEL,edge=LINE,ew=3):
    S=3; im=Image.new('RGBA',(w*S,h*S))
    ImageDraw.Draw(im).rounded_rectangle((2,2,w*S-3,h*S-3),rad*S,fill=fill,outline=edge,width=ew*S if edge else 0)
    return im.resize((w,h),Image.LANCZOS)
@lru_cache(None)
def dot(r,color=ACC):
    im=Image.new('RGBA',(r*8,r*8)); ImageDraw.Draw(im).ellipse((0,0,r*8-1,r*8-1),fill=color)
    return im.resize((r*2,r*2),Image.LANCZOS)
@lru_cache(None)
def glow(color):
    im=Image.new('RGBA',(900,900),color+(0,)); a=Image.new('L',(900,900))
    ImageDraw.Draw(a).ellipse((250,250,650,650),fill=120); im.putalpha(a.filter(ImageFilter.GaussianBlur(110)))
    return im

def paste(img,spr,cx,cy,alpha=1.,scale=1.):
    alpha=clamp(alpha)
    if alpha<=.01 or scale<=.02: return
    if abs(scale-1)>.002: spr=spr.resize((max(1,round(spr.width*scale)),max(1,round(spr.height*scale))),Image.BICUBIC)
    if alpha<.999:
        spr=spr.copy(); spr.putalpha(spr.getchannel('A').point(lambda v:int(v*alpha)))
    x,y=round(cx-spr.width/2),round(cy-spr.height/2)
    if x>=W or y>=H or x+spr.width<=0 or y+spr.height<=0: return
    img.paste(spr,(x,y),spr)

# ---- text entrance effects ----
def rise(img,spr,cx,cy,t,t0,dist=60,d=.55,alpha=1.):
    k=out((t-t0)/d); paste(img,spr,cx,cy+dist*(1-k),k*alpha)
def wipe(img,spr,cx,cy,t,t0,d=.6,alpha=1.):
    """reveal from right to left with a light bar"""
    k=io((t-t0)/d)
    if k<=0: return
    w=max(1,int(spr.width*k)); part=spr.crop((spr.width-w,0,spr.width,spr.height))
    paste(img,part,cx+spr.width/2-w/2,cy,alpha)
    if k<1: paste(img,box(8,spr.height-20,4,ACC,None,0),cx+spr.width/2-w-6,cy,alpha)
def typed(img,s,size,right,cy,t,t0,cps=16,color=TXT,alpha=1.):
    n=int((t-t0)*cps)
    if t<t0: return
    part=s[:max(0,min(len(s),n))]
    x=right
    if part.strip():
        spr=label(part.strip(),size,color); paste(img,spr,right-spr.width/2,cy,alpha); x=right-spr.width
    if n<len(s) or int(t*2.5)%2==0: paste(img,box(6,size+8,3,ACC,None,0),x-12,cy,alpha)

random.seed(4)
DUST=[(random.randrange(W),random.randrange(H),random.uniform(8,26),random.choice((2,3,4))) for _ in range(46)]
def background(t,tint=ACC):
    im=Image.new('RGBA',(W,H),BG+(255,))
    paste(im,glow((34,104,82) if tint==ACC else (120,48,40)),540+120*math.sin(t*.35),900+90*math.cos(t*.27),.75,1.25)
    d=ImageDraw.Draw(im,'RGBA')
    off=(t*14)%90
    for x in range(45,W,90):
        for y in range(-90,H+90,90): d.ellipse((x-2,y+off-2,x+2,y+off+2),fill=(94,214,170,34))
    for x,y,v,r in DUST: paste(im,dot(r),x,(y-v*t)%H,.22)
    return im

def card(img,cy,head,title,k,edge=LINE,title_color=TXT,dx=0):
    if k<=0: return
    a=clamp(k); y=cy+70*(1-k); x=540+dx
    paste(img,box(840,200,32,PANEL,edge,4),x,y,a)
    h=label(head,30,MUT,False); paste(img,h,x+370-h.width/2,y-48,a)
    s=label(title,48,title_color); paste(img,s,x+370-s.width/2,y+28,a)

def link(img,y0,y1,t,a,color=ACC):
    for i in range(int((y1-y0)//20)+1):
        y=y0+i*20; paste(img,dot(4,color),540,y,a*.35)
    paste(img,dot(9,color),540,lerp(y0,y1,(t*1.6)%1),a)

CODE=['GET /kitchen/pots/3','ERROR: permission denied','rice.cook(water=??)','if pot == None: panic()','stove.on(level=11)',
      'sudo open fridge','salt += 500','TypeError: spoon','while hungry: search()','import ghormeh','404 plate not found','kitchen.rm(-rf)']

def scene(t):
    tint=WARN if 18.0<=t<21 else ACC
    im=background(t,tint)
    if t<3:                                   # 0-3 hook
        a=1-clamp((t-2.7)/.3)
        k=back((t-.05)/.6)
        paste(im,label('۱:۴۰',230,TXT),540,640,a*clamp(t/.25),max(.05,lerp(1.35,1,k)))
        rise(im,label('کلاس ساعت دو',38,MUT,False),540,815,t,.45,alpha=a)
        typed(im,'گشنه‌ای.',110,800,1040,t,.9,11,ACC,a)
        for i in range(3):
            u=((t*1.2)+i/3)%1
            paste(im,box(int(120+300*u),8,4,ACC,None,0),540,1180+u*70,(1-u)*.5*a*clamp((t-1.4)/.3))
    elif t<7:                                 # 3-7 chaos
        u=t-3; a=1-clamp((t-6.8)/.2)
        for i,c in enumerate(CODE):
            t0=3+i*.17
            if t<t0: continue
            x=300 if i%2 else 760; y=300+i*108
            sh=math.sin(t*31+i)*clamp((t-5)/1.5)*12
            bad=('ERROR' in c or '404' in c or 'Error' in c)
            k=back((t-t0)/.35)
            paste(im,box(500,74,18,PANEL,WARN if bad else LINE,3),x+sh,y,a*.92,max(.05,k))
            paste(im,label(c,27,WARN if bad else MUT,False,True),x+sh,y,a*clamp((t-t0)/.2))
        k=back((t-4.6)/.5)
        if k>0:
            paste(im,box(930,330,40,(8,14,13,238),ACC,4),540,890,a,k)
            wipe(im,label('می‌خوای خودت',72),540,825,t,4.85,alpha=a)
            wipe(im,label('بری تو آشپزخونه؟',72,ACC),540,955,t,5.3,alpha=a)
    elif t<9:                                 # 7-9 one button
        a=1-clamp((t-8.8)/.2)
        rise(im,label('لازم نیست.',96),540,640,t,7.05,alpha=a)
        rise(im,label('فقط سفارش بده.',52,MUT,False),540,760,t,7.4,alpha=a)
        press=1-.08*math.sin(math.pi*clamp((t-8.3)/.3))
        k=back((t-7.6)/.5)
        if k>0:
            paste(im,box(520,160,80,ACC,None,0),540,1010,a,k*press)
            paste(im,label('سفارش',68,BG),540,1010,a,max(.05,k*press))
        for i in range(2):
            u=clamp((t-8.45-i*.1)/.45)
            if 0<u<1: paste(im,box(int(520+300*u),int(160+200*u),int(80+80*u),(0,0,0,0),ACC,5),540,1010,(1-u)*a)
    elif t<21:                                # 9-21 request / response / error
        a=1-clamp((t-20.8)/.2)
        second=t>=18
        wipe(im,label('تو سفارش می‌دی،',76),540,340,t,9.05,alpha=a)
        wipe(im,label('آشپزخونه رو نمی‌بینی.',66,ACC),540,455,t,9.5,alpha=a)
        sh=math.sin(t*70)*22*clamp((19.4-t)/.4) if 19.0<t<19.4 else 0
        card(im,690,'برنامه‌ی تو','«کباب می‌خوام»' if second else '«قرمه‌سبزی می‌خوام»',out((t-9.4)/.6)*a)
        kp=back((t-10.2)/.5)
        if kp>0:
            paste(im,box(480,124,62,ACC,None,0),540,940,a,kp)
            paste(im,label('API  =  گارسون',46,BG),540,940,a,max(.05,kp))
        head='آشپزخونه (سرور)'
        if t<14: title,col,edge='منتظر سفارش...',MUT,LINE
        elif t<16.2: title,col,edge='در حال آماده‌کردن...',TXT,LINE
        elif t<18.9: title,col,edge='قرمه‌سبزی آماده‌ست',ACC,ACC
        else: title,col,edge='کباب تموم شده',WARN,WARN
        card(im,1190,head,title,out((t-10.6)/.6)*a,edge,col,sh)
        if t>11: link(im,805,865,t,a); link(im,1015,1075,t,a)
        if 14<=t<16.2:
            p=(t-14)/2.0
            for i in range(10): paste(im,box(58,14,7,ACC if i<p*10 else LINE,None,0),819-i*62,1340,a)
        # moving request / response chips
        def chip(txt,t0,y0,y1,color):
            u=(t-t0)/1.3
            if 0<u<1:
                y=lerp(y0,y1,io(u)); x=540+250*math.sin(math.pi*u)*(1 if y1>y0 else -1)
                for j in range(1,5):
                    uu=clamp(u-j*.035); paste(im,dot(11-j*2,color),540+250*math.sin(math.pi*uu)*(1 if y1>y0 else -1),lerp(y0,y1,io(uu)),a*.5)
                paste(im,box(270,82,41,color,None,0),x,y,a); paste(im,label(txt,36,BG),x,y,a)
        chip('درخواست',12.4,790,1090,ACC); chip('جواب',16.3,1090,790,ACC)
        chip('درخواست',18.1,790,1090,ACC); chip('خطا',19.4,1090,790,WARN)
        cap=[(11.2,14,'گارسون سفارشت رو می‌بره.'),(14.2,16.2,'آشپزخونه کار خودشو می‌کنه.'),(16.4,18,'و جواب رو برات میاره.'),(19.3,21,'حتی «نه» هم یه جواب واضحه.')]
        for s0,s1,s in cap:
            if s0<=t<s1:
                al=a*(1-clamp((t-s1+.2)/.2))
                rise(im,box(880,108,28,(8,14,13),LINE,3),540,1440,t,s0,30,.35,al)
                rise(im,label(s,38,TXT,False),540,1440,t,s0+.08,30,.35,al)
    elif t<26:                                # 21-26 mapping
        a=1-clamp((t-25.8)/.2)
        wipe(im,label('پس API چیه؟',82),540,370,t,21.05,alpha=a)
        rows=((600,'تو','برنامه‌ی درخواست‌دهنده',21.6),(880,'گارسون','API: قرارِ سفارش دادن',22.6),(1160,'آشپزخونه','سرور',23.6))
        for i,(y,old,new,t0) in enumerate(rows):
            k=out((t-21.3-i*.18)/.6)
            flip=clamp((t-t0)/.5); done=flip>=.5
            sq=abs(math.cos(flip*math.pi)) if 0<flip<1 else 1
            bx=box(840,190,36,ACC if done and i==1 else PANEL,ACC if done else LINE,4)
            bx=bx.resize((840,max(2,int(190*sq))),Image.BICUBIC)
            paste(im,bx,540+300*(1-k),y,k*a)
            s=label(new if done else old,48 if done else 64,BG if done and i==1 else TXT)
            if sq>.25: paste(im,s.resize((s.width,max(2,int(s.height*sq))),Image.BICUBIC),540+300*(1-k),y,k*a)
        for i,y in enumerate((740,1020)):
            if t>22+i*.4: link(im,y-25,y+25,t,a*clamp((t-22-i*.4)/.3))
        rise(im,label('آشپزخونه عوض بشه، سفارش دادن همونه.',36,MUT,False),540,1400,t,24.4,alpha=a)
    else:                                     # 26-30 ending
        k=back((t-26.05)/.6)
        rise(im,label('تو آشپزخونه نرو،',86),540,680,t,26.1,90)
        if t>26.8:
            paste(im,box(820,190,95,ACC,None,0),540,890,clamp((t-26.8)/.15),max(.05,back((t-26.8)/.5)))
            paste(im,label('سفارش بده.',94,BG),540,890,clamp((t-26.9)/.2),max(.05,back((t-26.9)/.5)))
        wipe(im,label('API به زبون آدمیزاد',44,ACC),540,1110,t,27.6)
        rise(im,label('بفرست برای رفیقی که هنوز نمی‌دونه',36,MUT,False),540,1240,t,28.2)
        rise(im,label('CESS',52,TXT,True,True),540,1370,t,28.6)
        for i in range(26):
            u=clamp((t-26.85)/1.1); ang=i*math.tau/26
            if 0<u<1: paste(im,dot(7 if i%2 else 4),540+math.cos(ang)*(380+250*out(u)),890+math.sin(ang)*(130+300*out(u)),1-u)
    return im

def frame(t):
    im=scene(t)
    if 3<=t<26:
        s=label('به زبون آدمیزاد  /  ۰۱',30,MUT,False); paste(im,s,960-s.width/2,280,.9)
    paste(im,box(max(8,int(840*t/DUR)),6,3,ACC,None,0),960-840*t/DUR/2,230,.8)
    for c in (3,7,9,21,26):                  # flash + zoom on cuts
        u=(t-c)/.22
        if 0<=u<1:
            z=1+.05*(1-out(u)); w,h=int(W*z),int(H*z)
            im=im.resize((w,h),Image.BICUBIC).crop(((w-W)//2,(h-H)//2,(w-W)//2+W,(h-H)//2+H))
            im.alpha_composite(Image.new('RGBA',(W,H),ACC+(int(60*(1-u)),)))
    return im.convert('RGB')

def audio(path):
    sr=44100; a=np.zeros(int(sr*DUR)); rng=np.random.default_rng(2)
    def add(at,s):
        i=int(at*sr); n=min(len(s),len(a)-i)
        if n>0: a[i:i+n]+=s[:n]
    def tone(f,d,v,dec,f2=None):
        x=np.arange(int(sr*d))/sr; ph=2*np.pi*(f*x+((f2-f)*x*x/(2*d) if f2 else 0))
        return v*np.sin(ph)*np.exp(-dec*x)*np.minimum(1,x*250)
    def whoosh(d,v):
        n=int(sr*d); x=np.linspace(0,1,n); s=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same')
        return v*s*np.sin(np.pi*x)**2
    beat=60/100; t=0; i=0
    roots=[110,110,87.3,98]
    while t<DUR-.3:
        r=roots[(i//8)%4]
        if i%2==0: add(t,tone(95,.22,.22,16,45))
        add(t+beat/4,whoosh(.05,.05))
        add(t,tone(r,.28,.09,7))
        add(t,tone(r*[4,5,6,5][i%4],.25,.035,10))
        t+=beat/2; i+=1
    for c in (3,7,9,21,26): add(c-.2,whoosh(.4,.55))
    for k in range(8): add(.9+k/11,tone(1800,.03,.07,120))
    for k in range(12): add(3+k*.17,tone(500+60*k,.08,.1,35))
    for at in (8.45,10.2,22.6,23.1,24.1): add(at,tone(660,.18,.2,18,990))
    for at in (12.4,16.3,18.1): add(at,whoosh(.8,.3))
    for at in (16.2,26.85):
        for j,f in enumerate((784,988,1175)): add(at+j*.07,tone(f,.7,.13,5))
    add(19.0,tone(180,.45,.35,6,110)); add(19.4,tone(150,.35,.25,7))
    a*=np.minimum(1,(DUR-np.arange(len(a))/sr)/.8)
    a=np.tanh(a*1.3)*.85
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32000).astype(np.int16).tobytes())

if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[2].split(',')]
        sh=Image.new('RGB',(360*5,640*((len(ts)+4)//5)),'white')
        for i,t in enumerate(ts): sh.paste(frame(t).resize((360,640),Image.LANCZOS),((i%5)*361,(i//5)*641))
        sh.save('/home/claude/sheet2.png')
    else:
        audio('/home/claude/b.wav')
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/home/claude/b.wav',
          '-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
          '/mnt/user-data/outputs/cess-api-motion.mp4'],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
