import json,subprocess,sys
from PIL import Image
W=sys.argv[1]; OUT=sys.argv[2]; SRC='/root/.claude/uploads/9348064c-239b-58d6-a512-09ff70af914e/03a13c01-Snapchat-895366975.mp4'
P=json.load(open(f'{W}/plan.json')); CH=json.load(open(f'{W}/chunks.json'))
segs=P['segs']; FPS=30; WW,HH=1080,1920
def out_t(t):
    o=0
    for a,b in segs:
        if t<a: return o
        if t<=b: return o+t-a
        o+=b-a
    return o
T=sum(b-a for a,b in segs); END=2.6
ov=lambda n:Image.open(f'{W}/ov_{n}.png').convert('RGBA')
header=ov('header')
src_marks=[7.8,13.4,16.6,24.4,27.8,33.3]
tl=[('hook',0,out_t(7.8)-0.05)]+[(n,out_t(a)-0.05,(out_t(b)-0.05 if b else T)) for n,a,b in zip(['c1','c2','c3','c4','share','doc'],src_marks,src_marks[1:]+[None])]
OVS={n:ov(n) for n,_,_ in tl}
capimg={}
def cap(ci,k):
    key=(ci,k)
    if key not in capimg: capimg[key]=ov(f'cap_{ci}_{k}')
    return capimg[key]
# caption schedule
cs=[]
for ci,c in enumerate(CH):
    nxt=CH[ci+1]['ts'][0] if ci+1<len(CH) else T
    cs.append((ci,c['ts'][0],nxt,c['ts']))
def zoom(fr,z,cy=0.3):
    if z==1: return fr
    cw,ch=WW/z,HH/z; x=(WW-cw)/2; y=cy*HH-ch*cy
    return fr.transform((WW,HH),Image.EXTENT,(x,y,x+cw,y+ch),Image.BICUBIC)
def pop(img,o,cx,cy,t):
    a=min(1,max(0,t/0.2)); sc=0.85+0.15*(1-(1-a)**3)
    oo=o.resize((max(1,int(o.width*sc)),max(1,int(o.height*sc))),Image.LANCZOS) if sc<1 else o
    if a<1: oo=oo.copy(); oo.putalpha(oo.getchannel('A').point(lambda v:int(v*a)))
    img.alpha_composite(oo,(int(cx-oo.width/2),int(cy-oo.height/2)))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{WW}x{HH}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'{W}/video_only.mp4'],stdin=subprocess.PIPE)
o0=0; frame=0
for si,(a,b) in enumerate(segs):
    o1=o0+(b-a); n=round(o1*FPS)-frame
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a),'-i',SRC,'-t',str(b-a+0.2),'-vf',f'fps=30,scale={WW}:{HH}:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.05:saturation=1.1:brightness=0.012','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None; z=1.0 if si%2==0 else 1.12
    for i in range(n):
        buf=p.stdout.read(WW*HH*3)
        if len(buf)==WW*HH*3: last=Image.frombytes('RGB',(WW,HH),buf)
        t=frame/FPS
        img=zoom(last,z).convert('RGBA')
        img.alpha_composite(header,(0,50))
        for nme,s,e in tl:
            if s<=t<e: pop(img,OVS[nme],WW/2,345,t-s)
        for ci,s,e,ts in cs:
            if s<=t<e:
                k=max(j for j,x in enumerate(ts) if x<=t+1e-6) if t>=ts[0] else 0
                pop(img,cap(ci,k),WW/2,1330,(t-s)+0.1)
        ff.stdin.write(img.convert('RGB').tobytes()); frame+=1
    p.stdout.close(); p.wait(); o0=o1
endc=ov('end').convert('RGB'); lastf=img.convert('RGB')
for i in range(round(END*FPS)):
    a=min(1,i/9); ff.stdin.write(Image.blend(lastf,endc,a).tobytes()); frame+=1
ff.stdin.close(); ff.wait()
# audio
parts=[];fl=''
for i,(a,b) in enumerate(segs):
    d=b-a; fl+=f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[a{i}];'
fl+=''.join(f'[a{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=0:a=1,highpass=f=80,afftdn=nf=-25,loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur={END}[aout]'
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-i',f'{W}/video_only.mp4','-filter_complex',fl,'-map','1:v','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',OUT],check=True)
print('frames',frame,frame/FPS)
