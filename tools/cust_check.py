#!/usr/bin/env python3
# 고객이 쓰는 길 검수 (61.0) · python3 tools/cust_check.py
# 고민 찾기, 조용히 하기, 이어서 하기, 쉬었다 온 날, 수강 코드 화면, 연습량, 금지된 말
import json,os,re,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"));c or BAD.append(t)
H=open(os.path.join(R,PAGE),encoding="utf8").read()
for w in ("80%가 첫","받어요","말해야 어요","먼저 묻어요","송장 자세","민지"):ok(w not in re.sub(r"const TXR=.*","",H),f"‘{w}’ 없음")
ST="()=>{S.name='';S.ppA=today();S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'iv',n:4,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:0}};save();show('s-home');renderHome()}"
NX="()=>{const n=document.querySelector('#dp .nw-n');n&&n.click()}"
TX="()=>{const e=document.getElementById('dp')||document.querySelector('.screen.on');return e.innerText}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"])
    E=[]
    def new(first=False,W=390,HH=780):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":HH});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:160]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500)
        if not first:g.evaluate(ST);g.clock.run_for(300)
        return g
    # 1. 고민 찾기
    g=new();Q=json.load(open(os.path.join(R,"tools","worry.json"),encoding="utf8"));a=t=0;miss=[]
    DM=g.evaluate("typeof DUPM==='undefined'?{}:DUPM")
    for q,e in Q:
        e={DM.get(x,x) for x in e}
        r=g.evaluate("q=>wkPrac(q).slice(0,3).map(x=>x.k)",q);a+=bool(r) and r[0] in e
        if any(x in e for x in r):t+=1
        else:miss.append((q,r))
    print(f"  고민 {len(Q)}개 · 첫째가 맞음 {a} · 셋 안에 {t}");ok(t>=len(Q)-3,"고민마다 맞는 연습",miss[:5]);ok(a>=len(Q)*.92,"첫째 연습이 맞음",a)
    for q,n in (("죽고 싶어요","109"),("맞고 있어요","112"),("왕따 당하고 있어요","117")):ok((g.evaluate("q=>(wkHelp(q)||[])[1]",q))==n,f"‘{q}’는 {n}")
    for q in ("심장이 너무 빨리 뛰어요",):ok("tr_10" not in g.evaluate("q=>wkPrac(q).slice(0,2).map(x=>x.k)",q),"심장이 빠른 것은 말 빠르기가 아님")
    ok(all(g.evaluate("ks=>ks.every(k=>wkP(k))",v) for v in g.evaluate("Object.values(WKX)")),"큰 갈래의 연습이 모두 있음")
    g.evaluate("()=>{show('s-practice');UPG='my';UPC='';nwPrac()}");g.clock.run_for(400)
    for q in ("인기 많아지고 싶어요","ㅋㅋㅋ","치매"):
        g.fill("#wk-q",q);g.clock.run_for(300);ok(g.locator("#wk-r button").count()>=4,f"‘{q}’도 막다른 길이 아님")
    g.fill("#wk-q","거절을 못해요");g.clock.run_for(200);g.click("[data-no]");g.clock.run_for(300);ok(g.locator("[data-x]").count()==4,"찾던 게 아니면 네 갈래");g.locator("[data-x]").nth(3).click();g.clock.run_for(300);ok(g.locator("#wk-r [data-w]").count()==4,"갈래마다 연습 네 가지");g.locator("#wk-r [data-w]").nth(1).click();g.clock.run_for(400);ok(g.locator("#pp-s").count()==1,"고민을 누르면 끝까지 풀기를 물음");g.click("#pp-o");g.clock.run_for(1200);ok(g.evaluate("!!document.getElementById('dp')"),"누르면 연습이 열림");ok(g.evaluate("(S.wkd||[])[0]")=="tr_19","고른 고민을 다음 매일 연습에 씀");ok("인기" not in g.evaluate("JSON.stringify(localStorage)"),"적은 말은 저장하지 않음");g.context.close()
    # 2. 조용히 하기 · 누르지 않아도 끝까지
    g=new();g.click("#h-start");g.clock.run_for(3000);ok(g.locator("#dp button",has_text="조용히 하기").count()==1,"첫 단계에 ‘조용히 하기’");g.locator("#dp button",has_text="조용히 하기").click();g.clock.run_for(400);seen=set();end=False
    for i in range(700):
        g.clock.run_for(900);r=g.evaluate("()=>{const e=document.getElementById('dp');if(!e)return null;const B=[...e.querySelectorAll('.nw-gd button:not(:disabled),.pl-c button:not(:disabled),.cr-l button:not(:disabled),.sn-g button:not(:disabled)')].filter(b=>b.offsetParent);if(B.length&&!e.querySelector('.fn-f'))B[Math.floor(Math.random()*B.length)].click();return [e.innerText,!!e.querySelector('.fn-f'),e.scrollWidth-e.clientWidth]}")
        if r is None:break
        for m in re.findall(r"[^\n]*(?:소리 내어 (?:읽|말|대답)|듣고 있어요|소리가 안 (?:잡|들))[^\n]*",r[0]):seen.add(m)
        if r[1]:end=True;break
    ok(end,"조용히 하기로 끝까지 감");ok(not seen,"조용히 하기에 ‘소리 내어’ 없음",list(seen)[:4]);g.context.close()
    # 3. 이어서 하기
    g=new();g.click("#h-start");g.clock.run_for(1500)
    for i in range(80):
        g.evaluate(NX);g.clock.run_for(500)
        if g.evaluate("S.nw.mi?S.nw.mi.i:0")>=9:break
    g.reload();g.clock.run_for(1800);ok("이어서 하기" in g.inner_text("#h-start"),"닫혔다 열면 ‘이어서 하기’",g.inner_text("#h-start"));g.click("#h-start");g.clock.run_for(3000);x=g.evaluate(TX);ok("✓\n나만 그래?" in x and g.evaluate("document.querySelector('#dp .nw-st .n b').textContent")!="나만 그래?" and g.evaluate("(S.nw.mi||{}).i")>=5 and "두 팔을 넓게" not in x,"하던 묶음부터 시작",x[:120]);g.evaluate("()=>{S.nw.mi.t-=3*36e5;save();DP.fb=null;dpClose();show('s-home');renderHome()}");g.clock.run_for(300);ok("이어서" not in g.inner_text("#h-start"),"오래 지나면 처음부터");g.context.close()
    # 4. 쉬었다 온 날
    g=new();L=g.evaluate("()=>{const o=[];for(const [n,d] of [[12,1],[12,6],[12,30]]){S.nw.n=n;S.nw.d=addDays(today(),-d);delete S.nw.bk;o.push(nwStg())}return o}");ok(L==[5,1,0],"오래 쉬면 가볍게",L)
    A=[]
    for n,am in ((0,0),(4,0),(8,0),(12,0),(12,2)):
        g.evaluate("([n,am])=>{S.nw.n=n;S.nw.am=am;S.nw.d=addDays(today(),-1);nwAmt()}",[n,am]);g.clock.run_for(300);z=g.evaluate("()=>[...document.querySelectorAll('.nw-am small')].map(x=>x.textContent)");A.append(len(z)==len(set(z)) and g.locator(".nw-am button.on").count()==1);g.evaluate("closeSheet()");g.clock.run_for(300)
    ok(all(A),"연습량에 같은 것이 둘 없음",A);g.context.close()
    # 5. 처음 온 날 · 수강 코드 화면과 끝 질문
    g=new(True);z=g.locator("#b-code")
    if z.count() and z.is_visible():
        z.click();g.clock.run_for(300);ok(g.locator("#wl-nc").is_visible(),"수강 코드 화면에서 나올 수 있음");g.click("#wl-nc");g.clock.run_for(800)
    g.context.close();g=new();g.evaluate("()=>{S.nw={n:0,d:'',al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:0}};save();renderHome();void dpStart()}");g.clock.run_for(1200)
    for i in range(120):
        g.evaluate(NX);g.clock.run_for(500)
        if g.evaluate("!!document.querySelector('#dp .fn-f')"):break
    g.clock.run_for(500);g.evaluate("()=>document.querySelector('.fn-f button:nth-child(2)').click()");g.clock.run_for(2500)
    for i in range(4):
        x=g.evaluate(TX)
        if "언제 말하기가" in x:break
        g.evaluate("()=>{const e=document.querySelector('#dp');const B=e?[...e.querySelectorAll('button')].filter(b=>b.offsetParent&&/좋아요|다음/.test(b.textContent)):[];B[0]&&B[0].click()}");g.clock.run_for(2500)
    ok("언제 말하기가" in g.evaluate(TX),"첫날 끝에 한 번 물어봄",g.evaluate(TX)[:80]);g.context.close()
    ok(not E,"스크립트 오류 0",E[:3]);b.close()
print("\n"+("✓ 고객이 쓰는 길 이상 없음" if not BAD else f"✗ {len(BAD)}건"));sys.exit(bool(BAD))
