"""Episode 2: Phishing. All timings below are in the *internal* timeline;
real time = internal * WARP (pace knob, see docs/WORKFLOW.md)."""
import math
from functools import lru_cache
from PIL import Image
from engine import core as w, icons as w2
from engine.core import W,H,T,box,dot,ring,sprite,paste,el,out,io,back,clamp,lerp,BOXES,IGW,IGC,LOGO
from engine.icons import INK,WHITE,GR,PINK,ORA,YEL,CYA,MINT,VIO,RED
from engine import layout as L
ACC=(255,92,150); PANEL=(28,32,86); PANEL2=(38,44,108); LINE=(90,98,170); DIM=(70,76,130); SKIN=(245,200,165); BLUE=(60,130,255)
HEAD=(8,10,40)
DUR=143.0
WARP=0.90
SEG=dict(s0=0,s1=8,s2=24.5,s2b=44.5,s3=52.5,s4=72.5,s5=104.5,s6=123.0,logo=140.0)
CUTS=tuple(SEG[k] for k in ('s1','s2','s2b','s3','s4','s5','s6','logo'))
def TF(s,size,maxw,color=WHITE,lal=True,d='rtl'):
    while size>24:
        sp=T(s,size,color,lal,d)
        if sp.width<=maxw: return sp
        size-=2
    return T(s,size,color,lal,d)
def bgt(t): return w2.bgt(t)
def P(im,g,text,size,bg,fg,cx,cy,t,t0,t1=99,wd=None,pop=True,lal=True,d='rtl'):
    s=T(text,size,fg,lal,d); b=box(wd or s.width+90,int(size*1.7),int(size*.85),bg)
    el(im,g,b,cx,cy,t,t0,t1,pop=pop); el(im,g,s,cx,cy,t,t0,t1,pop=pop)
def cap_box(im,g,lines,t,t0,t1,y,size=52,col=WHITE):
    h=70+len(lines)*(size+22)
    el(im,g,box(940,h,40,(8,16,14,240),LINE,3),540,y,t,t0,t1)
    for i,s in enumerate(lines): el(im,g,T(s,size,col),540,y-(h-70)/2+i*(size+22),t,t0+.1+i*.1,t1)
def figure(body,tie=False):
    return person(body,tie)
@lru_cache(None)
def person(body,tie=False):
    def f(p):
        p.r((40,170,260,420),70,body); p.e((70,12,230,172),SKIN); p.e((66,0,234,100),(60,40,36))
        p.e((112,80,128,96),INK); p.e((172,80,188,96),INK); p.a((120,96,180,140),20,160,INK,7)
        if tie: p.p([(135,170),(165,170),(180,290),(150,320),(120,290)],RED)
    return sprite(300,430,f)
@lru_cache(None)
def bank():
    def f(p):
        p.e((4,4,296,296),BLUE); p.p([(60,120),(150,60),(240,120)],WHITE)
        for x in (74,126,178): p.r((x,132,x+34,208),6,WHITE)
        p.r((60,218,240,244),8,WHITE)
    return sprite(300,300,f)
def mk(fn,w_=240,h_=240): return lru_cache(None)(lambda:sprite(w_,h_,fn))
mailic=mk(lambda p:(p.e((4,4,236,236),CYA),p.r((50,70,190,170),14,WHITE),p.l([(54,80),(120,134),(186,80)],CYA,10)))
def _sms(p):
    p.e((4,4,236,236),ORA); p.r((46,56,194,150),26,WHITE); p.p([(80,146),(80,186),(118,148)],WHITE)
    for x in (82,112,142): p.e((x,92,x+16,108),ORA)
smsic=mk(_sms)
callic=mk(lambda p:(p.e((4,4,236,236),MINT),p.l([(70,80),(70,60),(104,60),(112,100),(96,112),(130,150),(144,134),(180,142),(180,174),(160,176)],INK,16)))
def _tg(p): p.e((4,4,236,236),PINK); p.e((46,46,194,194),WHITE); p.e((74,74,166,166),PINK); p.e((100,100,140,140),WHITE)
targetic=mk(_tg)
def _cl(p):
    p.e((4,4,236,236),VIO); p.r((54,50,150,160),12,(210,200,255)); p.r((88,82,184,192),12,WHITE)
    for y in (112,138,164): p.l([(104,y),(168,y)],VIO,9)
