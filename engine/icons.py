import math, random
from functools import lru_cache
from PIL import Image
from engine import core as w
from engine.core import (W,H,T,box,dot,ring,sprite,paste,el,pill as _pill,out,io,back,clamp,lerp,grad,BOXES,IGW,IGC,LOGO,ROBOT,invite,apk,wifioff,contact,envelope,magnifier,petals)
INK=(14,18,52);WHITE=(255,255,255);BG1=(12,16,52);BG2=(32,12,74);GR=(170,176,214)
PINK=(255,92,150);ORA=(255,150,40);YEL=(255,214,70);CYA=(50,210,255);MINT=(64,224,160);VIO=(160,110,255);RED=(255,80,90)
CARD=(28,32,86);CARD2=(38,44,108)
def P(im,g,text,size,bg,fg,cx,cy,t,t0,t1=99,wd=None,pop=True,lal=True,d='rtl'):
    s=T(text,size,fg,lal,d); b=box(wd or s.width+90,int(size*1.7),int(size*.85),bg)
    el(im,g,b,cx,cy,t,t0,t1,pop=pop); el(im,g,s,cx,cy,t,t0,t1,pop=pop)
def TILE(im,g,cx,cy,t,t0,t1=99,w_=920,h_=190,c=CARD,edge=None):
    el(im,g,box(w_,h_,44,c,edge,5 if edge else 0),cx,cy,t,t0,t1,pop=True)
def ico(w_,h_):
    def deco(fn): return lru_cache(None)(lambda:sprite(w_,h_,fn))
    return deco
@ico(200,200)
def i_ring(p): p.e((4,4,196,196),PINK); p.e((40,70,120,150),None,WHITE,12); p.e((80,70,160,150),None,WHITE,12)
@ico(200,200)
def i_box(p): p.e((4,4,196,196),ORA); p.r((52,70,148,150),8,(255,230,190)); p.l([(52,100),(148,100)],INK,10); p.l([(100,70),(100,150)],INK,10)
@ico(200,200)
def i_gift(p): p.e((4,4,196,196),VIO); p.r((52,92,148,152),8,WHITE); p.r((44,70,156,98),8,WHITE); p.l([(100,70),(100,152)],VIO,14); p.e((72,42,100,72),None,WHITE,9); p.e((100,42,128,72),None,WHITE,9)
@ico(240,240)
def i_eye(p): p.e((4,4,236,236),PINK); p.e((40,80,200,160),WHITE); p.e((90,88,150,152),INK); p.e((110,100,128,118),WHITE)
@ico(240,240)
def i_trust(p): p.e((4,4,236,236),CYA); p.e((50,60,110,120),INK); p.r((40,120,120,190),30,INK); p.e((130,60,190,120),WHITE); p.r((120,120,200,190),30,WHITE)
@ico(240,240)
def i_clock(p): p.e((4,4,236,236),ORA); p.e((46,46,194,194),WHITE); p.l([(120,120),(120,70)],INK,12); p.l([(120,120),(158,140)],INK,12)
@ico(300,300)
def i_shop(p):
    p.e((4,4,296,296),MINT); p.r((70,130,230,225),8,WHITE); p.r((55,80,245,128),10,WHITE)
    for x in (80,130,180): p.r((x,92,x+30,128),6,MINT)
    p.r((125,165,175,225),6,MINT)
@ico(300,150)
def i_toggle_on(p): p.r((6,6,294,144),69,RED); p.e((156,18,282,132),WHITE)
@ico(300,150)
def i_toggle_off(p): p.r((6,6,294,144),69,(120,126,170)); p.e((18,18,144,132),WHITE)
@ico(260,260)
def i_server(p):
    p.e((4,4,256,256),VIO)
    for y in (60,110,160): p.r((62,y,198,y+38),10,WHITE); p.e((80,y+12,94,y+26),VIO); p.e((104,y+12,118,y+26),VIO)
