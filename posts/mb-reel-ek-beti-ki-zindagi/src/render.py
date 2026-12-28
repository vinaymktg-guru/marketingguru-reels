import sys,subprocess,math
from PIL import Image,ImageFilter
W=sys.argv[1]; SRC=sys.argv[2]; OUT=sys.argv[3]
FPS=30; OW,OH=1080,1920
src=Image.open(SRC).convert('RGB'); sw,sh=src.size
PH=4200; OFF=(PH-sh)//2
bg=src.resize((int(sw*PH/sh),PH)).crop((0,0,sw,PH)) if False else src.resize((sw,PH))
bg=bg.filter(ImageFilter.GaussianBlur(60)).point(lambda v:int(v*0.8))
canvas=bg.copy(); canvas.paste(src,(0,OFF))
ov=lambda n:Image.open(f'{W}/ov_{n}.png').convert('RGBA')
pill=ov('pill'); hook=ov('hook'); end=ov('end').convert('RGB')
S=[ov(f's{i}') for i in range(1,8)]
xs=[138,487,791,1112,1394,1659,1935]
WIDE=(sw/2,OFF+830,OW/sw)
FY=[1073,951,885,818,807,774,885]
cam=lambda x,z,fy:(x,OFF+fy-190/z,z)
# keyframes: (time, cam)
K=[(0,WIDE),(2.4,WIDE)]; text=[('hook',0.2,2.4)]
t=2.4
for i,x in enumerate(xs):
    z={0:2.4,1:2.2,6:1.75}.get(i,1.9)
    K.append((t+0.8,cam(x,z,FY[i]))); K.append((t+2.9,cam(x,z*1.04,FY[i])))
    text.append((i,t+0.9,t+2.85)); t+=2.9
K.append((t+1.0,WIDE)); K.append((t+1.6,WIDE)); TEND=t+1.6
ENDLEN=3.6; T=TEND+ENDLEN
ease=lambda u:u*u*(3-2*u)
def camat(tt):
    for (t0,c0),(t1,c1) in zip(K,K[1:]):
        if t0<=tt<=t1:
            u=ease((tt-t0)/(t1-t0)) if t1>t0 else 1
            # interpolate zoom in log space
            z=math.exp(math.log(c0[2])+(math.log(c1[2])-math.log(c0[2]))*u)
            return (c0[0]+(c1[0]-c0[0])*u, c0[1]+(c1[1]-c0[1])*u, z)
    return K[-1][1]
def alpha(tt,a,b,f=0.3):
    if tt<a or tt>b: return 0
    return min(1,(tt-a)/f,(b-tt)/f)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r',str(FPS),'-i','-',
 '-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','19','-profile:v','high','-level','4.1',
 '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
n=int(T*FPS)
for f in range(n):
    tt=f/FPS
    if tt<TEND:
        cx,cy,z=camat(tt); w,h=OW/z,OH/z
        cx=min(max(cx,w/2),sw-w/2) if w<sw else sw/2
        box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)
        fr=canvas.resize((OW,OH),Image.BICUBIC,box=box,reducing_gap=None)
        if z>1.2: fr=fr.filter(ImageFilter.UnsharpMask(2,60,2))
        fr=fr.convert('RGBA')
        for key,a,b in text:
            al=alpha(tt,a,b)
            if al<=0: continue
            im=hook if key=='hook' else S[key]
            if al<1:
                im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*al)))
            y=250 if key=='hook' else 210
            fr.alpha_composite(im,((OW-im.width)//2,y))
        fr.alpha_composite(pill,(OW-pill.width-24,30))
        fr=fr.convert('RGB')
        if tt>TEND-0.5:
            fr=Image.blend(fr,end,(tt-(TEND-0.5))/0.5)
    else: fr=end
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('T=',round(T,2),'frames',n)
