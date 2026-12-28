import sys
S=sys.argv[1]
s=open(f'{S}/x/reel.html').read()
M=lambda sz:f'<svg width="{sz}" height="{sz}" viewBox="0 0 100 100"><path d="M77.98 41 A30 30 0 1 1 34.79 31.42" fill="none" stroke="#6D1B4F" stroke-width="12" stroke-linecap="round"/><circle cx="36" cy="17" r="11" fill="#6D1B4F"/><circle cx="52" cy="58" r="11" fill="#F2A33A"/></svg>'
s=s.replace('MARK56',M(56)).replace('MARK84',M(84)).replace('FONTDIR',f'file://{S}/n/node_modules/@fontsource/noto-sans-devanagari/files').replace('OUTFIT','file:///home/claude/marketingguru-reels/mb-kit/Outfit.ttf')
open(f'{S}/x/reel_b.html','w').write(s)
