#!/usr/bin/env python3
# 고객 의견 검수 (67.0) · 보내기, 어린이 정보 빼기, 서버 없을 때와 있을 때, 의견함, 표 넣기, 클로드에게 줄 글
import json,os,re,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
SET="""()=>{S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'cl',n:7,d:today(),al:'no',h:[[],[],[],[]],rl:[],un:[{k:'tr_19',d:today(),n:'거절'}],pl:{c:{},b:{},star:9}};S.pp={k:'tr_19',i:2,d:''};save();window.SH=[];window.OPN=[];Object.defineProperty(navigator,'share',{value:async o=>{SH.push(o.text)},configurable:true});Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{window.CB=t}},configurable:true});window.open=u=>{OPN.push(u);return {}};show('s-home');renderHome()}"""
WIDE="()=>{const e=document.getElementById('dp')||document.querySelector('.screen.on'),B=[];if(document.documentElement.scrollWidth>innerWidth+1)B.push('가로');const m=document.querySelector('#dp .dp-m');if(/undefined|NaN|\\[object/.test(e.innerText))B.push('이상한 글');for(const b of e.querySelectorAll('button')){const r=b.getBoundingClientRect();if(r.width&&(r.left<-1||r.right>innerWidth+1))B.push('버튼 잘림 '+b.textContent)}return B}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(W=390,H=780):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate(SET);g.clock.run_for(400);return g
    def flow(g,h,w,t,age=None,job=None,reply="",only=False):
        X=[];z=lambda:(g.clock.run_for(500),X.extend(g.evaluate(WIDE)))
        z();g.locator("#dp .cr-l button").nth(h).click();z();g.locator("#dp .cr-l button").nth(w).click();z();g.fill("#op-t",t);g.click("#op-n");z()
        g.click("#op-m") if age is None else g.locator("#op-a button").nth(age).click()
        z()
        if age!=0:  # 14살보다 어리면 하는 일과 연락처는 묻지도 않아요
            if reply:g.fill("#op-r",reply)
            if job is not None:g.locator("#op-j button").nth(job).click()
            z();g.click("#op-n");z()
        T=g.inner_text("#dp");g.click("#op-o" if only else "#op-y");z();return T,X
    M=[]
    for W,H in((390,780),(320,568),(430,932)):
        g=new(W,H);ok(g.locator("#op-h").count()==1,f"일곱째 날 첫 화면에서 물음 {W}");g.click("#op-h");T,X=flow(g,2,0,"거절 연습이 더 쉬웠으면 좋겠어요\n그림도요",3,2,"010-0000-0000");ok(not X,f"{W} 화면",X[:4]);ok("동의하고 보내기" in T and "1년 뒤" in T and "연락처" in T,"무엇을 왜 언제까지인지 보여 줌",T)
        g.click("#op-ka");g.clock.run_for(4000);m=g.evaluate("SH[0]");M.append(m);ok(m and "바라는 것 · 거절 연습이 더 쉬웠으면 좋겠어요 그림도요" in m and "나이 · 30대" in m and "하는 일 · 직장" in m and "하늘" not in m,"보내는 글",m);ok(g.evaluate("!document.getElementById('dp')") and g.locator("#op-h").count()==0,"보낸 뒤 첫 화면으로, 다시 묻지 않음");g.context.close()
    g=new();g.evaluate("void opGo()");T,X=flow(g,0,5,"좋아요",0,0);ok("의견만" in T and "동의하고" not in T,"14살보다 어리면 의견만",T);g.click("#op-fo");g.clock.run_for(300);m=g.evaluate("CB");ok("나이" not in m and "하는 일" not in m and "고민" not in m and re.search(r"\|\|\|\|#$",m),"어린이 정보는 글에 없음",m);ok(g.evaluate("OPN[0]")==g.evaluate("D3_FORM"),"신청서가 열림");g.context.close()
    g=new();g.evaluate("void opGo()");T,X=flow(g,1,2,"",4,3,only=True);m=g.inner_text("#dp");ok("하는 일" not in m,"의견만 보내기는 정보를 뺌",m[:200]);g.context.close()
    # 서버를 이어 붙였을 때 · 받은 척하는 서버로
    src=open(os.path.join(R,PAGE),encoding="utf8").read();sb=[];c=b.new_context(locale="ko-KR",viewport={"width":390,"height":780});g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]))
    if re.search(r'const SB_URL="https://[a-z]+\.supabase\.co",SB_KEY="sb_publishable_[^"]+";',src):
        g.route("https://app.test/**",lambda r:r.fulfill(body=re.sub(r'const SB_URL="[^"]*",SB_KEY="[^"]*";','const SB_URL="https://sb.test",SB_KEY="sb_publishable_x";',src),content_type="text/html; charset=utf-8") if r.request.url.endswith("/") else r.fulfill(status=404,body=""))
        g.route("https://sb.test/**",lambda r:(sb.append((r.request.url,r.request.post_data)),r.fulfill(status=201,body="",headers={"Access-Control-Allow-Origin":"*","Access-Control-Allow-Headers":"*"})))
        g.clock.install();g.goto("https://app.test/");g.clock.run_for(1500);g.evaluate(SET);g.evaluate("void opGo()");flow(g,1,3,"발음을 잘 못 들어요",2,1);g.clock.run_for(4000);P=[json.loads(d) for u,d in sb if u.endswith("/opinions") and d];ok(len(P)==1 and P[0]["helped"]==1 and P[0]["why"]==3 and P[0]["age"]==2 and P[0]["worry"]=="tr_19" and "name" not in P[0],"서버가 있으면 저절로 모임",P);ok(g.evaluate("!SH.length"),"서버가 있으면 보낼 곳을 안 물음")
        g.evaluate("()=>{S.nw.n=5;void sbAskP()}");g.clock.run_for(600);ok("이름 없이" in g.inner_text("#dp"),"느낌 모으기를 한 번 물음");g.locator("#dp .cr-l button").first.click();g.clock.run_for(600);g.evaluate("()=>{sbEvent('tr_19','h',null);sbLater()}");g.clock.run_for(9000);F=[json.loads(d) for u,d in sb if u.endswith("/fb_events") and d];ok(F and F[-1][-1]["prac"]=="tr_19" and set(F[-1][-1])=={"prac","feel","reason","prev_prac","prev_reason","app_v"},"느낌만 보냄",F);g.evaluate("()=>{S.sbOk=0;S.sbq=[];sbEvent('tr_01','e',null);sbLater()}");n=len(sb);g.clock.run_for(9000);ok(len(sb)==n,"싫다고 하면 안 보냄")
    else:ok(False,"보관함 주소가 없음")
    c.close()
    # 의견함
    g=new();n=g.evaluate("t=>opAdd(opRead(t))","\n".join(M)+"\n잡담\n"+M[0].replace("|2|0|","|1|1|").replace("쉬웠으면","재미있으면"));ok(n==2,"붙여 넣은 글에서 겹친 것을 빼고 넣음",n)
    csv='id,created_at,helped,why,txt,prac,worry,days,age,job,reply,app_v\n1,2026-12-29T01:00:00Z,2,3,"소리를, ""잘"" 못 들어요",tr_07,tr_07,9,2,1,,67.0\n2,2026-12-29T02:00:00Z,2,3,,tr_07,,,,,,67.0\n';n=g.evaluate("t=>opAdd(opRead(t))",csv);ok(n==2 and g.evaluate("S.opb.some(o=>o.t==='소리를, \"잘\" 못 들어요')"),"표 파일도 읽음",n)
    r=g.evaluate("opTop(S.opb).map(z=>[z.w,z.n,z.s])");ok(r[0][:2]==[3,2],"많고 힘든 것이 먼저",r);t=g.evaluate("opClaude()");ok("010" not in t and "소리 듣기 고치기 · 2명" in t.split("\n")[3],"클로드에게 줄 글에 연락처가 없음",t)
    for W,H in((390,780),(320,640)):
        g.set_viewport_size({"width":W,"height":H})
        for v in("","in","all"):g.evaluate("v=>{show('s-dir');opDir(v)}",v);g.clock.run_for(200);x=g.evaluate(WIDE);ok(not x,f"의견함 {v or '처음'} {W}",x)
    g.locator("#cr-dir [data-o]").first.click();g.clock.run_for(100);ok(g.evaluate("S.opb.filter(o=>o.ok).length")==1,"누르면 고쳤어요");g.evaluate("dirBack()");ok(g.locator("#op-in").count()==1,"뒤로 가면 의견함 처음")
    g.evaluate("()=>{show('s-growth');UGG='';nwGrow()}");g.clock.run_for(200);ok(g.locator("#op-go").count()==1 and g.locator("#op-go").is_visible(),"나의 성장에 의견 보내기");g.context.close()
    s=open(os.path.join(R,PAGE),encoding="utf8").read();ok(not re.search(r"sb_secret_|service_role|eyJhbGciOi",s),"앱에 비밀 열쇠가 없음")
    g=new();ok(not g.evaluate("sbReady()"),"검사할 때는 진짜 보관함에 보내지 않음");g.context.close()
    ok(not E,"오류 없음",E[:3]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
