import json,sys
S='/tmp/claude-0/-home-claude-marketingguru-reels/f970daf1-bd6e-59f5-a847-94c24d936491/scratchpad'; J=S+'/jan'
R=json.load(open(J+'/reels.json'))
M=lambda sz:f'<svg width="{sz}" height="{sz}" viewBox="0 0 100 100"><path d="M77.98 41 A30 30 0 1 1 34.79 31.42" fill="none" stroke="#6D1B4F" stroke-width="12" stroke-linecap="round"/><circle cx="36" cy="17" r="11" fill="#6D1B4F"/><circle cx="52" cy="58" r="11" fill="#F2A33A"/></svg>'
base=open(J+'/engine.html').read().replace('MARK56',M(56)).replace('MARK84',M(84)).replace('FONTDIR',f'file://{S}/n/node_modules/@fontsource/noto-sans-devanagari/files').replace('OUTFIT','file:///home/claude/marketingguru-reels/mb-kit/Outfit.ttf').replace('FIGSJS',f'file://{J}/figs.js')
for i,r in enumerate(R):
    d={k:r[k] for k in ('series','hook','scenes','info','end')}
    open(f'{J}/r{i:02d}.html','w').write(base.replace('/*REEL*/null',json.dumps(d,ensure_ascii=False)))
print(len(R))
