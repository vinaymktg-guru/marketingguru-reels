import subprocess,numpy as np,json,wave
SR=48000;DUR=25.5
T={1:(0.1,1.35),2:(2.55,1.0),3:(5.95,1.1),4:(10.8,1.12),5:(16.4,1.12),6:(21.85,1.1)}
mix=np.zeros(int(SR*DUR));voice=np.zeros_like(mix);env={}
def load(i,s):
    b=subprocess.run(['ffmpeg','-v','error','-i',f'a/{i}.wav','-af',f'atempo={s}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).copy()
info={}
for i,(t,s) in T.items():
    x=load(i,s)
    if i==1: n=int((2.6-t)*SR); x=x[:n]; x[-2400:]*=np.linspace(1,0,len(x[-2400:]))
    a=int(t*SR); voice[a:a+len(x)]+=x; info[i]=[t,t+len(x)/SR]
    e=[float(np.sqrt(np.mean(voice[int(f/30*SR):int((f+1)/30*SR)]**2))) for f in range(int(t*30),min(int(DUR*30),int((t+len(x)/SR)*30)+1))]
    m=np.percentile(e,92); env[i]={'f':int(t*30),'v':[round(min(1,v/m),2) for v in e]}
rng=np.random.default_rng(3)
def add(t,x,g=1):
    a=int(t*SR); x=x[:max(0,len(mix)-a)]; mix[a:a+len(x)]+=x*g
def tt(d): return np.arange(int(SR*d))/SR
def pop(f=500): t=tt(.12); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*35)
def thud(): t=tt(.6); return np.sin(2*np.pi*(90*t-40*t*t))*np.exp(-t*8)+.3*rng.standard_normal(len(t))*np.exp(-t*40)
def whoosh(d=.35):
    t=tt(d);n=np.convolve(rng.standard_normal(len(t)),np.ones(30)/30,'same');return n*np.sin(np.pi*t/d)**2*3
def bell(f): t=tt(.7); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*6)
def boing(): t=tt(.5); return np.sin(2*np.pi*(260*t+18*np.sin(2*np.pi*9*t)/9*3))*np.exp(-t*6)
def dha(): t=tt(.3); return np.sin(2*np.pi*(75*t+12*np.exp(-t*25)))*np.exp(-t*10)
def na(): t=tt(.12); return (np.sin(2*np.pi*410*t)+.6*np.sin(2*np.pi*640*t))*np.exp(-t*38)
# playful tabla-ish + pluck bed
def bed(a,b,g,bpm=132,root=196):
    s=60/bpm/2; k=0; t=a; sc=[0,4,7,9,12,9,7,4]
    while t<b:
        add(t,dha() if k%4==0 else na(),g*(1 if k%4==0 else .45))
        if k%2==0:
            f=root*2**(sc[(k//2)%8]/12); p=tt(.3); add(t,(np.sin(2*np.pi*f*p)+.3*np.sin(4*np.pi*f*p))*np.exp(-p*11),g*.6)
        k+=1;t+=s
bed(0,2.5,.10);bed(2.55,5.9,.13,176,220);bed(5.95,8.9,.08)
ITEMS=[2.75,3.1,3.45,3.8,4.1,4.4,4.7,5.0,5.3]
for j,t in enumerate(ITEMS): add(t,whoosh(.3),.12); add(t+.3,pop(380+j*60),.28)
for t in (2.6,3.05,3.5): add(t,bell(900),.12)
add(9.45,thud(),.7)
for t in np.arange(9.75,10.35,.055): 
    p=tt(.03); add(t,np.sin(2*np.pi*4300*p)*np.sin(np.pi*p/.03),.07)
add(10.4,whoosh(.4),.3); add(10.62,boing(),.3)
bed(10.9,14.5,.09,126,174.6)
add(14.55,whoosh(.35),.3); add(15.75,thud(),.5); add(15.95,boing(),.22)
bed(16.4,21.7,.08,120,174.6)
add(18.7,thud(),.35); add(20.75,bell(1046),.2); add(20.87,bell(1318),.2)
bed(21.8,25.3,.13,138,196); add(21.8,whoosh(),.25); add(23.6,pop(600),.3)
duck=np.convolve(np.abs(voice),np.ones(4800)/4800,'same'); mix*=1-.35*np.clip(duck*8,0,1)
y=voice*.95+mix; y=np.tanh(y*1.1); y[-9600:]*=np.linspace(1,0,9600)
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y/np.abs(y).max()*.93*32767).astype('<i2').tobytes())
json.dump(env,open('env.json','w'));print(info)
