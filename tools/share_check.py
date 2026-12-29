# 친구에게 보내기 확인(65.0) · 받은 고민과 질문을 끝까지, 보내는 글과 주소, 열리기 전에 누르기, 끊긴 채 열기, 앱 안의 창
import os,sys,threading,http.server,functools,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","index.html");bad=[]
if "function shOpen(" not in open(os.path.join(R,PAGE),encoding="utf8").read():print("보내기 없음 · 건너뜀");sys.exit(0)
def ok(c,n,x=""):
    print(("  ✓ " if c else "✗ ")+n,"" if c else x)
    if not c:bad.append(n)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
W=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=R));threading.Thread(target=W.serve_forever,daemon=True).start();U=f"http://localhost:{W.server_port}/{PAGE}"
MK="()=>{dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1);await dpWait(tk,900);const x=q||'네 제 생각은 그래요 왜냐하면 도움이 되기 때문이에요';return {db:-20,nf:-70,hf:-18,sg:[[0,1500]],a:900,b:2400,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[x,1,0]],blob:new Blob(['x']),A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}};crSay=async(tk,t)=>dpWait(tk,600);window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),150);window.cancelAnimationFrame=i=>clearTimeout(i)}"
NX="""()=>{const e=document.getElementById('dp');if(!e)return null;const B=[...e.querySelectorAll('.dp-m button:not(:disabled)')].filter(x=>x.offsetParent&&!x.matches('.dp-okb,.nw-sk,.nw-lv,.fn-m,.fn-g,.nw-rep,.sel,.ok')&&!/듣기|목소리$|상담/.test(x.textContent)),r=[((e.querySelector('h2')||{}).textContent||'').trim(),e.innerText,!!e.querySelector('.fn-m')];if(B.length&&!e.querySelector('.cr-l .sel'))B[0].click();return r}"""
OLD="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'iv',n:5,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:45,v0:addDays(today(),-5),pl:{c:{},b:{},star:9}};save()"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(q="",old=0,ua=None,W=390,HH=780):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":HH},**({"user_agent":ua} if ua else {}));c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install()
        if old:g.goto(U);g.clock.run_for(1500);g.evaluate("()=>{"+OLD+"}")
        g.goto(U+q);g.clock.run_for(2200);return g
    def walk(g,cap=330):
        H=[];T=0;x="";m=False
        for k in range(cap):
            g.clock.run_for(900);T+=.9;r=g.evaluate(NX)
            if r is None:return H,T,x,m,True
            if not H or H[-1]!=r[0]:H.append(r[0])
            x+=r[1];m=m or r[2]
        return H,T,x,m,False
    n26=[1,5,8,11,14,19,23,26]
    for n in n26:
        g=new(f"?go={n}");c=g.evaluate("n=>CR.find(c=>c.n===n)",n);ok(g.inner_text("#s-welcome h1")==c["p"] and g.inner_text("#b-free")=="1분 해 보기" and "go=" not in g.url,f"받은 고민 {n} · 첫 화면",g.inner_text("#s-welcome"))
        g.evaluate(MK);g.click("#b-free");H,T,x,m,e=walk(g);s=g.evaluate("[S.nw.n,S.pp&&S.pp.k,S.pp&&S.pp.i,document.querySelector('.screen.on').id]")
        ok(e and T<100 and s==[1,c["k"],1,"s-home"] and m and "처음과 방금" in x and "undefined" not in x and "입을 크게" not in x,f"받은 고민 {n} · 끝까지 {T:.0f}초, 첫 칸",(s,H[-5:],T,m));ok(g.locator("#jl-b").is_visible() and not g.locator("#h-start").is_visible(),"마친 뒤 할 일은 ‘한마디 고르기’ 하나");g.context.close()
    g=new("?ask=2");q=g.evaluate("SHQ[2]");ok(g.inner_text("#s-welcome h1")==q,"받은 질문 · 첫 화면");g.evaluate(MK);g.click("#b-free");H,T,x,m,e=walk(g);ok(e and T<70 and m and "어느 쪽이 더 잘 들려요?" in x,f"받은 질문 · 끝까지 {T:.0f}초",(H,T,m));g.clock.run_for(500);ok(g.evaluate("[S.nw.n||0,document.querySelector('.screen.on').id]")==[0,"s-welcome"] and "어려워요" in g.inner_text("#s-welcome h1"),"질문을 마치면 내 고민을 고르는 첫 화면",g.inner_text("#s-welcome h1"));g.context.close()
    g=new("?go=99&ask=77");ok(g.inner_text("#b-free")=="다른 고민 찾기","없는 번호는 보통 첫 화면");g.context.close()
    g=new("?go=8",1);ok(g.locator("#sh-1").is_visible() and g.locator("#boot").count()==0,"쓰던 사람은 홈에서 받음");g.evaluate("closeSheet()");ok(g.evaluate("S.nw.n")==5,"기록 그대로")
    # 보내는 글과 주소
    g.evaluate("()=>{S.nw.d=today();ppStart('tr_19');jlN().i=7;save();show('s-home');renderHome();window.SENT=[];Object.defineProperty(navigator,'share',{value:async d=>{SENT.push(d)},configurable:true});window.matchMedia=()=>({matches:true,addEventListener(){}})}");g.clock.run_for(600);g.click("#sh-h");g.clock.run_for(400);g.click("#sh-g");g.click("#sh-q");g.clock.run_for(200);L=g.evaluate("SENT")
    ok(len(L)==2 and L[0]["url"]=="https://givercany.github.io/baeuda-speech/?go=19" and "거절" in L[0]["text"] and "?ask=" in L[1]["url"] and "하늘" not in json.dumps(L,ensure_ascii=False),"보내는 글과 주소 · 이름은 없음",L)
    g.evaluate("()=>{S.nw.d=addDays(today(),-1);save();renderHome()}");g.clock.run_for(500);ok(g.locator("#sh-h").count()==0 and g.locator("#h-start").is_visible(),"다음 날에는 시작 하나");g.context.close()
    for w,h in ((360,640),(320,568)):
        g=new("?go=22",0,None,w,h);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth&&document.documentElement.scrollHeight<=innerHeight*(innerHeight<600?1.08:1.05)"),f"받은 첫 화면 {w}×{h}",g.evaluate("[document.documentElement.scrollWidth,document.documentElement.scrollHeight]"));g.evaluate("()=>{"+OLD+";S.nw.d=today();show('s-home');renderHome();shOpen()}");g.clock.run_for(500);ok(g.evaluate("[...document.querySelectorAll('#sh-h,#h-start,.sh-b')].every(e=>e.scrollWidth<=e.clientWidth+1&&e.getBoundingClientRect().right<=innerWidth)"),f"보내기 단추 {w}×{h}");g.context.close()
    # 열리기 전에 누른 것 · 끊긴 채 열기 (진짜 시간)
    c=b.new_context(locale="ko-KR",viewport={"width":390,"height":780});g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.add_init_script("new MutationObserver((_,o)=>{const b=document.querySelector('#bt-4 b:last-child');if(b&&document.getElementById('bt-1')){o.disconnect();b.click()}}).observe(document,{childList:true,subtree:true})");g.goto(U)
    try:g.wait_for_selector("#dp h2",timeout=20000);z=g.inner_text("#dp h2")
    except Exception:z=""
    ok("누구 앞에서 가장 그래요?" in z,"열리기 전에 눌러도 이어짐",z)
    try:
        import time
        for _ in range(60):
            if g.evaluate("(async()=>{const r=await navigator.serviceWorker.getRegistration();if(!r||!r.active)return false;const c=await caches.open('baeuda-app');return !!await c.match(location.pathname.replace(/index\\.html$/,''))})()"):break
            time.sleep(.5)
        h=c.new_page();W.shutdown();W.server_close();h.goto(U+"?go=8");h.wait_for_function("!document.getElementById('boot')",timeout=20000);ok("머리가" in h.inner_text("#s-welcome h1"),"연결이 끊겨도 열림")
    except Exception as x:ok(False,"연결이 끊겨도 열림",str(x)[:200])
    c.close()
    # 카톡 같은 앱 안의 창 · 처음 온 사람만 밖에서 열고, 기록이 있으면 그대로
    src=open(os.path.join(R,PAGE),encoding="utf8").read();i=src.index("var IAB=");js=src[i:src.index("</script>",i)]
    def iab(ua,rec=None,href="https://x.io/a/?go=3"):
        return b_eval.evaluate("([js,ua,rec,href])=>{let to=null;const loc={get href(){return href},set href(v){to=v},replace(v){to=v}},mk=o=>({getItem:k=>o[k]||null,setItem(k,v){o[k]=v}});new Function('navigator','location','sessionStorage','localStorage',js)({userAgent:ua},loc,mk({}),mk(rec?{baeuda_daily_v1:JSON.stringify(rec)}:{}));return to}",[js,ua,rec,href])
    b_eval=b.new_page(locale="ko-KR");K="Mozilla/5.0 (iPhone) KAKAOTALK 10.0"
    ok(iab(K)=="kakaotalk://web/openExternal?url=https%3A%2F%2Fx.io%2Fa%2F%3Fgo%3D3","카톡 안에서는 밖에서 열기",iab(K));ok(iab(K,{"nw":{"n":3}}) is None,"카톡 안에 기록이 있으면 그대로");ok(iab("Mozilla/5.0 (Linux; Android 14) Chrome/120") is None,"보통 인터넷 앱은 그대로");ok("openExternalBrowser=1" in (iab("Mozilla/5.0 (iPhone) Line/13.0") or ""),"라인 안에서는 밖에서 열기")
    ok(all(k in src for k in ('property="og:title"','property="og:image"')) and os.path.getsize(os.path.join(R,"icons/og.jpg"))>9000,"링크 미리보기 글과 그림")
    ok(not E,"스크립트 오류 0",list(dict.fromkeys(E))[:4]);b.close()
print();print("✓ 친구에게 보내기 이상 없음" if not bad else f"✗ {len(bad)}건 "+" / ".join(bad[:5]));sys.exit(1 if bad else 0)
