import json,subprocess,re,glob,os,numpy as np
from eps import EPS
exec(open('split.py').read().split("out={}")[0])
L={k:[] for k in 'PCBKA'}
for e in EPS:
    for j,(s,t) in enumerate(e[4]): L[s].append((e[0],j,t))
    for j,t in (('T',e[5]),('M',e[6]),('X',e[7])): L['A'].append((e[0],j,t.replace('|',' ')))
num={'14':'चौदह','17':'सत्रह','47':'सैंतालीस','10':'दस','100':'सौ','500':'पाँच सौ','18वाँ':'अठारहवाँ','24':'चौबीस','31':'इकतीस','30':'तीस'}
def wt(t):
    for a,b in num.items(): t=re.sub(r'(?<!\d)'+a+r'(?!\d)',b,t)
    return len(re.sub(r'[\s"|]','',re.sub('[\u093e-\u094d\u0901\u0902]','',t)))*1.0+1.2*len(re.findall(r'[।?!,.]+',t))
meta={}
ST={'A1':[0,7,14,23,32,40,47,56,68,77,86,95],'A2':[0,5,14,22,31,41,51,58,67,77,87,98],'A3':[0,8,17,28,37,46,55,65,74,85,96,106],'A4':[0,9,18,28,39,48,56,64,73,83,90,99],'A5':[0,9,21,28,34,40,50,61,72,81,89,97],'A6':[0,7,15,27,35,43,52,60,68,76,82,91],'A7':[0,11,17,26,36,48,58,65,77,85,96,105],'P2':[0,6,16,21,32,38,43,48,54,61,67,72],'P3':[0,2,8,13,16,23,29,30,37,43,48,51,56,63,75,86,92],'C1':[0,4,8,15,18,23,28,32,40,48,53,57,62,65,68,71,73,79,86],'B1':[0,1,2,5,11,17,20,23,30,35,41,50,55,59,63,72,77]}
pos={k:0 for k in L}
for i,(w,nm,k) in enumerate(zip(W,names,n)):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',w,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,np.float32)
    h=480;e=np.array([np.sqrt(np.mean(x[j:j+h]**2)) for j in range(0,len(x)-h,h)]);q=e<0.012
    gaps=[];s=None
    for j,v in enumerate(list(q)+[False]):
        if v and s is None:s=j
        if not v and s is not None:
            if s>5 and j<len(q) and j-s>=22:gaps.append((s/100,j/100))
            s=None
    gaps0=next(j for j,v in enumerate(q) if not v)/100
    ls=L[nm[0]][pos[nm[0]]:pos[nm[0]]+k];pos[nm[0]]+=k;assert len(ls)==k,(nm,len(ls),k)
    W_=[wt(a[2]) for a in ls];tot=len(x)/48000;sp=tot-sum(b-a for a,b in gaps if b-a>.45);r=sp/sum(W_)
    B=[(0,0)]+gaps+[(tot,tot)];N=len(B);INF=1e9
    C=np.full((k+1,N),INF);P=np.zeros((k+1,N),int);C[0][0]=0
    for a in range(1,k+1):
        for b in range(1,N):
            for c in range(b):
                if C[a-1][c]>=INF:continue
                d=B[b][0]-B[c][1];ex=W_[a-1]*r
                v=C[a-1][c]+((d-ex)/(.25*ex+.25))**2-(4*(B[b][1]-B[b][0]) if b<N-1 else 0)
                if v<C[a][b]:C[a][b]=v;P[a][b]=c
    b=N-1;seg=[]
    for a in range(k,0,-1):c=P[a][b];seg.append((B[c][1],B[b][0]));b=c
    seg=seg[::-1]
    words=json.load(open(T[i]))['words'] if i<len(T) else []
    if nm in ST:
        st=ST[nm];bd=[]
        for a in st[1:]:
            pe,ns=words[a-1]['end_ms']/1000,words[a]['start_ms']/1000;mid=(pe+ns)/2
            fg=[];s0=None
            for z in range(int(max(0,(min(pe,ns)-.5))*100),min(len(q),int((max(pe,ns)+.5)*100))+1):
                if z<len(q) and q[z] :
                    if s0 is None:s0=z
                elif s0 is not None:
                    fg.append((s0/100,z/100));s0=None
            if s0 is not None:fg.append((s0/100,z/100))
            bd.append(max(fg,key=lambda u:(u[1]-u[0])-.5*abs((u[0]+u[1])/2-mid)) if fg else (mid,mid))
        seg=list(zip([gaps0]+[u[1] for u in bd],[u[0] for u in bd]+[tot]))
    print('==',nm)
    for (ep,j,t),(a,b) in zip(ls,seg):
        a2,b2=max(0,a-.04),b+.06
        y=x[int(a2*48000):int(b2*48000)].copy();y=y/np.abs(y).max()*.9;y[-960:]*=np.linspace(1,0,960)
        f=f'v/{ep}_{j}.f32';y.astype('<f4').tofile(f)
        wd=[u for u in words if a-.15<=(u['start_ms']+u['end_ms'])/2000<=b+.15]
        m={'d':len(y)/48000}
        if j=='T':
            # split time at | : nearest inner gap to expected
            g=[(p,q_) for p,q_ in gaps if a+.2<p and q_<b-.2]
            sm=[(p,q_) for p,q_ in ( [(s_/100,s_/100) for s_ in []])]
            full=[z for z in EPS if z[0]==ep][0][5];p0=full.split('|')[0];fr=wt(p0)/wt(full);exs=a+(b-a)*fr
            # fine gaps (>=6 frames)
            fg=[];s0=None
            for z in range(int(a*100),int(b*100)):
                if z<len(q) and q[z]:
                    if s0 is None:s0=z
                elif s0 is not None:
                    if z-s0>=5:fg.append((s0/100,z/100))
                    s0=None
            best=min(fg,key=lambda u:abs(u[1]-exs)-1.2*(u[1]-u[0]),default=(exs,exs))
            m['sp']=max(.3,(best[1] if abs(best[1]-exs)<1 else exs)-a2)
        meta[f'{ep}_{j}']=m
        print(ep,j,round(b-a,2),'|',t,'|',' '.join(u['text'] for u in wd),'| sp',round(m.get('sp',0),2))
json.dump(meta,open('v/meta.json','w'))
