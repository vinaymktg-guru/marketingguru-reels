import json,subprocess,numpy as np,sys
from scipy.io import wavfile
from scipy.signal import resample_poly
R=json.load(open('reels.json'));T=json.load(open('timing.json'));SR=44100
def env(x,w):
    k=int(SR*w); return np.convolve(np.abs(x),np.ones(k)/k,'same')
for i,(r,t) in enumerate(zip(R,T)):
    m=f'vo/m{i:02d}.wav'; subprocess.run([sys.executable,'../marketingguru-reels/posts/mb-jan-2027/src/music.py',r['mood'],str(t['dur']),str(700+i),m],check=True)
    _,mu=wavfile.read(m); mu=mu/32768; sr,v=wavfile.read(f'vo/v{i:02d}.wav'); v=resample_poly(v/32768,147,80); n=min(len(v),len(mu)); v=v[:n]; mu=mu[:n]
    v=v/np.max(np.abs(v))*.86; d=np.clip(env(v,.35)/.05,0,1); g=.34-.20*d; st=mu*g[:,None]
    tt=np.arange(int(SR*.5))/SR; w=np.random.default_rng(i).standard_normal(len(tt)); w=np.convolve(w,np.ones(24)/24,'same')*np.sin(np.pi*tt/.5)**2*.10
    for s in t['st'][1:]+[t['end']]:
        a=int((s-.12)*SR); b=min(n,a+len(w)); st[a:b]+=w[:b-a,None]
    c=np.arange(int(SR*1.6))/SR
    for f,o in((1046.5,0),(1568,.16)):
        a=int((t['end']+.1+o)*SR); y=.10*np.sin(2*np.pi*f*c)*np.exp(-3.4*c); b=min(n,a+len(y)); st[a:b]+=y[:b-a,None]
    if r['key']=='aap-yaad-rahenge':
        a,b=int(t['st'][1]*SR),int(t['st'][2]*SR); q=np.random.default_rng(3).standard_normal(b-a); q=np.convolve(q,np.ones(6)/6,'same'); q*=np.minimum(1,np.minimum(np.arange(b-a),np.arange(b-a)[::-1])/8000)*.05; st[a:b]+=q[:,None]
    o=st+v[:,None]; o=o/max(1,np.max(np.abs(o))/.97); wavfile.write(f'vo/x{i:02d}.wav',SR,(o*32767).astype(np.int16))
print('mixed')
