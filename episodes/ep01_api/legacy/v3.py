import math, subprocess, sys, wave
import numpy as np
from PIL import Image
import mg
from mg import W,H,FPS,BG,PANEL,LINE,TXT,MUT,ACC,WARN,label,box,dot,paste,background,out,back,clamp
DUR=39.0
CUTS=(4,9,12.5,28,34)
BOXES={}
def el(im,group,spr,cx,cy,t,t0,t1=99,scale=1.0):
    """one motion system for everything: 0.45s rise+fade in, 0.3s fade out"""
    k=out((t-t0)/.45); a=k*(1-clamp((t-(t1-.3))/.3))
    if a<=.01: return
    y=cy+36*(1-k); paste(im,spr,cx,y,a,scale)
    if a>.5:
        w,h=spr.width*scale,spr.height*scale; b=(cx-w/2,y-h/2,cx+w/2,y+h/2)
        g=BOXES.get(group); BOXES[group]=b if not g else (min(g[0],b[0]),min(g[1],b[1]),max(g[2],b[2]),max(g[3],b[3]))
def T(s,size,c=TXT,bold=True): return label(s,size,c,bold)

CODE=['GET /kitchen/pots','ERROR: permission denied','rice.cook(water=??)','if pot == None: panic()',
      'sudo open fridge','TypeError: spoon','404 plate not found','kitchen.rm(-rf)']

