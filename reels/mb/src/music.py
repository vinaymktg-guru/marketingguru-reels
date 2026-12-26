import numpy as np, soundfile as sf
SR=44100; DUR=60.6; BPM=92; beat=60/BPM; bar=4*beat
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def note(f): return 440*2**((f-69)/12)
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR)
    if i>=N: return
    j=min(N,i+len(sig)); s=sig[:j-i]*gain
    L[i:j]+=s*(1-pan)*0.5*2**0.5/1.0; R[i:j]+=s*(1+pan)*0.5*2**0.5/1.0
def epiano(m,dur,vel=0.3):
    t=np.arange(int(SR*(dur+1.2)))/SR; f=note(m)
    env=np.exp(-t*2.2)*(1-np.exp(-t*300))
    s=(np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+0.12*np.sin(2*np.pi*3*f*t)*np.exp(-t*7))
    s+=0.15*np.sin(2*np.pi*f*t+0.6*np.sin(2*np.pi*f*t))*np.exp(-t*5)
    rel=np.ones_like(t); k=int(SR*dur); rel[k:]=np.exp(-(t[k:]-dur)*5)
    return s*env*rel*vel
def pad(ms,dur,vel=0.06):
    t=np.arange(int(SR*dur))/SR; s=np.zeros_like(t)
    for m in ms:
        for d in (-0.08,0.08):
            f=note(m)*2**(d/12); s+=np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2*f*t)
    a=np.minimum(1,t/0.8)*np.minimum(1,(dur-t)/0.8)
    return s*a*vel/len(ms)
def kick():
    t=np.arange(int(SR*0.35))/SR; f=50+70*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)*0.5
def shaker():
    t=np.arange(int(SR*0.08))/SR; n=rng.standard_normal(len(t))
    n=np.diff(np.concatenate([[0],n]))  # highpass-ish
    return n*np.exp(-t*60)*0.04
# F major: F - C - Dm - Bb  (I V vi IV)
chords=[[53,57,60,65],[48,55,60,64],[50,57,62,65],[46,53,58,62]]
bass=[41,36,38,34]
mel_pat=[[72,69,67,65],[67,64,67,72],[69,65,69,74],[70,69,67,65]]
nbars=int(DUR/bar)+1
for b in range(nbars):
    t0=b*bar; c=chords[b%4]
    add(pad(c,bar+0.4),t0,0.0,1.0)
    add(epiano(bass[b%4],bar*0.9,0.22),t0)
    # broken chord arpeggio in 8ths
    arp=[c[0],c[1],c[2],c[3],c[2],c[1],c[2],c[3]]
    for k,m in enumerate(arp):
        add(epiano(m+12,beat*0.5,0.075),t0+k*beat/2, pan=(-0.3 if k%2 else 0.3))
    if b>=2:
        for q in range(4):
            if q in (0,2): add(kick(),t0+q*beat,0,0.55)
            add(shaker(),t0+q*beat+beat/2,0.4,1.0)
            add(shaker(),t0+q*beat,-0.4,0.6)
    if b>=4 and b%8 in (4,5,6,7):
        mp=mel_pat[b%4]
        for q,m in enumerate(mp):
            add(epiano(m,beat*0.9,0.09),t0+q*beat,0.1)
# simple reverb
ir_t=np.arange(int(SR*1.8))/SR; ir=rng.standard_normal(len(ir_t))*np.exp(-ir_t*3.2); ir/=np.abs(ir).sum()/6
from numpy.fft import rfft,irfft
def conv(x):
    n=len(x)+len(ir); n2=1<<(n-1).bit_length()
    return irfft(rfft(x,n2)*rfft(ir,n2),n2)[:len(x)]
Lw=L+0.35*conv(L); Rw=R+0.35*conv(R)
out=np.stack([Lw,Rw],1)
fade=np.ones(N); fi=int(SR*1.0); fo=int(SR*2.5)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
out*=fade[:,None]; out/=np.abs(out).max()*1.12
sf.write('music.wav',out,SR)
print('ok')
