import base64,sys
sys.argv=['x','.','..']
exec(open('build.py').read().split("os.makedirs('ov'")[0].replace("TR = sys.argv[1]",""))
img=B64('cover_in.jpg','image/jpeg')
html=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id=w style="width:900px;height:1600px;position:relative;font-family:D,O;background:url({img}) 0 0/900px 1600px">
<div style="position:absolute;left:682px;top:28px;width:212px;height:212px;border-radius:999px;background:{BLUSH};border:7px solid {GOLD};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(0,0,0,.3)">{MARK(PLUM,GOLD,104)}<div style="font-family:O;font-size:27px;font-weight:600;color:{PLUM}">mera bachcha</div></div>
<div style="position:absolute;left:150px;top:1462px;width:600px;height:84px;border-radius:999px;background:{BLUSH};border:4px solid {GOLD};display:flex;align-items:center;justify-content:center;font-family:O;font-size:40px;font-weight:700;color:{PLUM}">@merabachcha_india</div></div></body></html>'''
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':900,'height':1600},device_scale_factor=1.2)
    pg.set_content(html);pg.evaluate('document.fonts.ready');pg.wait_for_timeout(100)
    pg.screenshot(path='cover_mb.png');b.close()