def scene(t):
    BOXES.clear()
    im=background(t, WARN if 24.4<=t<28 else ACC)
    if t<4:
        el(im,'clock',T('۱:۴۰',230),540,600,t,0.05,4)
        el(im,'sub',T('کلاس ساعت دوئه.',54,MUT,False),540,880,t,1.0,4)
        el(im,'hungry',T('و تو گشنه‌ای.',100,ACC),540,1060,t,2.0,4)
    elif t<9:
        el(im,'ct',T('فرض کن خودت رفتی تو آشپزخونه:',46),540,335,t,4.1,6.4)
        for i,c in enumerate(CODE):
            bad=('ERROR' in c or '404' in c or 'Error' in c); x=300 if i%2 else 780; y=430+i*130
            el(im,'c%d'%i,box(470,86,18,PANEL,WARN if bad else LINE,3),x,y,t,4.05+i*.2,6.4)
            el(im,'c%d'%i,label(c,28,WARN if bad else MUT,False,True),x,y,t,4.05+i*.2,6.4)
        el(im,'q1',T('گیج‌کننده‌ست،',92),540,800,t,6.4,9)
        el(im,'q2',T('نه؟',92,ACC),540,960,t,7.0,9)
    elif t<12.5:
        el(im,'n1',T('لازم نیست.',110),540,640,t,9.1,12.5)
        el(im,'n2',T('فقط سفارش بده.',60,MUT,False),540,810,t,10.0,12.5)
        press=1-.08*math.sin(math.pi*clamp((t-11.8)/.35))
        el(im,'btn',box(520,160,80,ACC,None,0),540,1050,t,10.8,12.5,press)
        el(im,'btn',T('سفارش',68,BG),540,1050,t,10.8,12.5,press)
    elif t<28:
        E=28
        el(im,'title1',T('تو سفارش می‌دی،',76),540,335,t,12.6,E)
        el(im,'title2',T('آشپزخونه رو نمی‌بینی.',64,ACC),540,482,t,13.0,E)
        def card(g,cy,head,title,col,edge,t0,state_t):
            el(im,g,box(840,200,32,PANEL,edge,4),540,cy,t,t0,E)
            h=T(head,30,MUT,False); el(im,g,h,910-h.width/2,cy-48,t,t0,E)
            s=T(title,48,col); el(im,g,s,910-s.width/2,cy+30,t,max(t0,state_t),E)
        if t<21.3 : card('app',660,'برنامه‌ی تو','«قرمه‌سبزی می‌خوام»',TXT,LINE,13.4,0)
        elif 22.6<=t<26.8: card('app',660,'برنامه‌ی تو','«کباب می‌خوام»',TXT,LINE,13.4,22.6)
        elif t>=26.8: card('app',660,'جواب رسید','کباب تموم شده',WARN,WARN,13.4,26.8)
        if 21.3<=t<22.6: card('app',660,'جواب رسید','نوش جان!',ACC,ACC,13.4,21.3)
        st=[(0,'منتظر سفارش...',MUT,LINE),(16.4,'در حال آماده‌کردن...',TXT,LINE),(18.8,'قرمه‌سبزی آماده‌ست',ACC,ACC),(20.2,'ارسال شد',MUT,LINE),
            (22.6,'منتظر سفارش...',MUT,LINE),(24.4,'کباب تموم شده',WARN,WARN)]
        t0,title,col,edge=[s for s in st if t>=s[0]][-1]
        card('server',1220,'آشپزخونه (سرور)',title,col,edge,13.8,t0)
        pulse=1+.07*max(math.sin(math.pi*clamp((t-x)/.35)) for x in (15.8,20.6,23.8,25.6))
        el(im,'api',box(480,124,62,ACC,None,0),540,940,t,14.4,E,pulse)
        el(im,'api',T('API  =  گارسون',46,BG),540,940,t,14.4,E,pulse)
        for y in (800,845,1045,1085):
            el(im,'dots%d'%y,dot(5),540,y,t,14.6,E)
        def chip(txt,t0,down,color):
            # two legs: card -> waiter, waiter -> other card (never crosses them)
            legs=((792,846),(1034,1086)) if down else ((1086,1034),(846,792))
            for i,(y0,y1) in enumerate(legs):
                u=(t-t0-i*.6)/.6
                if 0<=u<1:
                    a=min(1,u*5,(1-u)*5); y=y0+(y1-y0)*mg.io(u)
                    paste(im,box(230,66,33,color,None,0),540,y,a); paste(im,T(txt,32,BG),540,y,a)
        chip('درخواست',15.2,True,ACC); chip('جواب',20.0,False,ACC)
        chip('درخواست',23.2,True,ACC); chip('خطا',25.0,False,WARN)
        for i,(a,b,s) in enumerate(((15.2,18,'گارسون سفارشت رو می‌بره.'),(18,20,'آشپزخونه کار خودشو می‌کنه.'),
                                   (20,22.6,'و جواب رو برات میاره.'),(22.6,24.8,'این دفعه کباب می‌خوای.'),(24.8,28,'حتی «نه» هم یه جواب واضحه.'))):
            if a<=t<b:
                el(im,'cap',box(880,112,28,(8,14,13,255),LINE,3),540,1470,t,a,b)
                el(im,'cap',T(s,40,TXT,False),540,1470,t,a,b)
    elif t<34:
        el(im,'h',T('پس API چیه؟',88),540,400,t,28.1,34)
        for i,(t0,old,new) in enumerate(((28.8,'تو','برنامه‌ی درخواست‌دهنده'),(29.8,'گارسون','API'),(30.8,'آشپزخونه','سرور'))):
            y=620+i*240; hi=i==1
            el(im,'r%d'%i,box(840,190,36,ACC if hi else PANEL,ACC,4),540,y,t,t0,34)
            el(im,'r%d'%i,T(old,34,BG if hi else MUT,False),540,y-46,t,t0,34)
            el(im,'r%d'%i,T(new,54,BG if hi else TXT),540,y+30,t,t0,34)
        el(im,'sum1',T('قرارِ سفارش دادن',48,ACC),540,1340,t,31.8,34)
        el(im,'sum2',T('بین دو تا برنامه.',48),540,1430,t,31.8,34)
    else:
        el(im,'e1',T('تو آشپزخونه نرو،',88),540,660,t,34.1)
        el(im,'e2',box(820,190,95,ACC,None,0),540,890,t,34.8)
        el(im,'e2',T('سفارش بده.',94,BG),540,890,t,34.8)
        el(im,'e3',T('API به زبون آدمیزاد',46,ACC),540,1130,t,35.8)
        el(im,'e4',T('بفرست برای رفیقت',42,MUT,False),540,1260,t,36.4)
        el(im,'e5',label('CESS',52,TXT,True,True),540,1390,t,36.4)
    return im

