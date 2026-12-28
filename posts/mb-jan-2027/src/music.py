"""Original music generator for Mera Bachcha reels (no samples, no third-party audio).
usage: python3 music.py <mood> <seconds> <seed> <out.wav>
moods: tender (slow piano lullaby), warm (piano + flute + soft drone, Indian feel), playful (light bouncy pluck)"""
import sys, numpy as np
from scipy.signal import fftconvolve
from scipy.io import wavfile
SR=44100
mood, dur, seed, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng=np.random.default_rng(seed)
N=int(SR*(dur+3)); L=np.zeros(N); R=np.zeros(N)
f=lambda m: 440*2**((m-69)/12)
def add(sig,start,pan=0.0,gain=1.0):
    i=int(start*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt(0.5*(1-pan)); R[i:j]+=s*np.sqrt(0.5*(1+pan))
def piano(m,length=2.5,vel=0.6,bright=1.0):
    t=np.arange(int(SR*length))/SR; fr=f(m); s=np.zeros_like(t)
    for k in range(1,10):
        fk=fr*k*np.sqrt(1+0.0004*k*k)
        if fk>SR/2.2: break
        s+= (1/k**(1.6-0.3*bright))*np.sin(2*np.pi*fk*t+rng.random()*6)*np.exp(-t*(0.9+0.55*k)*(1+fr/1200))
    att=np.minimum(1,t/0.004); rel=np.minimum(1,(length-t)/0.25)
    return s*att*rel*vel
def pluck(m,length=0.9,vel=0.5):
    t=np.arange(int(SR*length))/SR; fr=f(m)
    s=sum((1/k**1.3)*np.sin(2*np.pi*fr*k*t)*np.exp(-t*(4+2.5*k)) for k in range(1,7))
    return s*np.minimum(1,t/0.003)*vel
def flute(m,length=1.6,vel=0.35):
    t=np.arange(int(SR*length))/SR; fr=f(m)
    vib=1+0.006*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/0.5)
    ph=2*np.pi*np.cumsum(fr*vib)/SR
    s=np.sin(ph)+0.25*np.sin(2*ph)+0.08*np.sin(3*ph)
    pass
    env=np.minimum(1,t/0.18)*np.minimum(1,(length-t)/0.35)
    return s*env*vel
def drone(root,length):
    t=np.arange(int(SR*length))/SR; s=np.zeros_like(t)
    for m,a in ((root,1),(root+7,0.6),(root+12,0.5),(root-12,0.7)):
        for k in range(1,6):
            s+=a/k*np.sin(2*np.pi*f(m)*k*t+rng.random()*6)*(0.7+0.3*np.sin(2*np.pi*(0.13+0.05*k)*t+rng.random()*6))
    return s*np.minimum(1,t/2)*np.minimum(1,(length-t)/2)
# harmony
key={'tender':60,'warm':62,'playful':64}[mood]
prog=[[0,4,7],[9,12,16],[5,9,12],[7,11,14]]  # I vi IV V
if mood=='warm': prog=[[0,4,7],[5,9,12],[7,11,14],[5,9,12]]
bpm={'tender':66,'warm':72,'playful':104}[mood]; beat=60/bpm; bar=4*beat
scale=[0,2,4,7,9,12,14,16]  # major pentatonic + octave
t=0.0; b=0
motif=[rng.choice(scale) for _ in range(4)]
while t<dur:
    ch=prog[b%4]
    # left hand / accompaniment
    if mood=='playful':
        for i in range(8):
            add(pluck(key-12+ch[i%3]+(12 if i%4==3 else 0),0.6,0.32),t+i*beat/2,pan=-0.3)
        add(pluck(key-24+ch[0],1.2,0.4),t,pan=-0.1)
    else:
        add(piano(key-24+ch[0],bar+0.5,0.32,0.6),t,pan=-0.2)
        pat=[0,1,2,1,2,1,2,1] if mood=='tender' else [0,2,1,2]
        step=bar/len(pat)
        for i,p in enumerate(pat): add(piano(key-12+ch[p],1.6,0.22,0.7),t+i*step,pan=-0.35)
    # melody: motif with variations, phrase rest every 4th bar
    if b%4!=3:
        mel=[x if rng.random()>0.35 else rng.choice(scale) for x in motif]
        if b%2==1: mel=mel[::-1]
        for i,x in enumerate(mel):
            note=key+x
            if mood=='warm': add(flute(note+12,beat*1.3,0.18),t+i*beat,pan=0.25); add(piano(note,2.0,0.16),t+i*beat,pan=0.2)
            elif mood=='playful': add(pluck(note+12,0.7,0.42),t+i*beat,pan=0.3); add(pluck(note+12,0.5,0.25),t+i*beat+beat/2,pan=0.3) if rng.random()>0.5 else None
            else: add(piano(note+12,2.4,0.3,1.0),t+i*beat,pan=0.25)
    else:
        add(piano(key+12+ch[2],3,0.18),t,pan=0.2)
    t+=bar; b+=1
if mood=='warm':
    d=drone(key-12,dur+2); add(d/np.max(np.abs(d))*0.12,0,0)
# reverb
ir_len=int(SR*2.2); tt=np.arange(ir_len)/SR
for ch_ in (0,1):
    ir=rng.standard_normal(ir_len)*np.exp(-tt*3.2); ir[0]=1.0
    x=L if ch_==0 else R
    wet=fftconvolve(x,ir)[:N]*0.09
    if ch_==0: L=x*0.85+wet
    else: R=x*0.85+wet
n=int(SR*dur); st=np.stack([L[:n],R[:n]],1)
fade=int(SR*1.8); st[-fade:]*=np.linspace(1,0,fade)[:,None]; st[:int(SR*0.3)]*=np.linspace(0,1,int(SR*0.3))[:,None]
st=st/np.max(np.abs(st))*0.89
wavfile.write(out,SR,(st*32767).astype(np.int16))
