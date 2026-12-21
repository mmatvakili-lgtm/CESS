import math, subprocess, sys, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw
import mg, v3
from mg import W,H,FPS,BG,PANEL,LINE,TXT,MUT,ACC,WARN,box,paste,background,out,back,clamp,label
from v3 import el,T,BOXES
DUR=58.0; CUTS=(3.5,9.5,16.5,21.5,41,48,53.5)
RICE=(255,250,230); STEW=(62,104,52); BEAN=(160,70,52); DARK=(20,40,36)

def icon(fn):
    @lru_cache(None)
    def make(w=300,h=300):
        im=Image.new('RGBA',(900,900)); fn(ImageDraw.Draw(im))
        return im.resize((w,h),Image.LANCZOS)
    return make
@icon
def plate(d):
    d.ellipse((30,330,870,730),fill=(236,242,240)); d.ellipse((110,370,790,680),fill=(208,220,216))
    d.ellipse((150,380,520,640),fill=RICE); d.ellipse((440,420,750,660),fill=STEW)
    for x,y in ((500,480),(600,460),(650,550),(540,570)): d.ellipse((x,y,x+62,y+46),fill=BEAN)
    for x in (300,450,600):
        d.line([(x,330),(x-35,260),(x+25,190),(x-10,110)],fill=(238,244,241,190),width=22,joint='curve')
@icon
def empty(d):
    d.ellipse((60,330,840,730),fill=(236,242,240)); d.ellipse((170,385,730,665),fill=(204,216,212))
    d.line((40,260,40,760),fill=MUT,width=26); d.line((875,260,875,760),fill=MUT,width=26)
@icon
def waiter(d):
    d.ellipse((330,90,570,330),fill=TXT)                                  # head
    d.rounded_rectangle((220,350,680,880),150,fill=TXT)                   # body
    d.polygon([(390,350),(510,350),(450,640)],fill=DARK)
    d.polygon([(385,390),(450,430),(385,470)],fill=ACC); d.polygon([(515,390),(450,430),(515,470)],fill=ACC)
    d.line([(250,480),(120,420),(130,270)],fill=TXT,width=80,joint='curve')  # raised arm
    d.rounded_rectangle((10,235,290,275),20,fill=ACC); d.chord((45,120,255,340),180,360,fill=ACC); d.ellipse((132,95,168,135),fill=ACC)
@icon
def pot(d):
    d.rounded_rectangle((160,380,740,780),110,fill=(92,122,116)); d.rounded_rectangle((60,440,180,510),30,fill=MUT); d.rounded_rectangle((720,440,840,510),30,fill=MUT)
    d.chord((150,230,750,530),180,360,fill=(130,164,156)); d.rounded_rectangle((120,370,780,420),25,fill=TXT); d.rounded_rectangle((390,170,510,240),30,fill=ACC)
@icon
def phone(d):
    d.rounded_rectangle((230,40,670,860),90,fill=TXT); d.rounded_rectangle((265,110,635,780),40,fill=DARK)
    for y in (220,370,520): d.rounded_rectangle((320,y,580,y+90),30,fill=ACC)
@icon
def cross(d):
    d.ellipse((60,60,840,840),fill=WARN)
    d.line((300,300,600,600),fill=BG,width=100); d.line((600,300,300,600),fill=BG,width=100)
@lru_cache(None)
def clockface(hm=True):
    im=Image.new('RGBA',(1200,1200)); d=ImageDraw.Draw(im)
    d.ellipse((20,20,1180,1180),fill=PANEL,outline=ACC,width=40)
    for i in range(12):
        a=i*math.tau/12; r0=470 if i%3==0 else 500
        d.line((600+math.sin(a)*r0,600-math.cos(a)*r0,600+math.sin(a)*535,600-math.cos(a)*535),fill=TXT,width=24)
    for ang,ln,wd,c in ((50,300,46,TXT),(240,440,30,ACC)):   # 1:40
        a=math.radians(ang); d.line((600,600,600+math.sin(a)*ln,600-math.cos(a)*ln),fill=c,width=wd)
    d.ellipse((555,555,645,645),fill=TXT)
    return im.resize((400,400),Image.LANCZOS)