def frame(t):
    im=scene(t)
    if 4<=t<34:
        s=T('به زبون آدمیزاد',30,MUT,False); paste(im,s,540,240)
    for c in CUTS:                     # same soft dip for every scene change
        d=abs(t-c)
        if d<.2: im.alpha_composite(Image.new('RGBA',(W,H),BG+(int(255*(1-d/.2)),)))
    return im.convert('RGB')

def check():
    bad={}
    for n in range(int(DUR*10)):
        t=n/10; frame(t); k=[x for x in BOXES if not x.startswith('dots')]
        for i,a in enumerate(k):
            x=BOXES[a]
            if x[0]<0 or x[2]>W: bad.setdefault((a,'offscreen'),t)
            for b in k[i+1:]:
                y=BOXES[b]
                if min(x[2],y[2])-max(x[0],y[0])>2 and min(x[3],y[3])-max(x[1],y[1])>2: bad.setdefault((a,b),t)
    print('overlaps:',bad or 'none')

def audio(path):
    sr=44100; a=np.zeros(int(sr*DUR))
    def add(at,s):
        i=int(at*sr); n=min(len(s),len(a)-i); a[i:i+n]+=s[:n]
    def tone(f,d,v,dec,att=.008):
        x=np.arange(int(sr*d))/sr
        return v*np.sin(2*np.pi*f*x)*np.exp(-dec*x)*np.minimum(1,x/att)*np.minimum(1,(d-x)/.03)
    for i,chord in enumerate([(220,277,330),(196,247,294),(175,220,262),(196,247,294)]*3):   # soft pad
        at=i*3.5
        if at<DUR:
            for f in chord: add(at,tone(f,3.8,.028,.25,1.2))
    pop=lambda at: add(at,tone(520,.14,.16,28))
    for at in (.05,1.0,2.0,6.4,7.0,9.1,10.0,10.8,12.6,13.4,13.8,14.4,22.6,28.1,28.8,29.8,30.8,31.8,34.1,35.8,36.4): pop(at)
    for i in range(8): add(4.05+i*.2,tone(880,.07,.08,45))
    add(11.85,tone(300,.12,.3,30))
    for at in (15.2,20.0,23.2,25.0): add(at,tone(440,.18,.14,14)); add(at+.6,tone(660,.18,.14,14))
    for at in (18.8,34.8):
        for j,f in enumerate((660,880,1100)): add(at+j*.09,tone(f,.6,.13,6))
    add(24.4,tone(160,.25,.3,8)); add(24.68,tone(125,.4,.3,7))
    a*=np.minimum(1,(DUR-np.arange(len(a))/sr)/1.0)
    a*=.8/np.abs(a).max()
    with wave.open(path,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32000).astype(np.int16).tobytes())

if __name__=='__main__':
    m=sys.argv[1]
    if m=='check':
        check()
        ts=[1.5,3,5.8,8,11.5,14,15.5,16.1,19.3,20.3,23.5,25.3,27,33,38]
        sh=Image.new('RGB',(2710,1928),'white')
        for i,t in enumerate(ts): sh.paste(frame(t).resize((540,960),Image.LANCZOS),((i%5)*543,(i//5)*643)) if False else sh.paste(frame(t).resize((360,640),Image.LANCZOS),((i%5)*362,(i//5)*642))
        sh.crop((0,0,1810,1926)).save('sheet3.png')
    else:
        audio('c.wav')
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','c.wav',
          '-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
          '/mnt/user-data/outputs/cess-api-v4.mp4'],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
