#!/usr/bin/env python3
"""화면 사진 모으기: 연습 흐름을 한 화면씩 찍어서 한 장짜리 모음 사진으로 만든다.
빨간 테두리 = 점검 규칙에 걸림 / 글이 많음(450자 넘음) / 한 화면에 안 들어와 스크롤 필요(900px 넘음).
사용: python3 tools/shots.py "<흐름 이름>" ...  → shots/<흐름>.png
"""
import sys, os, re, runpy
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "tools", "check.py"), encoding="utf8").read()
CHK = re.search(r'CHK = r"""(.*?)"""', src, re.S).group(1)
INIT = re.search(r'^INIT = "(.*)"$', src, re.M).group(1)
ns = {"re": re}
fl = src[src.index("FLOWS = {"):src.index("only = [a for a")]
exec(fl, ns)
FLOWS = ns["FLOWS"]
OUT = os.path.join(ROOT, "shots"); os.makedirs(OUT, exist_ok=True)
names = [a for a in sys.argv[1:] if not a.startswith("--")]
try: FONT = ImageFont.truetype("/usr/share/fonts/truetype/nanum/NanumGothic.ttf", 13)
except Exception:
    import glob
    c = glob.glob("/usr/share/fonts/**/*CJK*.*", recursive=True) + glob.glob("/usr/share/fonts/**/*Nanum*.*", recursive=True)
    FONT = ImageFont.truetype(c[0], 13) if c else ImageFont.load_default()
with sync_playwright() as p:
    kw = {"executable_path": "/usr/bin/google-chrome"} if os.path.exists("/usr/bin/google-chrome") else {}
    b = p.chromium.launch(**kw, args=["--no-sandbox", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, permissions=["camera", "microphone"])
    for name in names:
        js = FLOWS[name]
        pg = ctx.new_page(); pg.clock.install()
        pg.goto("file://" + os.path.join(ROOT, "index.html")); pg.clock.run_for(800)
        pg.evaluate(INIT); pg.evaluate("()=>{show('s-run');" + js + "}")
        frames = []; last = None
        for step in range(40):
            pg.clock.run_for(1500)
            txt = pg.evaluate("()=>(document.getElementById('run')||{innerText:''}).innerText")
            if txt == last:
                pass
            else:
                issues = pg.evaluate(CHK)
                m = pg.evaluate("()=>[document.getElementById('run').innerText.length,document.documentElement.scrollHeight]")
                why = list(issues)[:1]
                if m[0] > 450: why.append(f"글 {m[0]}자")
                if m[1] > 900: why.append(f"스크롤 필요 {m[1]}px")
                pg.screenshot(path="/tmp/_s_"+str(os.getpid())+".png"); frames.append((Image.open("/tmp/_s_"+str(os.getpid())+".png").convert("RGB"), why, len(frames) + 1))
                last = txt
            ok = False
            for sel in ["#run button.btn:visible:not([disabled])", "#run .opt:visible:not(.sel)", "#run button:visible:not(.link):not([disabled])", "#actbar button:visible"]:
                loc = pg.locator(sel)
                for k in range(min(loc.count(), 5)):
                    t = loc.nth(k).inner_text()
                    if re.search("이전|나가기|뒤로|다시|바꾸기|한 번 더|설정|건너", t): continue
                    try: loc.nth(k).click(timeout=600); ok = True; break
                    except Exception: pass
                if ok: break
            if not ok: pg.clock.run_for(30000)
        pg.close()
        W, H, cols = 156, 338, 8
        rows = (len(frames) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (W + 8) + 8, rows * (H + 40) + 40), "white")
        d = ImageDraw.Draw(sheet); bad = sum(1 for f in frames if f[1])
        d.text((8, 10), f"{name} · 화면 {len(frames)}장 · 빨간 표시 {bad}장", fill="black", font=FONT)
        for i, (im, why, n) in enumerate(frames):
            x = 8 + (i % cols) * (W + 8); y = 36 + (i // cols) * (H + 40)
            sheet.paste(im.resize((W, H)), (x, y))
            if why:
                d.rectangle([x - 2, y - 2, x + W + 1, y + H + 1], outline="red", width=4)
                d.text((x, y + H + 3), why[0][:14], fill="red", font=FONT)
            d.text((x, y + H + 20), str(n), fill="#555", font=FONT)
        reds = [f for f in frames if f[1]]
        if reds:
            W2, H2, c2 = 290, 627, 4
            r2 = (len(reds) + c2 - 1) // c2
            sh2 = Image.new("RGB", (c2 * (W2 + 10) + 10, r2 * (H2 + 52) + 40), "white")
            d2 = ImageDraw.Draw(sh2); d2.text((10, 10), f"{name} · 빨간 화면 {len(reds)}장", fill="red", font=FONT)
            for i, (im, why, n) in enumerate(reds):
                x = 10 + (i % c2) * (W2 + 10); y = 36 + (i // c2) * (H2 + 52)
                sh2.paste(im.resize((W2, H2)), (x, y)); d2.rectangle([x - 2, y - 2, x + W2 + 1, y + H2 + 1], outline="red", width=4)
                d2.text((x, y + H2 + 6), f"{n}번 · {why[0]}", fill="red", font=FONT)
            sh2.save(os.path.join(OUT, "red_" + re.sub(r"\W+", "_", name) + ".png"))
        fn = os.path.join(OUT, re.sub(r"\W+", "_", name) + ".png"); sheet.save(fn); print(fn, len(frames), bad)
    b.close()