cloneic=mk(_cl)
def _sc(p):
    p.e((4,4,256,256),RED); p.e((60,40,200,190),INK); p.p([(60,190),(200,190),(230,240),(30,240)],INK); p.e((86,92,174,168),(250,220,200)); p.e((104,116,120,132),INK); p.e((140,116,156,132),INK)
scam=mk(_sc,260,260)
tog_green=mk(lambda p:(p.r((6,6,294,144),69,MINT),p.e((156,18,282,132),WHITE)),300,150)
@lru_cache(None)
def phoneframe(): return box(600,1060,64,PANEL2,LINE,6)
def stamp(im,txt,cx,cy,t,t0,t1,rot=-12):
    k=clamp((t-t0)/.25); a=k*(1-clamp((t-(t1-.3))/.3))
    if a<=.01: return
    s=T(txt,96,RED); b=box(s.width+80,170,34,(255,255,255,235),RED,10)
    spr=Image.new('RGBA',b.size); spr.paste(b,(0,0),b); spr.paste(s,((b.width-s.width)//2,(b.height-s.height)//2),s)
    paste(im,spr,cx,cy,a,max(.4,2-k),rot)
def row_box(im,g,cx,cy,w_,h_,t,t0,t1,c,cur):
    el(im,g,box(w_,h_,44,PANEL,c if cur else DIM,6 if cur else 3),cx,cy,t,t0,t1,pop=True)

def s0(t):
    return L.first_page(THEME,t,'قسمت دوم','فیشینگ','با یک کلیک روی لینک جعلی،','اطلاعاتت از دست می‌ره!','مشکلی که هر کاربر اینترنت ممکنه باهاش روبه‌رو بشه')
@lru_cache(None)
def tail(): return sprite(60,48,lambda p:p.p([(0,0),(60,0),(30,48)],WHITE))
def s1(t):
    r=t-SEG['s1']; im=bgt(t); S=SEG['s1']; E=SEG['s2']
    el(im,'bk',bank(),540,415,t,S+.3,E,sc=.6,pop=True); el(im,'bl',T('جلوی شعبه‌ی بانک',48,GR,False),540,540,t,S+.6,E)
    from . import figs
    el(im,'f1',figs.employee(r>=10.4),300,1085,t,S+1.2,E,sc=.8); el(im,'f2',figs.youfig(),780,1085,t,S+1.5,E,sc=.8)
    lab=T('کلاهبردار',46,RED) if r>=10.4 else T('«کارمند بانک»',46,WHITE)
    el(im,'t1',lab,300,1370,t,S+1.6,E); el(im,'t2',T('تو',56,WHITE),780,1370,t,S+1.8,E)
    for (a,b,l1,l2) in ((2.6,6.2,'سلام، من از طرف','بانک هستم.'),(6.2,10.2,'کارت و رمزت رو بده','تا اطلاعاتت رو بررسی کنم.')):
        a+=S; b+=S
        el(im,'b1',box(520,200,50,WHITE),300,690,t,a,b); el(im,'b1',tail(),300,812,t,a,b); el(im,'b1',T(l1,44,INK),300,665,t,a+.1,b); el(im,'b1',T(l2,44,INK),300,725,t,a+.2,b)
    el(im,'th',box(440,170,50,WHITE),780,690,t,S+7.6,S+10.2); el(im,'th',tail(),780,800,t,S+7.6,S+10.2); el(im,'th',T('ظاهراً کارمند بانکه',44,INK),780,690,t,S+7.7,S+10.2)
    stamp(im,'کلاهبردار!',300,1085,t,S+10.4,S+12.6)
    el(im,'x1',T('فیشینگ (Phishing)',92,YEL),540,1470,t,S+11.2,E); el(im,'x2',T('همین ماجراست، در دنیای اینترنت',54,WHITE),540,1565,t,S+11.9,E)
    el(im,'x3',T('فریب کاربر برای دزدیدن',44,GR,False),540,1645,t,S+13.0,E); el(im,'x4',T('اطلاعات شخصی و محرمانه',44,GR,False),540,1700,t,S+13.3,E)
    return im
def s2(t):
    S=SEG['s2']; r=t-S; im=bgt(t); E=SEG['s2b']
    el(im,'h',T('نمونه‌ی واقعی: پیامک فیشینگ',60,WHITE),540,390,t,S+.3,E)
    el(im,'ph',phoneframe(),540,1000,t,S+.7,E,pop=True)
    if r<10.6:
        P(im,'ph','سرشماره ناشناس',38,RED,WHITE,540,610,t,S+1.4,S+10.6,pop=False)
        el(im,'ph',box(500,250,44,WHITE),540,770,t,S+2.0,S+10.6)
        for i,s_ in enumerate(('کاربر گرامی، حساب شما','به دلیل فعالیت مشکوک','مسدود شده است.')): el(im,'ph',T(s_,40,INK),540,700+i*58,t,S+2.2+i*.4,S+10.6)
        el(im,'ph',box(500,250,44,WHITE),540,1040,t,S+5.4,S+10.6)
        for i,s_ in enumerate(('برای جلوگیری از مسدودی','دائمی، همین حالا وارد','لینک زیر شوید.')): el(im,'ph',T(s_,40,INK),540,970+i*58,t,S+5.6+i*.4,S+10.6)
        P(im,'ph','bank-security-example.com',32,BLUE,WHITE,540,1260,t,S+8.2,S+10.6,wd=500,lal=False,d='ltr')
        u=(t-(S+9.6))/.6
        if 0<u<1: paste(im,ring(int(34+60*u),WHITE,8),700,1262,1-u)
        if S+2.8<=t<S+6.0: P(im,'an','ترس: «حساب شما مسدود می‌شود!»',50,ORA,INK,540,1630,t,S+2.8,S+6.0,wd=940)
        if S+6.0<=t<S+10.6: P(im,'an','عجله: «همین حالا وارد شوید!»',50,YEL,INK,540,1630,t,S+6.0,S+10.6,wd=940)
    else:
        q=lambda x:S+x
        el(im,'ph',box(520,940,40,WHITE),540,1000,t,q(10.6),E)
        el(im,'ph',box(520,110,30,BLUE),540,590,t,q(10.8),E); el(im,'ph',T('سامانه بانکی',48,WHITE),540,590,t,q(10.9),E)
        el(im,'ph',T('bank-security-example.com',30,RED,False,'ltr'),540,690,t,q(11.4),E)
        el(im,'ph',T('شماره کارت',38,INK),700,770,t,q(11.9),E); el(im,'ph',box(480,76,18,(232,234,246)),540,840,t,q(11.9),E); el(im,'ph',T('XXXX XXXX XXXX XXXX',32,(110,115,150),False,'ltr'),540,840,t,q(12.2),E)
        el(im,'ph',T('رمز دوم',38,INK),740,930,t,q(13.0),E); el(im,'ph',box(480,76,18,(232,234,246)),540,1000,t,q(13.0),E); el(im,'ph',T('••••••',44,(110,115,150),False,'ltr'),540,1000,t,q(13.3),E)
        el(im,'ph',box(400,90,45,BLUE),540,1140,t,q(14.1),E); el(im,'ph',T('ورود به سامانه',44,WHITE),540,1140,t,q(14.2),E)
        stamp(im,'سایت جعلی!',540,1000,t,q(15.4),E)
        P(im,'an','ظاهرش شبیه سایت بانکه، ولی از بانک نیست',44,RED,WHITE,540,1630,t,q(16.2),E,wd=940)
    return im
def s2b(t):
    S=SEG['s2b']; E=SEG['s3']; im=bgt(t)
    el(im,'h',T('اطلاعات واردشده کجا می‌ره؟',72,WHITE),540,420,t,S+.2,E)
    el(im,'p',w2.i_phone(),540,640,t,S+.6,E,sc=.9,pop=True); el(im,'pl',T('گوشی قربانی',48,WHITE),540,800,t,S+.8,E)
    el(im,'sc',scam(),540,1250,t,S+1.2,E,sc=.9,pop=True); el(im,'sl',T('کلاهبردار',48,WHITE),540,1410,t,S+1.4,E)
    for i in range(5): el(im,None,dot(6,(120,150,140)),540,900+i*55,t,S+1.8,E)
    if t>S+2.4:
        u=((t-S-2.4)*.5)%1; y=lerp(900,1150,io(u)); a=min(1,u*8,(1-u)*8)*clamp((E-t)/.3)
        paste(im,box(520,80,40,PINK),540,y,a); paste(im,T('شماره کارت + رمز',42,INK),540,y,a)
    cap_box(im,'cp',['اطلاعاتی که وارد شد،','مستقیم به دست کلاهبردار می‌رسه'],t,S+3.6,E,1595,50)
    return im
def s3(t):
    S=SEG['s3']; E=SEG['s4']; im=bgt(t)
    el(im,'h',T('فیشینگ چطور انجام می‌شه؟',70,WHITE),540,400,t,S+.2,E)
    rows=(('جلب اعتماد','خودش رو جای بانک، گوگل یا','یک شرکت معتبر جا می‌زنه',CYA),('فریب دادن','می‌گه حسابت مسدود شده','یا برنده‌ی جایزه شدی',ORA),('هدایت به لینک جعلی','لینکی می‌فرسته که به','سایت تقلبی می‌رسه',YEL),('سرقت اطلاعات','قربانی رمز، شماره کارت','یا اطلاعات ورودش رو وارد می‌کنه',PINK),('سوءاستفاده','مهاجم از اطلاعات برای دسترسی','غیرمجاز یا سرقت استفاده می‌کنه',RED))
    for i,(n,d1,d2,c) in enumerate(rows):
        y=590+i*222; t0=S+1.1+i*3.6; cur=t<t0+3.6
        row_box(im,'r%d'%i,540,y,940,200,t,t0,E,c,cur)
        el(im,'r%d'%i,dot(40,c),860,y,t,t0+.1,E); el(im,'r%d'%i,T(['۱','۲','۳','۴','۵'][i],54,INK),860,y,t,t0+.15,E)
        s=TF(n,58,640); el(im,'r%d'%i,s,730-s.width/2,y-56,t,t0+.3,E)
        s1_=TF(d1,38,640,GR,False); el(im,'r%d'%i,s1_,730-s1_.width/2,y+8,t,t0+.5,E)
        s2_=TF(d2,38,640,GR,False); el(im,'r%d'%i,s2_,730-s2_.width/2,y+58,t,t0+.7,E)
    return im
def s4(t):
    S=SEG['s4']; E=SEG['s5']; im=bgt(t)
    types=((mailic,'Email Phishing','ارسال ایمیل جعلی',('ایمیلی شبیه پیام پشتیبانی،','همراه با لینک یا فایل مخرب'),CYA),
           (smsic,'SMS Phishing (Smishing)','ارسال پیامک جعلی',('مثل پیامک','«مسدود شدن حساب»'),ORA),
           (callic,'Voice Phishing (Vishing)','تماس تلفنی و فریب دادن',('«از بانک تماس می‌گیریم،','کد تأیید رو بگویید»'),MINT),
           (targetic,'Spear Phishing','حمله‌ی هدفمند به یک شخص مشخص',('مثلاً ایمیل جعلی از طرف دانشگاه،','برای یک دانشجوی همون دانشگاه'),PINK),
           (cloneic,'Clone Phishing','کپی یک پیام واقعی',('با جایگزین کردن لینک یا فایل','اون با نسخه‌ی مخرب'),VIO))
    el(im,'h',T('انواع فیشینگ',76,WHITE),540,400,t,S+.3,E)
    D=6.2; cur=int((t-(S+1.4))//D)
    for i in range(5):
        x=865-i*146; on=cur==i; done=cur>i
        el(im,'chip%d'%i,dot(30 if on else 22,types[i][4] if (on or done) else DIM),x,520,t,S+.6+i*.1,E)
    for i,(ic,en,fa,ex,c) in enumerate(types):
        t0=S+1.4+i*D; t1=t0+D if i<4 else E
        el(im,'k%d'%i,ic(),540,820,t,t0,t1,sc=1.1,pop=True)
        P(im,'k%d'%i,en,60 if len(en)>20 else 76,c,INK,540,1050,t,t0+.5,t1,lal=True,d='ltr')
        el(im,'k%d'%i,TF(fa,58,900),540,1190,t,t0+1.4,t1)
        el(im,'k%d'%i,TF(ex[0],42,900,GR,False),540,1300,t,t0+2.6,t1); el(im,'k%d'%i,TF(ex[1],42,900,GR,False),540,1360,t,t0+3.2,t1)
    return im
def s5(t):
    S=SEG['s5']; E=SEG['s6']; im=bgt(t)
    P(im,'h','چطور محافظت کنیم؟',72,MINT,INK,540,400,t,S+.3,E)
    D=6.1; scr=min(max(int((t-(S+.6))//D),0),2); a0=S+.6+scr*D; a1=a0+D if scr<2 else E
    tips=((('روی لینک‌های ناشناس کلیک نکن','',ORA,'link'),('آدرس سایت رو دقیق بررسی کن','',CYA,'url')),
          (('رمز و OTP رو به هیچ‌کس نده','',VIO,'otp'),('از طریق اپ یا سایت رسمی پیگیری کن','پیامی از طرف بانک یا سازمان داری؟',MINT,'official')),
          (('احراز هویت دومرحله‌ای رو فعال کن','',YEL,'2fa'),('به فوریت غیرعادی مشکوک باش','',RED,'urgent')))
    for k,(txt,sub,c,vis) in enumerate(tips[scr]):
        y=720+k*430; t0=a0+.2+k*1.6; g='tp%d%d'%(scr,k)
        el(im,g,box(940,380,44,PANEL,c,6),540,y,t,t0,a1,pop=True)
        el(im,g,TF(txt,56,880),540,y-110,t,t0+.2,a1)
        if sub: el(im,g,TF(sub,40,880,GR,False),540,y-48,t,t0+.3,a1)
        if vis=='link': el(im,g,box(560,86,43,BLUE),480,y+60,t,t0+.5,a1); el(im,g,T('bank-security-example.com',30,WHITE,False,'ltr'),480,y+60,t,t0+.5,a1); el(im,g,w2.i_stop(),840,y+60,t,t0+1.0,a1,sc=.6,pop=True)
        if vis=='url':
            el(im,g,box(380,86,43,(30,150,100)),300,y+80,t,t0+.5,a1); el(im,g,T('google.com',40,WHITE,False,'ltr'),300,y+80,t,t0+.5,a1)
            el(im,g,box(420,86,43,RED),740,y+80,t,t0+1.0,a1); el(im,g,T('gooogle.com',40,WHITE,False,'ltr'),740,y+80,t,t0+1.0,a1)
        if vis=='otp': el(im,g,box(380,96,48,MINT),400,y+70,t,t0+.5,a1); el(im,g,T('OTP: ۴۸۲۹۱۷',46,INK),400,y+70,t,t0+.5,a1); el(im,g,w2.i_stop(),780,y+70,t,t0+1.0,a1,sc=.6,pop=True)
        if vis=='official': el(im,g,box(700,96,48,(30,150,100)),540,y+70,t,t0+.5,a1); el(im,g,T('اپلیکیشن یا سایت رسمی بانک',44,WHITE),540,y+70,t,t0+.5,a1)
        if vis=='2fa': el(im,g,tog_green(),680,y+70,t,t0+.5,a1,sc=.55,pop=True); el(im,g,T('روشن',54,MINT),360,y+70,t,t0+.6,a1)
        if vis=='urgent': el(im,g,box(760,96,48,RED),540,y+70,t,t0+.5,a1); el(im,g,T('«فقط ۵ دقیقه فرصت داری!»',44,WHITE),540,y+70,t,t0+.5,a1)
    return im
def s6(t):
    S=SEG['s6']; E=SEG['logo']; im=bgt(t)
    P(im,'t','Social Engineering',76,PINK,INK,540,420,t,S+.3,E,wd=760,lal=True,d='ltr')
    el(im,'d1',T('یعنی سوءاستفاده از اعتماد،',54,WHITE),540,570,t,S+1.3,E); el(im,'d2',T('ترس، طمع و عجله‌ی آدم‌ها',54,WHITE),540,650,t,S+1.9,E)
    el(im,'c1',box(940,200,44,PANEL,ORA,6),540,880,t,S+3.6,E,pop=True); el(im,'c1',T('هک فنی',52,ORA),740,830,t,S+3.8,E); el(im,'c1',T('مهاجم دنبال آسیب‌پذیری نرم‌افزاره',46,WHITE),540,910,t,S+4.2,E)
    el(im,'c2',box(940,200,44,PANEL,PINK,6),540,1120,t,S+6.4,E,pop=True); el(im,'c2',T('فیشینگ',52,PINK),740,1070,t,S+6.6,E); el(im,'c2',T('کاری می‌کنه خودت رمزتو تحویل بدی',46,WHITE),540,1150,t,S+7.0,E)
    el(im,'k1',T('کامپیوتر رو هک نمی‌کنن،',84,WHITE),540,1390,t,S+9.6,E); el(im,'k2',T('انسان رو هک می‌کنن!',88,RED),540,1500,t,S+10.8,E)
    P(im,'sh','اگه خوشت اومد، با دوستات به اشتراک بذار',46,YEL,INK,540,1650,t,S+13.5,E,wd=960)
    return im
def logo(t):
    return L.end_page(t,SEG['logo'])
def scene(t):
    BOXES.clear()
    for k,f in (('logo',logo),('s6',s6),('s5',s5),('s4',s4),('s3',s3),('s2b',s2b),('s2',s2),('s1',s1)):
        if t>=SEG[k]: return f(t)
    return s0(t)
def scene_idx(t): return sum(1 for c in CUTS if t>=c)
def frame(real_t):
    t=real_t/WARP
    im=scene(t)
    if t<SEG['logo']:
        if t>=SEG['s1']: L.header(im,THEME,'قسمت دوم')
        L.footer(im,THEME)
    L.cut_flash(im,THEME,t,CUTS,SEG['logo'])
    return im.convert('RGB')
def _cover_visual(im):
    paste(im,phoneframe().resize((300,520)),540,1470,1,1)
    paste(im,box(250,60,30,RED),540,1340); paste(im,T('کاربر گرامی...',32,WHITE),540,1340)
def cover():
    return L.cover(THEME,'قسمت دوم','فیشینگ','با یک کلیک روی لینک جعلی،','اطلاعاتت از دست می‌ره!',visual=_cover_visual)

# THEME = colors/background of THIS episode only. Typography/layout come from engine/layout.py.
THEME = L.Theme(bg=bgt, pill=YEL, topic=PINK, hook_hi=YEL, bar_fill=HEAD, bar_edge=LINE, flash=(130,120,255))
NAME = "ep02_phishing"
TITLE = "فیشینگ چیه؟ (قسمت دوم)"
SCENES = [("s0", s0), ("s1", s1), ("s2", s2), ("s2b", s2b), ("s3", s3), ("s4", s4), ("s5", s5), ("s6", s6), ("logo", logo)]
_starts = [0.0] + [SEG[k] for k in ("s1", "s2", "s2b", "s3", "s4", "s5", "s6", "logo")]
SCENE_BOUNDS = [(n, _starts[i], (_starts + [DUR])[i + 1]) for i, (n, _) in enumerate(SCENES)]
SILENT_FROM = SEG["logo"]            # logo page has no sound at all
TRANSITION_TIMES = CUTS[:-1]         # soft whoosh before every cut except the logo page

def manual_sounds():
    """(internal_time, effect) pairs for things that are not simple 'element appears' ticks.
    Effects are defined in engine/sound.py."""
    s1, s2, s2b, s3, s6 = (SEG[k] for k in ("s1", "s2", "s2b", "s3", "s6"))
    ev = [(s1 + 10.4, "thud"), (s2 + 15.4, "thud"), (s2 + 9.6, "click"), (s1 + 11.2, "sting"), (s6 + 10.8, "boom")]
    k = 0
    while s2b + 2.4 + k / .5 < s3 - 1:
        ev.append((s2b + 2.4 + k / .5, "flow")); k += 1
    return ev