@ico(260,260)
def i_phone(p): p.e((4,4,256,256),CYA); p.r((88,42,172,218),18,INK); p.r((98,60,162,190),6,WHITE); p.e((120,196,140,212),WHITE)
@ico(260,260)
def i_attacker(p): p.e((4,4,256,256),RED); p.r((88,42,172,218),18,INK); p.r((98,60,162,190),6,(255,210,214)); p.e((111,86,149,124),INK); p.r((105,126,155,170),14,INK)
@ico(240,240)
def i_stop(p): p.e((4,4,236,236),RED); p.l([(70,70),(170,170)],WHITE,26); p.l([(170,70),(70,170)],WHITE,26)
@ico(240,240)
def i_warn(p): p.e((4,4,236,236),YEL); p.p([(120,50),(196,180),(44,180)],INK); p.l([(120,95),(120,138)],YEL,14); p.e((113,150,127,164),YEL)
@ico(240,240)
def i_lock(p): p.e((4,4,236,236),VIO); p.r((62,110,178,190),18,WHITE); p.a((82,52,158,140),180,360,WHITE,16); p.e((110,138,130,158),VIO)
@ico(240,240)
def i_skull(p): p.e((4,4,236,236),RED); p.e((58,48,182,150),WHITE); p.r((86,140,154,190),12,WHITE); p.e((82,86,112,116),RED); p.e((128,86,158,116),RED)

@lru_cache(None)
def inv2():
    im=invite().copy(); d=T
    def tp(spr,cx,cy): im.paste(spr,(round(cx-spr.width/2),round(cy-spr.height/2)),spr)
    GOLDC=(180,50,95)
    tp(T('دعوت‌نامه‌ی ازدواج',88,GOLDC),440,420)
    tp(T('سارا',150,(23,28,77)),620,590); tp(T('علی',150,(23,28,77)),250,590)
    hp=sprite(120,110,lambda p:p.p([(60,100),(8,42),(18,12),(60,36),(102,12),(112,42)],PINK)); im.paste(hp,(440-60,540),hp)
    tp(T('حضور شما باعث افتخار ماست',50,(90,70,80),False),440,730)
    tp(T('جمعه ۲۵ آذر | ساعت ۱۹',58,(23,28,77)),440,820)
    tp(T('تالار گل‌های رز',50,(90,70,80),False),440,900)
    b=box(560,120,60,PINK); im.paste(b,(440-280,970),b); tp(T('مشاهده‌ی آدرس تالار',52,WHITE),440,1030)
    return im
