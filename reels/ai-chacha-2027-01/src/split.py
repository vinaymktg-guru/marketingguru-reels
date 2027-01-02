import glob,os,json,subprocess,re,numpy as np
D='/tmp/claude-tool-results/d579d545-a98b-5193-9a8e-726bf3f5535a/'
W=sorted(glob.glob(D+'mcp-Speko-blob-17988974*.wav'))
names=['A1','A2','A3','A4','A5','A6','A7','P1','P2','P3','C1','B1','K1']; n=[12,12,12,12,12,12,12,13,12,17,19,17,6]
assert len(W)==13,len(W)
T=sorted([f for f in glob.glob(D+'toolu_*.txt') if '"words"' in open(f).read()],key=os.path.getmtime)
out={}
for i,(w,nm,k) in enumerate(zip(W,names,n)):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',w,'-f','f32le','-ac','1','-ar','24000','-'],capture_output=True).stdout,np.float32)
    h=240;e=np.array([np.sqrt(np.mean(x[j:j+h]**2)) for j in range(0,len(x)-h,h)]);q=e<0.012
    gaps=[];s=None
    for j,v in enumerate(list(q)+[False]):
        if v and s is None:s=j
        if not v and s is not None:
            if s>0 and j<len(q) and j-s>=25:gaps.append((s/100,j/100))
            s=None
    top=sorted(sorted(gaps,key=lambda g:g[0]-g[1])[:k-1])
    print(nm,'need',k-1,'sizes',[round(b-a,2) for a,b in sorted(gaps,key=lambda g:g[0]-g[1])[:k+3]])
    ed=[0]+[ (a+b)/2 for a,b in top]+[len(x)/24000]
    words=json.load(open(T[i]))['words'] if i<len(T) else []
    for L in range(k):
        txt=' '.join(w['text'] for w in words if ed[L]-.12<=(w['start_ms']+w['end_ms'])/2000<ed[L+1]+.12) if words else '?'
        print('  ',L,round(ed[L],2),round(ed[L+1]-ed[L],2),txt)
    out[nm]=ed
json.dump(out,open('v/ed.json','w'))
