import json,sys
W=sys.argv[1]; R=json.load(open(sys.argv[2]))
fix={'मां':'माँ','खाएं?':'खाएँ?','थोड़ा':'थोड़ा','ज्यादा':'ज़्यादा','जरूर':'ज़रूर','सब्जियां,':'सब्ज़ियाँ,','कॉफी':'कॉफ़ी','हैं,':'हैं,'}
words=[dict(t=fix.get(w['text'],w['text']),s=w['start_ms']/1000,e=w['end_ms']/1000) for w in R['words']]
# segments: split on gaps>=0.45
segs=[];cur=[words[0]]
for a,b in zip(words,words[1:]):
    if b['s']-a['e']>=0.45: segs.append(cur);cur=[b]
    else: cur.append(b)
segs.append(cur)
SEG=[[max(0,g[0]['s']-0.12),g[-1]['e']+0.22] for g in segs]
SEG[-1][1]=min(SEG[-1][1]+0.15,37.8)
# merge overlapping
M=[]
for s in SEG:
    if M and s[0]-M[-1][1]<0.2: M[-1][1]=s[1]
    else: M.append(s)
def out_t(t):
    o=0
    for a,b in M:
        if t<a: return o
        if t<=b: return o+t-a
        o+=b-a
    return o
for w in words: w['os']=out_t(w['s']); w['oe']=out_t(w['e'])
# chunks: max 3 words, break after punctuation
chunks=[];c=[]
for w in words:
    c.append(w)
    if len(c)==3 or w['t'][-1] in ',?।' : chunks.append(c);c=[]
if c: chunks.append(c)
CH=[dict(words=[w['t'] for w in c],ts=[w['os'] for w in c]) for c in chunks]
json.dump(CH,open(f'{W}/chunks.json','w'),ensure_ascii=False)
json.dump(dict(segs=M,words=words),open(f'{W}/plan.json','w'),ensure_ascii=False)
tot=sum(b-a for a,b in M); print('segments',len(M),'speech dur',round(tot,2))
for a,b in M: print(round(a,2),round(b,2),round(out_t(a),2))