def bgt(t):
    im=grad(BG1,BG2).copy()
    for i in range(0,W,120): paste(im,box(4,H,0,(255,255,255,14)),i+(t*8)%120,H/2)
    for k,(x,y,v,r,ph) in enumerate(w.PET[:22]): paste(im,dot(max(3,r//3),(160,170,255,70)),x,(y-v*.4*t)%H,.6)
    return im
STN=[('Trojan','تروجان',ORA,34,40),('Sideloading','نصب از بیرون',YEL,40,46),('Permissions','مجوزها',CYA,46,56),('OTP','کد یک‌بار مصرف',MINT,56,63),('C2','سرور فرمان‌دهنده',VIO,63,69),('Cash-out','خروج پول',RED,69,75)]
def minimap(im,t,cur):
    for i,(e,fa,c,a,b) in enumerate(STN):
        x=865-i*146; on=i==cur; done=i<cur
        el(im,'mm%d'%i,dot(34 if on else 26,c if (on or done) else (74,80,140)),x,345,t,34.05+i*.05); el(im,'mm%d'%i,T(['۱','۲','۳','۴','۵','۶'][i],46 if on else 36,INK if (on or done) else GR),x,345,t,34.1+i*.05)
        if i<5: paste(im,box(70,6,3,c if done else (74,80,140)),x-73,345,1)
def term(im,g,en,fa,col,t,t0,t1,y1=470,y2=610):
    P(im,g+'a',en,76,col,INK,540,y1,t,t0,t1,wd=max(520,len(en)*46+160),lal=True,d='ltr')
    el(im,g+'b',T(fa,118,WHITE),540,y2,t,t0+.25,t1)
def cap(im,g,s1,s2,t,t0,t1,y=1560,col=WHITE):
    el(im,g,box(940,210 if s2 else 140,40,(8,10,40,235),(90,98,170),3),540,y,t,t0,t1)
    el(im,g,T(s1,58,col),540,y-(38 if s2 else 0),t,t0+.1,t1)
    if s2: el(im,g,T(s2,50,GR),540,y+42,t,t0+.2,t1)

def scene(t):
    BOXES.clear(); im=bgt(t)
    if t<6:
        el(im,'s',T('به زبون آدمیزاد',128,WHITE),540,700,t,.1,6)
        P(im,'e','قسمت دوم',64,YEL,INK,540,880,t,.7,6)
        el(im,'h1',T('هک با کارت عروسی',138,WHITE),540,1150,t,1.6,6)
        el(im,'h2',T('پول حسابت چطور می‌ره؟',92,PINK),540,1330,t,2.3,6)
    elif t<15:
        for i,(ic,a,b,t0) in enumerate(((i_ring,'دعوت‌نامه‌ی عروسی','حضورت افتخار ماست',6.3),(i_box,'مرسوله‌ی شما در راهه','برای رهگیری کلیک کنید',7.3),(i_gift,'شما برنده شدید!','برای دریافت جایزه وارد شوید',8.3))):
            y=470+i*215
            el(im,'n%d'%i,box(940,190,44,CARD,(90,98,170),3),540,y,t,t0,pop=True)
            el(im,'n%d'%i,ic(),830,y,t,t0+.1,sc=.8)
            el(im,'n%d'%i,T(a,56,WHITE),470,y-30,t,t0+.15); el(im,'n%d'%i,T(b,40,GR,False),470,y+38,t,t0+.2)
        el(im,'lbl',T('هر سه یه طعمه‌ان',104,YEL),540,1210,t,10.0)
        term(im,'t1','Social Engineering','مهندسی اجتماعی',PINK,t,11.0,15,y1=1360,y2=1500)
        el(im,'d1',T('هک کردنِ آدم، نه سیستم',60,WHITE),540,1620,t,11.9,15)
    elif t<27:
        term(im,'t2','Phishing','فیشینگ',CYA,t,15.1,27,y1=420,y2=560)
        el(im,'d2',T('پیام جعلی برای شکار اعتماد تو',58,WHITE),540,690,t,15.9,27)
        el(im,'d3',T('نسخه‌ی پیامکی: SMiShing',46,GR,False),540,780,t,16.8,27)
        paste(im,inv2().resize((460,627)),540,1180,clamp((t-17.5)/.4),1)
        for (txt,ic,x,y,col,t0,ax) in (('کنجکاوی',i_eye,830,960,PINK,19.0,690),('اعتماد',i_trust,250,1180,CYA,21.0,390),('عجله',i_clock,830,1400,ORA,23.0,690)):
            el(im,'c'+txt,ic(),x,y,t,t0,27,sc=.9,pop=True)
            P(im,'c'+txt,txt,64,col,INK,x,y+150 if x>500 else y+150,t,t0+.2,27)
        el(im,'q',T('این سه تا دکمه‌ی روانی تو رو فشار می‌ده',48,WHITE),540,1650,t,24.5,27)
    elif t<75:
        if t<34:
            el(im,'ov',T('مسیر حمله، ۶ قدم',112,WHITE),540,420,t,27.1,34)
            el(im,'ov2',T('هر قدم، در رو برای قدم بعدی باز می‌کنه',46,GR,False),540,520,t,27.5,34)
            for i,(e,fa,c,a0,b0) in enumerate(STN):
                y=660+i*150; t0=28.0+i*.7
                el(im,'o%d'%i,box(940,126,38,CARD,c,4),540,y,t,t0,34,pop=True)
                el(im,'o%d'%i,dot(44,c),860,y,t,t0+.1,34); el(im,'o%d'%i,T(['۱','۲','۳','۴','۵','۶'][i],60,INK),860,y,t,t0+.15,34)
                s_=T(fa,60,WHITE); el(im,'o%d'%i,s_,740-s_.width/2,y,t,t0+.2,34)
                s2=T(e,42,c,True,'ltr'); el(im,'o%d'%i,s2,190,y,t,t0+.25,34)
                if i<5: el(im,None,sprite(40,36,lambda p:p.p([(4,4),(36,4),(20,32)],(120,128,200))),540,y+82,t,t0+.4,34)
        else:
            cur=[i for i,s_ in enumerate(STN) if s_[3]<=t<s_[4]][0]; e,fa,c,a,b=STN[cur]
            minimap(im,t,cur)
            term(im,'t3',e,fa,c,t,a+.1,b)
            def cap2(s1,s2,t0): cap(im,'cp',s1,s2,t,t0,b,y=1530)
            if cur==0:
                k=clamp((t-a-2.4)/.5)
                if k<1: paste(im,inv2().resize((440,600)),540,1020,1,max(.02,1-k))
                if k>0:
                    el(im,None,box(440,600,40,RED),540,1020,t,a+2.3,b); el(im,None,i_skull(),540,930,t,a+2.4,b,pop=True); el(im,None,T('APK',110,WHITE,True,'ltr'),540,1120,t,a+2.6,b)
                cap2('ظاهرش کارت دعوته،','داخلش برنامه‌ی مخرب',a+3.0)
            elif cur==1:
                el(im,'sh',i_shop(),800,870,t,a+.6,b,sc=.7,pop=True); el(im,'sh',T('فروشگاه رسمی',64,WHITE),380,845,t,a+.8,b)
                el(im,'sh2',T('بررسی امنیتی دارد',44,GR,False),380,935,t,a+1.0,b)
                el(im,'tg',(i_toggle_on() if t>a+3.0 else i_toggle_off()),800,1170,t,a+1.4,b,sc=.7,pop=True)
                el(im,'tg',T('فایل مستقیم',64,WHITE),380,1140,t,a+1.5,b); el(im,'tg2',T('منبع ناشناس: روشن',44,YEL,False),380,1235,t,a+1.6,b)
                cap2('برای نصبش باید قفل فروشگاه رو دور بزنه','پس ازت می‌خواد گزینه رو روشن کنی',a+2.4)
            elif cur==2:
                el(im,'ph0',T('حالا از تو اجازه می‌گیره',64,WHITE),540,740,t,a+.5,b)
                items=(('پیامک','می‌خونه: کد بانک',CYA),('دسترسی‌پذیری','می‌بینه: صفحه، می‌زنه: کلیک',VIO),('نمایش روی برنامه‌ها','می‌ذاره: صفحه‌ی جعلی',ORA),('مخاطبین','می‌فرسته: برای بقیه',PINK))
                for i,(n,d_,cc) in enumerate(items):
                    y=900+i*190; t0=a+1.3+i*1.8
                    TILE(im,'p%d'%i,540,y,t,t0,b,h_=165,edge=cc)
                    el(im,'p%d'%i,dot(32,cc),850,y,t,t0+.1,b)
                    s_=T(n,56,WHITE); el(im,'p%d'%i,s_,740-s_.width/2,y-30,t,t0+.15,b)
                    s2=T(d_,40,GR,False); el(im,'p%d'%i,s2,740-s2.width/2,y+32,t,t0+.25,b)
            elif cur==3:
                el(im,'sms',box(760,300,44,WHITE),540,830,t,a+.5,b,pop=True)
                el(im,'sms',T('پیامک بانک',50,(90,98,150),False),540,745,t,a+.6,b)
                el(im,'sms',T('رمز: ۴۸۲۹۱۷',96,INK),540,850,t,a+.7,b)
                el(im,'sms',T('به کسی نگو!',44,RED,False),540,945,t,a+.8,b)
                u=clamp((t-a-2.2)/1.3)
                el(im,'atk',i_attacker(),540,1230,t,a+1.0,b,sc=.8,pop=True); el(im,'atk',T('مهاجم',44,WHITE),540,1360,t,a+1.1,b)
                if 0<u<1: P(im,None,'۴۸۲۹۱۷',50,MINT,INK,540,lerp(960,1190,io(u)),t,a+1.9,a+3.6,wd=280)
                cap2('با اجازه‌ی پیامک، کد بانک رو می‌خونه','و بی‌صدا برای مهاجم می‌فرسته',a+3.0)
            elif cur==4:
                el(im,'ph',i_phone(),540,800,t,a+.5,b,sc=.85,pop=True); el(im,'sv',i_server(),540,1250,t,a+.7,b,sc=.85,pop=True)
                el(im,'phl',T('گوشی تو',42,WHITE),240,800,t,a+.6,b); el(im,'svl',T('سرور مهاجم',42,WHITE),240,1250,t,a+.8,b)
                for k,(lab,col,dirn) in enumerate((('اطلاعات',RED,1),('دستور',VIO,-1))):
                    u=((t-a-1.3)*.7+k*.5)%1
                    if t>a+1.3:
                        y=lerp(920,1130,u) if dirn>0 else lerp(1130,920,u); x=440 if dirn>0 else 640
                        al=min(1,u*6,(1-u)*6)*clamp((b-t)/.3); paste(im,box(200,66,33,col),x,y,al); paste(im,T(lab,40,INK if col!=RED else WHITE),x,y,al)
                cap2('گوشی آلوده با مهاجم در ارتباطه:','اطلاعات می‌ره، دستور میاد',a+1.8)
            else:
                el(im,'bal',box(900,240,44,WHITE),540,830,t,a+.4,b,pop=True); el(im,'bal',T('موجودی',54,INK),780,770,t,a+.5,b)
                left=1-io((t-a-.9)/1.8); pw=max(60,int(800*left))
                paste(im,box(800,64,32,(225,225,235)),540,890,clamp((t-a-.5)/.3)*clamp((b-t)/.3)); paste(im,box(pw,64,32,RED),940-pw/2-100,890,clamp((t-a-.5)/.3)*clamp((b-t)/.3))
                if t>a+2.6:
                    for i in range(3):
                        u=clamp((t-a-2.6-i*.25)/.8); paste(im,envelope(),lerp(540,[250,540,830][i],io(u)),lerp(1050,1300,io(u)),(1-.3*u)*clamp((b-t)/.3),.7)
                cap2('مهاجم کد و حساب رو داره، پول می‌ره','و پیام به مخاطبین تو هم می‌ره',a+2.4)
            if cur<5:
                nxt=STN[cur+1]
                P(im,'nx','بعدش: '+nxt[1],48,nxt[2],INK,540,1705,t,b-1.6,b,wd=720)
    else:
        return tail(t-15)
    return im

def tail(t):
    BOXES.clear(); im=bgt(t)
    if t<70:
        if t<65:
            el(im,'dh',T('چطور نیفتیم؟',112,MINT),540,420,t,60.1,65)
            for i,(ic,a1,a2) in enumerate(((i_stop,'فایل نصبی نصب نکن','حتی از آشنا'),(i_warn,'مجوز بی‌ربط؟ نه!','کارت دعوت پیامک نمی‌خواد'),(i_lock,'رمز یک‌بار مصرف','هیچ‌وقت به کسی نده'))):
                y=720+i*260; t0=60.8+i*1.2
                el(im,'d%d'%i,box(940,220,44,CARD,MINT,5),540,y,t,t0,65,pop=True)
                el(im,'d%d'%i,ic(),820,y,t,t0+.1,65,sc=.75)
                el(im,'d%d'%i,T(a1,64,WHITE),420,y-30,t,t0+.15,65); el(im,'d%d'%i,T(a2,44,GR,False),420,y+42,t,t0+.2,65)
        else:
            P(im,'sp','ویژه‌ی دانشجوها',72,VIO,INK,540,420,t,65.1,70)
            el(im,'sph',T('قبل از نصب، سه چک سریع',60,WHITE),540,570,t,65.5,70)
            for i,(a1,a2,col) in enumerate((('Hash فایل رو بگیر','sha256',CYA),('تو VirusTotal بسنج','چندین موتور آنتی‌ویروس',MINT),('مجوزها رو بخون','Manifest',ORA))):
                y=800+i*270; t0=66.0+i*1.1
                el(im,'k%d'%i,box(940,220,44,CARD,col,5),540,y,t,t0,70,pop=True)
                el(im,'k%d'%i,dot(46,col),850,y,t,t0+.1,70); el(im,'k%d'%i,T(str(i+1),64,INK,True,'ltr'),850,y,t,t0+.15,70)
                el(im,'k%d'%i,T(a1,58,WHITE,True,'ltr' if i==0 and False else 'rtl'),440,y-30,t,t0+.2,70); el(im,'k%d'%i,T(a2,42,GR,False,'ltr'),440,y+42,t,t0+.3,70)
                if i<2: el(im,None,box(8,60,4,(120,128,200)),540,y+138,t,t0+.5,70)
    elif t<77:
        el(im,'ch',T('چارت اصطلاح‌ها',100,WHITE),540,420,t,70.1,77)
        rows=(('Social Engineering','هک کردن آدم',PINK),('Phishing','پیام جعلی شکارچی',CYA),('Trojan','برنامه‌ی ماسک‌دار',ORA),('Permissions','اجازه‌های برنامه',YEL),('OTP','کد یک‌بار مصرف',MINT),('C2','سرور فرمان‌دهنده',VIO))
        for i,(en,fa,c) in enumerate(rows):
            y=620+i*165; t0=70.5+i*.7
            el(im,'r%d'%i,box(940,140,36,CARD),540,y,t,t0,77,pop=True); el(im,'r%d'%i,box(16,140,8,c),95,y,t,t0,77)
            s=T(en,46,c,True,'ltr'); el(im,'r%d'%i,s,975-s.width/2,y,t,t0+.1,77)
            s2=T(fa,46,WHITE,False); el(im,'r%d'%i,s2,300,y,t,t0+.15,77)
        P(im,'share','اگه خوشت اومد، با دوستات به اشتراک بذار',50,YEL,INK,540,1640,t,75.0,77,wd=960)
    else:
        im=Image.new('RGBA',(W,H),(255,255,255,255))
        el(im,'by',T('تهیه‌شده توسط',56,(96,104,132),False),540,300,t,77.1)
        el(im,'lg',LOGO,540,875,t,77.3)
        el(im,'ig',IGC,540,1470,t,77.8); el(im,'nm',T('cess_uk',60,(23,28,77),False,'ltr'),540,1590,t,77.9)
        el(im,'rb',ROBOT.resize((int(ROBOT.width*.8),int(ROBOT.height*.8))),880,1560,t,78.2,sc=.9)
    return im
CUTS=(6,15,27,34,40,46,56,63,69,75,80,85,92)
def frame(t):
    im=scene(t)
    if t<92:
        if t>=6:
            paste(im,box(560,86,43,(8,10,40,235),(90,98,170),3),540,215); paste(im,T('به زبون آدمیزاد | قسمت دوم',40,WHITE),540,215)
        paste(im,box(330,82,41,(8,10,40,235),(90,98,170),3),540,1810); paste(im,IGW,455,1810); paste(im,T('cess_uk',42,WHITE,False,'ltr'),572,1810)
    for c in CUTS:
        u=(t-c)/.26
        if -.5<u<1:
            a=1-abs(u) if u>=0 else 1+u/.5
            im.alpha_composite(Image.new('RGBA',(W,H),((255,255,255) if c in (92,) else (130,120,255))+(int(150*clamp(a)),)))
    return im.convert('RGB')
def cover():
    im=grad(BG1,BG2).copy()
    paste(im,box(760,110,55,YEL),540,250); paste(im,T('به زبون آدمیزاد | قسمت دوم',58,INK),540,250)
    paste(im,T('هک با',200,WHITE),540,700); paste(im,T('کارت عروسی',200,PINK),540,930)
    paste(im,inv2().resize((460,627)),540,1330,1,1)
    paste(im,box(900,120,60,CARD,(90,98,170),3),540,1700); paste(im,T('پول حسابت چطور می‌ره؟',64,WHITE),540,1700)
    return im.convert('RGB')
def check():
    bad={}
    for n in range(int(95*10)):
        t=n/10; frame(t); k=[x for x in BOXES]
        for i,a in enumerate(k):
            x=BOXES[a]
            if x[0]<-2 or x[2]>W+2: bad.setdefault((a,'offscreen'),t)
            for b in k[i+1:]:
                y=BOXES[b]
                ow=min(x[2],y[2])-max(x[0],y[0]); oh=min(x[3],y[3])-max(x[1],y[1])
                if ow>3 and oh>3: bad.setdefault((a,b),(t,int(ow),int(oh)))
    print(bad or 'none')
if __name__=='__main__':
    import sys
    if sys.argv[1]=='check': check()
    else:
        ts=[float(x) for x in sys.argv[2].split(',')]
        sh=Image.new('RGB',(2172,642*((len(ts)+5)//6)),'black')
        for i,t in enumerate(ts): sh.paste(frame(t).resize((360,640),Image.LANCZOS),((i%6)*362,(i//6)*642))
        sh.save('w2s.png')
