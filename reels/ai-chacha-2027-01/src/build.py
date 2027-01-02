import sys,json,io,base64,subprocess,wave,os,numpy as np
from multiprocessing import Pool
from PIL import Image
from playwright.sync_api import sync_playwright
from eps import EPS
SR=48000;META=json.load(open('v/meta.json'))
src=open('audio.py').read();i0=src.index('def tt(d)');i1=src.index('# playful');exec("rng=np.random.default_rng(3)\n"+src[i0:i1])
def slide(a=900,b=250,d=.6): t=tt(d);f=a+(b-a)*t/d;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**.5
LOGO=None
def logo():
    im=Image.open('logo.png').convert('RGB').resize((340,340));b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
def ld(k,s=1.0):
    x=np.fromfile(f'v/{k}.f32','<f4')
    if s!=1: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={s}','-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True).stdout,'<f4').copy()
    # level match
    r=np.sqrt(np.mean(x[np.abs(x)>.03]**2));x=x*(.17/r);return np.tanh(x*1.15)/1.0
def prep(e):
    n,hk,bg,r,setup,taunt,man,cta,wr,rt,title,capn,com=e
    t=.15;L=[];V=[]
    for j,(s,x) in enumerate(setup):
        v=ld(f'{n}_{j}');L.append(dict(s=s,x=x,k='S',a=t,b=t+len(v)/SR));V.append((t,v));t+=len(v)/SR+.16
    frz=t-.16+.18;ci=frz+.75;A=1.1
    T=ci+.4;v=ld(f'{n}_T',A);V.append((T,v));Tb=T+len(v)/SR;sp=T+META[f'{n}_T']['sp']/A;L.append(dict(s='A',k='A',a=T,b=Tb))
    ge=max(Tb+.45,sp+2.0);M=ge+.1;v=ld(f'{n}_M',A);V.append((M,v));Mb=M+len(v)/SR;L.append(dict(s='A',k='A',a=M,b=Mb))
    X=Mb+.3;v=ld(f'{n}_X',A);V.append((X,v));Xb=X+len(v)/SR;L.append(dict(s='A',k='A',a=X,b=Xb));end=Xb+1.0
    mix=np.zeros(int(SR*end)+10);voice=mix.copy()
    for (tt0,v),l in zip(V,L):
        a=int(tt0*SR);voice[a:a+len(v)]+=v
        q=[float(np.sqrt(np.mean(v[int(f/30*SR):int((f+1)/30*SR)]**2)+1e-9)) for f in range(int(len(v)/SR*30))]
        m=np.percentile(q,92);l['e']=[round(min(1,z/m),2) for z in q]
    def add(t,x,g=1):
        a=int(t*SR);x=x[:max(0,len(mix)-a)];mix[a:a+len(x)]+=x*g
    root=[196,220,174.6,207.7,233.1][n%5];sc=[[0,4,7,9,12,9,7,4],[0,3,7,10,12,10,7,3],[0,5,7,12,9,7,5,2],[0,7,4,7,12,7,9,7]][n%4]
    def bed(a,b,g,bpm):
        s=60/bpm/2;k=0;t=a
        while t<b-.05:
            add(t,dha() if k%4==0 else na(),g*(1 if k%4==0 else .45))
            if k%2==0:
                f=root*2**(sc[(k//2)%8]/12);p=tt(.3);add(t,(np.sin(2*np.pi*f*p)+.3*np.sin(4*np.pi*f*p))*np.exp(-p*11),g*.6)
            k+=1;t+=s
    bed(0,frz-.1,.09,120+(n*7)%30);bed(T,sp-.05,.08,126);bed(M,Mb+.2,.08,120);bed(X-.05,end-.2,.12,138)
    for l in L[:len(setup)]: add(l['a'],pop(420),.16)
    add(frz,thud(),.6)
    for c in np.arange(frz+.22,frz+.7,.055): p=tt(.03);add(c,np.sin(2*np.pi*4300*p)*np.sin(np.pi*p/.03),.06)
    add(ci,whoosh(.4),.3);add(ci+.2,boing(),.26)
    add(sp-.05,whoosh(.35),.3);add(sp+.45,[slide(),boing(),slide(300,900),thud()][n%4],[.14,.25,.13,.4][n%4])
    d=Mb-M;add(M+d*.38,thud(),.28);add(M+d*.45,bell(1046),.18);add(M+d*.45+.12,bell(1318),.18)
    add(X-.1,whoosh(),.22);add(X+.95,pop(600),.25)
    duck=np.convolve(np.abs(voice),np.ones(4800)/4800,'same');mix*=1-.4*np.clip(duck*8,0,1)
    y=voice*1.9+mix;y=np.tanh(y*1.1);y[-9600:]*=np.linspace(1,0,9600)
    w=wave.open(f'b/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y/np.abs(y).max()*.9*32767).astype('<i2').tobytes());w.close()
    t1,t2=taunt.split('|')
    E=dict(n=n,hook=hk,bg=bg,r=r,L=L,frz=frz,ci=ci,T=T,Tb=Tb,sp=sp,ge=ge,M=M,Mb=Mb,X=X,Xb=Xb,end=end,t1=t1,t2=t2,m=man,c=cta,wrong=wr,right=rt)
    json.dump(E,open(f'b/{n}.json','w'),ensure_ascii=False)
    open(f'b/{n}.html','w').write(open('base.js.html').read().replace('__EP__',json.dumps(E,ensure_ascii=False)).replace('__LOGO__',logo())+open('month.js').read()+'</script>')
    return E
def pg(p,n):
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',n,e));g.goto(f'file:///home/claude/reel/b/{n}.html');g.evaluate("document.fonts.load('700 40px P')");return br,g
def prev(e):
    E=prep(e);n=E['n'];S=[l for l in E['L'] if l['k']=='S']
    ts=[S[0]['a']+.7,S[min(1,len(S)-1)]['b']-.05,S[-1]['b']-.02,E['frz']+.5,E['sp']-.1,min(E['sp']+1.7,E['ge']-.05),E['Mb'],E['end']-.1]
    with sync_playwright() as p:
        br,g=pg(p,n);W=Image.new('RGB',(270*8,480))
        for i,t in enumerate(ts):
            try:g.evaluate(f'draw({t})')
            except Exception as x:print('ERR',n,round(t,1),str(x)[:200]);continue
            W.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((270,480)),(270*i,0))
        br.close()
    W.save(f'b/{n}.png');return n,round(E['end'],1)
def rend(e):
    n=e[0];E=json.load(open(f'b/{n}.json'));N=int(E['end']*30)
    with sync_playwright() as p:
        br,g=pg(p,n);tmp=f'b/{n}.tmp.mp4'
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',f'b/{n}.wav','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for k in range(N): g.evaluate(f'draw({k/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;br.close();os.rename(tmp,f'out/ai-chacha-ep{n:02d}.mp4')
    return n
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[2:]];es=[e for e in EPS if not ids or e[0] in ids]
    with Pool(3) as P:
        for r in P.imap_unordered(prev if sys.argv[1]=='p' else rend,es): print(r,flush=True)
    if sys.argv[1]=='p':
        for b in range(0,len(es),5):
            c=es[b:b+5];W=Image.new('RGB',(2160,480*len(c)));[W.paste(Image.open(f'b/{e[0]}.png'),(0,480*i)) for i,e in enumerate(c)];W.save(f'sheet{b//5}.png')