def shake(t,t0,d=.7,amp=34):
    u=(t-t0)/d
    return math.sin(u*math.tau*5)*amp*(1-u) if 0<u<1 else 0

def scene(t):
    BOXES.clear()
    if 21.5<=t<41:
        o=12.5+(t-21.5)/1.25; im=v3.scene(o)
        if 18.8<=o<22.6:
            u=back((o-18.8)/.6); el(im,'food',plate(230,230),260,1215+60*(1-u),o,18.8,22.6,max(.1,u))
        if o>=24.4: el(im,'x',cross(120,120),230+shake(o,24.4,.8,26),1220,o,24.4,28)
        return im
    if 41<=t<48:
        o=28+(t-41)*6/7; im=v3.scene(o)
        for i,(ic,t0) in enumerate(((phone,28.8),(waiter,29.8),(pot,30.8))):
            el(im,'r%d'%i,ic(120,120),200,620+i*240,o,t0,34)
        return im
    if t>=53.5:
        im=Image.new('RGBA',(W,H),(255,255,255,255))
        el(im,'w1',T('تهیه‌شده توسط',54,(96,112,108),False),540,760,t,53.8)
        el(im,'w2',T('انجمن علمی مهندسی کامپیوتر',58,(14,40,70)),540,900,t,54.3)
        el(im,'w3',T('دانشگاه کاشان',72,(14,40,70)),540,1030,t,54.8)
        el(im,'w4',label('@cess_uk',52,(14,40,70),True,True),540,1250,t,55.3)
        return im
    im=background(t,WARN if 14.6<=t<16.5 else ACC)
    if t<3.5:
        el(im,'a',T('به زبون آدمیزاد',132),540,700,t,0.0,3.5)
        el(im,'bb',box(380,110,55,ACC,None,0),540,900,t,.4,3.5); el(im,'bb',T('قسمت اول',50,BG),540,900,t,.4,3.5)
        el(im,'c',T('API چیه؟',120,ACC),540,1140,t,.9,3.5)
    elif t<9.5:
        el(im,'clock',clockface(),540,640,t,3.6,9.5)
        el(im,'time',T('ساعت ۱:۴۰',96),540,950,t,4.2,9.5)
        el(im,'class',T('ساعت ۲ کلاس داری...',54,MUT,False),540,1080,t,5.4,9.5)
        el(im,'hung',T('و خیلی گشنه‌ای!',84,ACC),540,1205,t,6.8,9.5)
        el(im,'emp',empty(220,220),540,1400,t,7.2,9.5)
    elif t<16.5:
        el(im,'k1',T('فرض کن خودت',76),540,370,t,9.7,16.5)
        el(im,'k2',T('رفتی تو آشپزخونه',76,ACC),540,490,t,10.0,16.5)
        for i,(x,y) in enumerate(((320,790),(760,790),(320,1130),(760,1130))):
            dx=shake(t,14.6,.9) if i==1 else 0
            el(im,'p%d'%i,pot(270,270),x+dx,y,t,10.7+i*.35,16.5)
            if i!=1 or t<14.6: el(im,'qm%d'%i,T('؟',72,TXT),x,y-155,t,11.0+i*.35,16.5)
        if t>=14.6: el(im,'qm1',cross(96,96),760+shake(t,14.6,.9),640,t,14.6,16.5)
        el(im,'ask',T('کدومش قرمه‌سبزیه؟!',72),540,1390,t,12.8,16.5)
    else:
        el(im,'n1',T('لازم نیست بدونی.',88),540,430,t,16.7,21.5)
        el(im,'w',waiter(520,520),540,850,t,17.7,21.5)
        el(im,'n2',T('فقط به گارسون',70),540,1230,t,18.8,21.5)
        el(im,'n3',T('سفارش بده.',92,ACC),540,1370,t,19.3,21.5)
    if 48<=t:
        BOXES.clear(); im=background(t)
        el(im,'e1',T('تو آشپزخونه نرو،',92),540,450,t,48.1,53.5)
        el(im,'e2',box(760,180,90,ACC,None,0),540,660,t,49.0,53.5); el(im,'e2',T('سفارش بده.',96,BG),540,660,t,49.0,53.5)
        el(im,'ew',waiter(380,380),330,1000,t,49.6,53.5); el(im,'ep',plate(380,380),760,1040,t,49.9,53.5)
        el(im,'e4',T('بفرست برای رفیق گشنه‌ت!',58),540,1340,t,50.6,53.5)
    return im

