import math, sys
from functools import lru_cache
from PIL import Image
import mg, v3, v5
from mg import W,H,TXT,ACC,MUT,box,paste,label,background,back,clamp,io,out
from v3 import el,T,BOXES
U='/mnt/user-data/uploads/'
def fit(path,h=None,w=None):
    im=Image.open(path).convert('RGBA'); im=im.crop(im.getchannel('A').getbbox())
    k=h/im.height if h else w/im.width
    return im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
LOGO=fit(U+'IMG_20250418_000539_440.png',h=940)
ROBOT=fit(U+'IMG_20250418_000543_688.png',h=380)
P='ig/coleccion-logotipos-instagram/PNG/'
IGW=fit(P+'3.png',h=46); IGC=fit(P+'2.png',h=96)
@v5.icon
def person(d):
    d.ellipse((300,80,600,380),fill=TXT); d.rounded_rectangle((180,420,720,860),190,fill=ACC)

def delivery(im,o,spr_small,o0,o1,hold):
    """server card (bottom) -> along the left of the waiter -> the app card (top)"""
    if not o0<=o<hold: return
    u=clamp((o-o0)/(o1-o0)); e=io(u)
    x=250-85*math.sin(math.pi*e); y=1220+(668-1220)*e
    s=1-.18*math.sin(math.pi*e)
    a=clamp((hold-o)/.3)
    paste(im,spr_small,x,y,a,s)
    if u>=1:
        r=clamp((o-o1)/.5)
        if r<1: paste(im,box(int(170+150*r),int(150+90*r),60,(0,0,0,0),ACC,5),250,668,(1-r))

def flow(t):
    o=12.5+(t-21.5)/1.25; im=v3.scene(o)
    if 18.8<=o<20.0:
        u=back((o-18.8)/.6); paste(im,v5.plate(220,220),250,1220+50*(1-u),1,max(.1,u))
    delivery(im,o,v5.plate(220,220),20.0,21.3,22.6)
    if 24.4<=o<25.6: paste(im,v5.cross(110,110),250+v5.shake(o,24.4,.8,24),1220)
    delivery(im,o,v5.cross(110,110),25.6,26.8,28)
    return im

base=v5.scene
def scene(t):
    BOXES.clear()
    if 21.5<=t<41: return flow(t)
    if t>=53.5:
        im=Image.new('RGBA',(W,H),(255,255,255,255))
        el(im,'w1',T('تهیه‌شده توسط',52,(96,104,132),False),540,300,t,53.8)
        el(im,'logo',LOGO,540,875,t,54.2)
        el(im,'ig',IGC,540,1470,t,55.2)
        el(im,'name',label('cess_uk',54,(22,27,77),True,True),540,1590,t,55.4)
        return im
    if 48<=t:
        im=background(t)
        el(im,'e1',T('تو آشپزخونه نرو،',92),540,450,t,48.1,53.5)
        el(im,'e2',box(760,180,90,ACC,None,0),540,660,t,49.0,53.5); el(im,'e2',T('سفارش بده.',96,mg.BG),540,660,t,49.0,53.5)
        el(im,'ew',v5.waiter(360,360),270,1010,t,49.4,53.5)
        el(im,'you',person(280,280),810,950,t,49.7,53.5)
        e=io((t-50.3)/1.3)
        if t>49.9: paste(im,v5.plate(260,260),470+(810-470)*e,1070+110*e-70*math.sin(math.pi*e),clamp((t-49.9)/.3)*clamp((53.5-t)/.3))
        el(im,'e4',T('بفرست برای رفیق گشنه‌ت!',58),540,1400,t,51.0,53.5)
        return im
    im=base(t)
    if t<3.5:
        k=out((t-1.2)/.7)
        if k>0: paste(im,ROBOT,540,1430+80*(1-k)+8*math.sin(t*3),k*clamp((3.5-t)/.3))
    return im
v5.scene=scene

_frame=v5.frame
def frame(t):
    im=scene(t)
    if 3.5<=t<53.5:
        paste(im,box(620,96,48,(16,34,30,255),ACC,4),540,215); paste(im,T('به زبون آدمیزاد  |  API',44,ACC),540,215)
        paste(im,box(360,84,42,(16,34,30,255),mg.LINE,3),540,1590)
        paste(im,IGW,455,1590); paste(im,label('cess_uk',42,TXT,True,True),575,1590)
    for c in v5.CUTS:
        d=abs(t-c)
        if d<.25: im.alpha_composite(Image.new('RGBA',(W,H),mg.BG+(int(255*(1-d/.25)),)))
    return im.convert('RGB')
v5.frame=frame

if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[2].split(',')]
        sh=Image.new('RGB',(2172,642*((len(ts)+5)//6)),'gray')
        for i,t in enumerate(ts): sh.paste(frame(t).resize((360,640),Image.LANCZOS),((i%6)*362,(i//6)*642))
        sh.save('sheet6.png')
    else:
        import subprocess
        v5.audio('d.wav')
        # extra sounds: delivery arrivals
        import wave, numpy as np
        w=wave.open('d.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32000; w.close()
        def add(at,f,v):
            x=np.arange(int(44100*.5))/44100; s=v*np.sin(2*np.pi*f*x)*np.exp(-7*x)*np.minimum(1,x/.008); i=int(at*44100); a[i:i+len(s)]+=s
        fl=lambda o:21.5+(o-12.5)*1.25
        for at,f in ((fl(21.3),880),(fl(21.3)+.1,1320),(fl(26.8),140),(51.6,880),(51.7,1320),(54.2,660)): add(at,f,.2)
        a*=.85/np.abs(a).max()
        with wave.open('d.wav','wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100); w.writeframes((a*32000).astype(np.int16).tobytes())
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','d.wav',
          '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',
          '/mnt/user-data/outputs/cess-api-v6.mp4'],stdin=subprocess.PIPE)
        for i in range(58*30): p.stdin.write(frame(i/30).tobytes())
        p.stdin.close(); p.wait()
        frame(2.7).save('/mnt/user-data/outputs/cess-api-v6-cover.png')
