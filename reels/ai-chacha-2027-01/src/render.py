import sys,base64,json,subprocess,io
from multiprocessing import Pool
from PIL import Image
from playwright.sync_api import sync_playwright
im=Image.open('logo.png').convert('RGB');s=min(im.size);im=im.crop(((im.width-s)//2,(im.height-s)//2,(im.width+s)//2,(im.height+s)//2)).resize((340,340));b=io.BytesIO();im.save(b,'PNG')
H=open('page.html').read().replace('__ENV__',open('env.json').read()).replace('__LOGO__','data:image/png;base64,'+base64.b64encode(b.getvalue()).decode())
open('built.html','w').write(H)
def pg(p):
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/reel/built.html');g.evaluate("document.fonts.load('700 40px P')");return br,g
def seg(a):
    k,f0,f1=a
    with sync_playwright() as p:
        br,g=pg(p);e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30',f'seg{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(f0,f1): g.evaluate(f'draw({f/30})');e.stdin.write(g.screenshot(type='jpeg',quality=92))
        e.stdin.close();assert e.wait()==0;br.close()
if sys.argv[1]=='t':
    with sync_playwright() as p:
        br,g=pg(p);ims=[]
        for t in map(float,sys.argv[2:]): g.evaluate(f'draw({t})');ims.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB').resize((432,768)))
        W=Image.new('RGB',(432*4,768*((len(ims)+3)//4)));[W.paste(i,(432*(n%4),768*(n//4))) for n,i in enumerate(ims)];W.save('test.png')
else:
    N=765;B=[0,90,180,270,360,450,540,630,N]
    with Pool(4) as P: P.map(seg,[(i,B[i],B[i+1]) for i in range(8)],chunksize=1)
    open('l.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(8)))
    subprocess.run('ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "AI-Chacha-EP1-Mehenga.mp4"',shell=True,check=True)
