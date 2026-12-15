import asyncio, sys
src=open('/home/claude/mbc/gen.py').read(); exec(src[:src.index('files={}')])
from playwright.async_api import async_playwright
OUT=sys.argv[1]
FONT="@font-face{font-family:Outfit;src:url(file:///home/claude/fonts/Outfit.ttf);font-weight:100 900}body{margin:0;background:transparent}"
hook=f'''<div style="width:1080px;height:300px;display:flex;justify-content:flex-start;align-items:flex-start;padding:40px 0 0 48px;box-sizing:border-box;font-family:Outfit">
<div style="background:{PLUM};border-radius:28px;padding:22px 34px;box-shadow:0 8px 24px rgba(0,0,0,.25);max-width:760px">
<div style="font-size:30px;font-weight:700;color:{GOLD};letter-spacing:3px">DIETICIAN BATA RAHI HAIN</div>
<div style="margin-top:6px;font-size:60px;line-height:1.05;font-weight:800;color:#FFFFFF;letter-spacing:-1.5px">Bachche ko khilate waqt <span style="color:{GOLD}">5 galtiyan</span></div></div></div>'''
FOLLOWSVG=f'<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="{PLUM}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6M22 11h-6"/></svg>'
end=f'''<div style="width:1080px;height:1920px;box-sizing:border-box;background:{PLUM};font-family:Outfit;display:flex;flex-direction:column;align-items:center;padding:150px 80px 120px;text-align:center">
<div style="display:flex;align-items:center;gap:16px">{MARK("#FFFFFF",GOLD,84)}<div style="font-size:56px;font-weight:500;color:#FFFFFF;letter-spacing:-1px">mera bachcha</div></div>
<div style="margin-top:90px">{MAA(420,"heart","e1")}</div>
<div style="margin-top:80px;font-size:96px;line-height:1.04;font-weight:800;color:#FFFFFF;letter-spacing:-3px">Har hafte <span style="color:{GOLD}">dietician</span> ki sahi salah.</div>
<div style="margin-top:34px;font-size:44px;line-height:1.35;color:#F3DCE7">Science ke saath, pyaar se. Har maa ke liye.</div>
<div style="margin-top:80px;display:flex;align-items:center;gap:20px;background:{GOLD};border-radius:999px;padding:30px 64px;box-shadow:0 10px 30px rgba(0,0,0,.3)">{FOLLOWSVG}<div style="font-size:58px;font-weight:800;color:{PLUM}">Follow karein</div></div>
<div style="margin-top:34px;font-size:50px;font-weight:600;color:{GOLD}">@merabachcha_india</div>
<div style="margin-top:auto;font-size:30px;color:#F3DCE7;letter-spacing:3px">MAA KI GOD SE SAPNO TAK</div></div>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        for k,h,w,hh in [("hook",hook,1080,300),("endcard",end,1080,1920)]:
            pg=await b.new_page(viewport={"width":w,"height":hh})
            open(f"{OUT}/{k}.html","w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{FONT}</style></head><body>{h}</body></html>")
            await pg.goto(f"file://{OUT}/{k}.html"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"{OUT}/{k}.png",omit_background=True)
        await b.close()
asyncio.run(main())