def frame(t):
    im=scene(t)
    if 3.5<=t<53.5:
        for g,spr,y in (('head',box(620,96,48,(16,34,30,255),ACC,4),215),('head',T('به زبون آدمیزاد  |  API',44,ACC),215),
                        ('foot',box(430,84,42,(16,34,30,255),LINE,3),1590),('foot',label('@cess_uk',42,TXT,True,True),1590)):
            paste(im,spr,540,y); BOXES[g]=(540-310,y-48,540+310,y+48) if g=='head' else (325,y-42,755,y+42)
    for c in CUTS:
        d=abs(t-c)
        if d<.25: im.alpha_composite(Image.new('RGBA',(W,H),BG+(int(255*(1-d/.25)),)))
    return im.convert('RGB')

def check():
    bad={}
    for n in range(int(DUR*10)):
        t=n/10; frame(t); k=[x for x in BOXES if not x.startswith('dots')]
        for i,a in enumerate(k):
            x=BOXES[a]
            for b in k[i+1:]:
                y=BOXES[b]
                ow=min(x[2],y[2])-max(x[0],y[0]); oh=min(x[3],y[3])-max(x[1],y[1])
                if ow>2 and oh>2: bad.setdefault((a,b),(t,int(ow),int(oh)))
    print('overlaps:',bad or 'none')

def audio(path):
    sr=44100; a=np.zeros(int(sr*DUR))
    def add(at,s):
        i=int(at*sr); n=min(len(s),len(a)-i); a[i:i+n]+=s[:n]
    def tone(f,d,v,dec,att=.008):
        x=np.arange(int(sr*d))/sr
        return v*np.sin(2*np.pi*f*x)*np.exp(-dec*x)*np.minimum(1,x/att)*np.minimum(1,(d-x)/.03)
    ch=[(220,277,330),(196,247,294),(175,220,262),(196,247,294)]
    for i in range(int(DUR/3.5)+1):
        if i*3.5<DUR:
            for f in ch[i%4]: add(i*3.5,tone(f,3.8,.026,.25,1.2))
    flow=lambda o: 21.5+(o-12.5)*1.25
    mp=lambda o: 41+(o-28)*7/6
    for at in [0.05,.4,.9,3.6,4.2,5.4,6.8,9.7,10.7,11.05,11.4,11.75,12.8,16.7,17.7,18.8,flow(12.6),flow(13.4),flow(13.8),flow(14.4),flow(22.6),
               mp(28.8),mp(29.8),mp(30.8),mp(31.8),48.1,49.6,50.6,53.8]: add(at,tone(520,.14,.15,28))
    for o in (15.2,20.0,23.2,25.0):
        add(flow(o),tone(440,.2,.13,14)); add(flow(o+.6),tone(660,.2,.13,14))
    for at in (flow(18.8),49.0):
        for j,f in enumerate((660,880,1100)): add(at+j*.09,tone(f,.7,.13,5))
    for at in (14.6,flow(24.4)):
        add(at,tone(165,.22,.32,6)); add(at+.26,tone(130,.42,.32,6))
    a*=np.minimum(1,(DUR-np.arange(len(a))/sr)/1.2); a*=.8/np.abs(a).max()
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32000).astype(np.int16).tobytes())

if __name__=='__main__':
    if sys.argv[1]=='check':
        check()
        ts=[2,8.5,13.8,15.2,20.5,27,31,33,39,46,52,57]
        sh=Image.new('RGB',(2172,1282),'gray')
        for i,t in enumerate(ts): sh.paste(frame(t).resize((360,640),Image.LANCZOS),((i%6)*362,(i//6)*642))
        sh.save('sheet5.png')
    else:
        audio('d.wav')
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','d.wav',
          '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
          '/mnt/user-data/outputs/cess-api-v5.mp4'],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
        frame(2.5).save('/mnt/user-data/outputs/cess-api-v5-cover.png')
