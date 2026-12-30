import json,datetime,hashlib,sys,os
R=json.load(open('reels.json')); sha=sys.argv[1]; base=f'https://raw.githubusercontent.com/vinaymktg-guru/marketingguru-reels/{sha}/posts/mb-ghar-ki-baat-2027/'
DOC='अपने डॉक्टर से सलाह ज़रूर लें।'; os.makedirs('info',exist_ok=True); plan=[]
for i,r in enumerate(R):
    d=datetime.date(2027,1,7)+datetime.timedelta(i); k=f"{i+1:02d}_{r['key']}"
    health=bool(r.get('src')) or 'डॉक्टर' in r['cap']
    t=r['cap']+'\n\nसेव करें। '+r['send']+'।'.replace('।','' if r['send'][-1] in '।😊' else '।')
    if r.get('src'): t+='\n\nस्रोत: '+r['src']
    if health: t+=('\n' if r.get('src') else '\n\n')+DOC
    t+='\n\n'+r['kw']+'\n\n#merabachcha '+r['tags']+' #parenting #indianmoms'
    t=t.replace('सेव करें। सेव करें, और','सेव करें, और')
    info=dict(autoPublish=True,draft=True,text=t,firstCommentText=r['q'],media=[base+k+'.mp4'],videoThumbnailUrl=base+k+'_cover.jpg',mediaAltText=[],shortener=False,hasNotReadNotes=False,providers=[{'network':'instagram'},{'network':'facebook'}],publicationDate=dict(dateTime=f'{d}T19:30:00',timezone='Asia/Calcutta'),
      instagramData=dict(type='REEL',showReelOnFeed=True,isAiGenerated=True,collaborators=[dict(username=u,deleted=False) for u in('nutrieezen','dt.priyanka_sharma','nisha_das1207','dt.vijaylaxmi')]),facebookData=dict(type='REEL',title=' '.join(r['title'])))
    s=json.dumps(info,ensure_ascii=True); open(f'info/{i+1:02d}.json','w').write(s); h=hashlib.sha256(s.encode()).hexdigest()
    plan.append(dict(n=i+1,date=str(d),day=d.strftime('%a'),title=' '.join(r['title']),src=r.get('src',''),mood=r['mood'],caption=t,comment=r['q'],lines=[l.replace('*','') for l in r['lines']],file=k)); print(i+1,d,len(s),h)
json.dump(plan,open('plan.json','w'),ensure_ascii=False,indent=1)
