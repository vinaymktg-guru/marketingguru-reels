# find 4 paragraph gaps per clip (long pause near expected position), trim pauses, speed-fit, write timed voice + timing json
import json,numpy as np,subprocess,itertools
from scipy.io import wavfile
R=json.load(open('reels.json')); SR=24000; T=[]; OV=json.load(open('ov.json'))
def load(p):
    sr,x=wavfile.read(p); x=x.astype(float); x=x if x.ndim==1 else x.mean(1); return x
def gaps(x):
    h=480; e=np.array([np.sqrt(np.mean(x[k:k+h]**2)) for k in range(0,len(x)-h,h)]); th=max(60,.03*np.percentile(e,95)); q=e<th; r=[];s=None
    for k,v in enumerate(list(q)+[False]):
        if v and s is None:s=k
        if not v and s is not None:
            if k-s>=8:r.append((s*.02,k*.02))
            s=None
    on=np.where(~q)[0]; return r,on[0]*.02,on[-1]*.02+.04
def tempo(a,b): subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-af',f'atempo={b:.4f}',a.replace('.wav','_t.wav')],check=True); return load(a.replace('.wav','_t.wav'))
tag=load('vo/30.wav'); _,a,b=gaps(tag); tag=tag[int(a*SR):int((b+.05)*SR)]
for i,r in enumerate(R):
    x=load(f'vo/{i:02d}.wav'); g,a,b=gaps(x); g=[z for z in g if z[0]>a+.3 and z[1]<b-.2]
    L=np.array([len(l.replace('*','').replace(' ','').replace('"','')) for l in r['lines']],float); C=np.cumsum(L)/L.sum(); best=None; sec=None; sil=lambda t: sum(min(v,t)-u for u,v in g if u<t); V=(b-a)-sil(b)
    for c in itertools.combinations(range(len(g)),4):
        cost=0
        for j,k in enumerate(c):
            m=g[k][0]; d=((m-a)-sil(m))/V-C[j]; cost+=(d/.025)**2-6*(g[k][1]-g[k][0])
        sec=best if best is None or cost<best[0] else (sec if sec and sec[0]<cost else (cost,c)); best=(cost,c) if best is None or cost<best[0] else best
    cut=[g[k] for k in best[1]]
    if str(i) in OV:
        cut=[min(g,key=lambda z:abs(z[1]-w)) for w in OV[str(i)]]; print('ov',i,[round(c[1]-w,2) for c,w in zip(cut,OV[str(i)])])
    seg=[]; s=a
    for z in cut+[(b,b)]:
        y=x[int(max(0,s-.03)*SR):int((z[0]+.05)*SR)]; seg.append(y); s=z[1]
    # shorten inner pauses over .42 s
    def squeeze(y):
        gg,_,_2=gaps(y); out=[];p=0
        for u,v in gg:
            if v-u>.42: out.append(y[int(p*SR):int((u+.21)*SR)]); p=v-.21
        out.append(y[int(p*SR):]); return np.concatenate(out)
    seg=[squeeze(y) for y in seg]
    GAP=.42; LEAD=.1; body=sum(map(len,seg))/SR+4*GAP+LEAD; endlen=max(4.3,len(tag)/SR+.7); tgt=29.6-endlen; sp=max(1.0,body/(tgt)) ; sp=min(sp,1.18)
    if sp>1.005:
        o=[]
        for j,y in enumerate(seg):
            p=f'vo/s.wav'; wavfile.write(p,SR,y.astype(np.int16)); o.append(tempo(p,sp))
        seg=o
    t=LEAD; st=[];sa=[];sb=[]; tot=np.zeros(int(40*SR))
    for j,y in enumerate(seg):
        st.append(0 if j==0 else round(t-.16,3)); sa.append(round(t,3)); n=int(t*SR); tot[n:n+len(y)]+=y; t+=len(y)/SR; sb.append(round(t,3)); t+=GAP
    end=round(sb[-1]+.35,3); n=int((end+.35)*SR); tot[n:n+len(tag)]+=tag; dur=round(max(end+endlen,20.2),2)
    wavfile.write(f'vo/v{i:02d}.wav',SR,tot[:int(dur*SR)].astype(np.int16)); T.append(dict(st=st,sa=sa,sb=sb,end=end,dur=dur))
    json.dump([[float(u),float(v)] for u,v in cut],open(f'vo/c{i:02d}.json','w')); print(i,r['key'],'x%.2f'%sp,dur,[round(v-u,2) for u,v in cut],[round(q-p,1) for p,q in zip(sa,sb)],'margin %.1f'%(sec[0]-best[0]),'cps',[round(len(l)/(q-p)) for l,p,q in zip(r['lines'],sa,sb)])
json.dump(T,open('timing.json','w'))
