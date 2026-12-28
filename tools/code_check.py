#!/usr/bin/env python3
# 기간 수강 코드 검수 · 진짜 코드는 여기에 적지 않아요. 시험 코드를 잠깐 넣어서 봐요. 진짜 코드는 CODES="코드=달수,..." 로 따로 봐요
import os,sys,datetime
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BAD=[]
C=[x.split("=") for x in os.environ.get("CODES","시험하나=1,시험셋=3,시험열둘=12").split(",")];REAL="CODES" in os.environ
def ok(c,t,x=""):
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(d,W=360,H=640,st=""):
        cx=b.new_context(locale="ko-KR",viewport={"width":W,"height":H},timezone_id="Asia/Seoul");cx.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=cx.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install(time=datetime.datetime.fromisoformat(d+"T10:00:00+09:00"));g.goto("file://"+os.path.join(R,"new.html"));g.clock.run_for(1500)
        if not REAL:g.evaluate("L=>L.forEach(([c,m])=>CDP[cdH('baeuda·'+c)]=+m)",C)
        if st:g.evaluate(st);g.clock.run_for(400)
        return g
    def login(g,name,code):
        g.click("#b-code");g.clock.run_for(300);g.fill("#in-name",name);g.fill("#in-code",code);g.click("#b-login");g.clock.run_for(600)
    scr="document.querySelector('.screen.on').id";HOME="()=>{S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'iv',n:4,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:0}};S.ppA=today();save();show('s-home');renderHome()}"
    EX={1:"2027-01-27",3:"2027-03-27",12:"2027-12-27"}
    for c,m in C:
        for v in (c," "+" ".join(c)+" "):
            g=new("2026-12-27");login(g,"하늘",v);r=g.evaluate("[S.cp&&S.cp.e,S.name,!!S.code]");x=g.inner_text("#ov");ok(r==[EX[int(m)],"하늘",True] and g.evaluate(scr)=="s-home",f"{m}달 코드 → {EX[int(m)]}까지"+("" if v==c else " (띄어 써도)"),r)
            ok(EX[int(m)].split("-")[0]+"년" in x,"끝나는 날을 보여 줌",x);g.click("#cd-ok");g.clock.run_for(300);ok(not g.evaluate("$('ov').classList.contains('on')"),"‘좋아요’로 닫힘");g.context.close()
    g=new("2026-12-27")
    for d,n,e in (("2027-01-31",1,"2027-02-28"),("2028-01-31",1,"2028-02-29"),("2028-02-29",12,"2029-02-28"),("2026-11-30",3,"2027-02-28"),("2026-12-31",1,"2027-01-31"),("2026-10-15",3,"2027-01-15")):r=g.evaluate("([d,n])=>cdAdd(d,n)",[d,n]);ok(r==e,f"{d} + {n}달 = {e}",r)
    login(g,"하늘","틀린코드");ok(g.locator("#code-err").is_visible() and g.evaluate(scr)=="s-welcome","틀린 코드는 안내만");g.fill("#in-name","");g.fill("#in-code",C[0][0]);g.click("#b-login");ok(g.evaluate("!S.cp") and "이름" in g.inner_text("#code-err"),"이름이 없으면 먼저 물음");g.fill("#in-name","하늘");g.fill("#in-code","77777");g.click("#b-login");g.clock.run_for(500);ok(g.evaluate(scr)=="s-home" and g.evaluate("!S.cp&&S.code==='77777'"),"전에 쓰던 코드도 그대로");g.context.close()
    # 쓰던 사람이 설정에서 넣기 · 늘리기 · 끝나기
    g=new("2026-12-27",st=HOME);g.evaluate("()=>{document.querySelector('#tabs [data-tab=\"s-growth\"]').click()}");g.clock.run_for(300);g.click("#ug-s");g.clock.run_for(300);ok("수강 코드 넣기" in g.inner_text("#set-code"),"설정에 ‘수강 코드 넣기’");g.click("#set-code");g.clock.run_for(200)
    g.click("#cd-go");ok("적어 주세요" in g.inner_text("#cd-er"),"빈칸 안내");g.fill("#cd-in","아무거나");g.click("#cd-go");ok("다시 확인" in g.inner_text("#cd-er"),"틀린 코드 안내");g.fill("#cd-in",C[0][0]);g.click("#cd-go");g.clock.run_for(200);ok(g.evaluate("S.cp.e")=="2027-01-27","설정에서 넣기");g.click("#cd-ok");g.clock.run_for(200);ok("2027년 1월 27일까지" in g.inner_text("#set-code"),"설정에 끝나는 날");n=g.evaluate("S.nw.n")
    g.click("#set-code");g.fill("#cd-in",C[0][0]);g.click("#cd-go");g.clock.run_for(200);ok(g.evaluate("S.cp.e")=="2027-01-27" and "이미" in g.inner_text("#ov"),"같은 날 두 번 눌러도 한 번만");g.click("#cd-ok");g.click("#set-code");g.fill("#cd-in",C[1][0]);g.click("#cd-go");g.clock.run_for(200);ok(g.evaluate("S.cp.e")=="2027-04-27" and "늘렸어요" in g.inner_text("#ov"),"새 코드는 뒤에 이어 붙음",g.evaluate("S.cp.e"));g.click("#cd-ok")
    g.evaluate("()=>{S.cp.e='2026-12-27';save();show('s-home')}");g.clock.run_for(900);ok(not g.evaluate("$('ov').classList.contains('on')"),"마지막 날까지는 그대로");g.evaluate("()=>{S.cp.e='2026-12-26';save();show('s-home')}");g.clock.run_for(900);ok("끝났어요" in g.inner_text("#ov") and g.evaluate("!S.cp&&S.code===''") and g.evaluate("S.nw.n")==n,"끝나면 한 번 알리고 기록은 그대로");g.click("#cd-a");g.clock.run_for(200);ok(g.locator("#cd-in").is_visible(),"바로 새 코드 넣기");g.click("#cd-no");g.evaluate("()=>show('s-home')");g.clock.run_for(900);ok(not g.evaluate("$('ov').classList.contains('on')"),"두 번 알리지 않음");g.evaluate("()=>{void dpStart()}");g.clock.run_for(1200);ok(g.evaluate("!!DP.el"),"끝난 뒤에도 연습이 열림");g.context.close()
    for W,H in ((320,568),(390,780)):
        g=new("2026-12-27",W,H,HOME);g.evaluate("cdSheet()");g.clock.run_for(300);g.evaluate("()=>{for(const a of document.getAnimations())try{a.finish()}catch(_){}}");r=g.evaluate("[document.documentElement.scrollWidth-innerWidth,$('ov-body').scrollWidth-$('ov-body').clientWidth,$('cd-no').getBoundingClientRect().bottom<=innerHeight]");ok(r[0]<=1 and r[1]<=1 and r[2],f"{W}×{H} 화면에 맞음",r);g.context.close()
    g=new("2026-12-27",st=HOME);g.clock.run_for(1500);g.evaluate("()=>{const D=Object.getOwnPropertyDescriptor(Element.prototype,'innerHTML');window.ZN=0;Object.defineProperty(Element.prototype,'innerHTML',{get:D.get,set(v){if(/^(u-gr|u-pr)$/.test(this.id)||/\\b(u-gr|u-pr)\\b/.test(this.className))ZN++;D.set.call(this,v)}})}")
    for t in ("s-growth","s-practice"):g.evaluate("t=>{window.ZN=0;document.querySelector(`#tabs [data-tab=\"${t}\"]`).click()}",t);g.clock.run_for(2500);r=g.evaluate("ZN");ok(r==1,f"{t} 탭은 한 번만 그림",r)
    g.context.close();ok(not E,"스크립트 오류 0",E[:3]);b.close()
print("\n"+("✓ 기간 코드 이상 없음" if not BAD else f"✗ {len(BAD)}건"));sys.exit(bool(BAD))
