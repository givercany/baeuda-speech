#!/usr/bin/env python3
# 첫 화면 · 고민을 누르면 바로 그 연습, 단추는 늘 하나, 네 탭이 같은 고민을 도와요 (68.0)
import os,sys,json,re
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
B="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'iv',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:9*n,pl:{c:{},b:{},star:9}};S.ppA=today()};"
H=";save();show('s-home');renderHome()"
MK="()=>{dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1);await dpWait(tk,900);const x=q||'네 제 생각은 그래요 왜냐하면 도움이 되기 때문이에요';return {db:-20,nf:-70,hf:-18,sg:[[0,1500]],a:900,b:2400,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[x,1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}};crSay=async(tk,t)=>dpWait(tk,600)}"
WALK="()=>{const e=document.getElementById('dp');if(!e)return null;const t=e.innerText,B=[...e.querySelectorAll('.dp-m button:not(:disabled)')].filter(x=>x.offsetParent&&!x.matches('.dp-okb,.nw-sk,.nw-lv,.fn-m,.fn-g,.nw-rep,.sel,.ok,#ct-go')&&!/듣기|다시 듣|목소리$|상담/.test(x.textContent));if(B.length&&!e.querySelector('.cr-l .sel'))B[0].click();return t}"
VIS="""()=>{const on=document.querySelector('.screen.on'),V=[...on.querySelectorAll('button')].filter(b=>b.offsetParent),go=V.filter(b=>{const c=getComputedStyle(b).backgroundColor.match(/\\d+/g).map(Number);return c[0]<200&&c[1]<120&&c[2]<90&&b.offsetWidth>90&&b.offsetHeight>40}),T=$('tabs'),tb=T&&T.offsetParent?T.getBoundingClientRect().top:innerHeight;return {go:go.map(b=>b.textContent.trim()),bot:go.length?Math.round(go[0].getBoundingClientRect().bottom-tb):0,over:document.documentElement.scrollWidth-innerWidth,t:on.innerText,n:V.length}}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(js="",W=390,HH=780,fz=0):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":HH});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.add_style_tag(content="*:not(#_a#_b),*:not(#_a#_b)::before,*:not(#_a#_b)::after{transition:none!important}");g.evaluate("()=>{"+(f"S.fz={fz};fzSet();" if fz else "")+js+"}");g.evaluate(MK);g.clock.run_for(700);return g
    # 1. 처음 온 사람 · 한 번 누르면 그 고민
    for W,HH,fz in((390,780,0),(320,568,0),(430,932,0),(360,740,2)):
        g=new("",W,HH,fz);v=g.evaluate(VIS);n=g.locator("#wl-t [data-hk]").count();ok(n==4 and v["over"]<=1 and "무엇이 가장 어려워요?" in v["t"],f"처음 화면 고민 넷 {W}",v);ok(g.evaluate("()=>[...document.querySelectorAll('#wl-t [data-hk]')].every(b=>b.getBoundingClientRect().bottom<=innerHeight)"),f"고민 넷이 한눈에 {W}")
        for i in range(4):
            q=g.locator("#wl-t [data-hk]").nth(i).inner_text().replace("\n"," ").strip();g.locator("#wl-t [data-hk]").nth(i).click();g.clock.run_for(600);T=g.inner_text("#dp");ok(q in T.replace("\n"," ") and g.locator("#dp .cr-l button").count()>=3,f"누르면 바로 알아보기 · {q}",T[:90]);g.evaluate("()=>{DP.fb=null;dpClose();S.pp=null;S.nw=undefined;save();show('s-welcome');nwWelcome()}");g.clock.run_for(300)
        g.context.close()
    g=new();g.click("#b-code");g.clock.run_for(300);ok(not g.locator("#wl-t").is_visible() and g.locator("#in-code").is_visible(),"수강 코드 넣을 때는 코드 칸만");g.click("#wl-nc");g.clock.run_for(300);ok(g.locator("#wl-t").is_visible() and g.locator("#b-free").is_visible(),"돌아오면 고민 넷");g.context.close()
    # 2. 다른 고민 찾기 · 내 말로 적어도
    g=new(B+"D(3)"+H);g.click("#hm-o");g.clock.run_for(300);n4=g.locator("#hm-r [data-hg]").count();K=set()
    for i in range(n4):
        g.locator("#hm-r [data-hg]").nth(i).click();g.clock.run_for(100);K|=set(g.evaluate("[...document.querySelectorAll('#hm-r [data-hk]')].map(b=>b.dataset.hk)"));g.click("#hm-m");g.clock.run_for(100)
    ok(n4==4 and len(K)==38,"그림 네 칸에서 고민 38개를 모두 고를 수 있음",(n4,len(K)))
    Q=json.load(open(os.path.join(R,"tools/worry.json")));Q=list(Q.items()) if isinstance(Q,dict) else Q
    r=g.evaluate("""Q=>{const q=$('hm-q'),o=[0,0,[]];for(const [t,a] of Q){const K=new Set((Array.isArray(a)?a:[a]).flatMap(k=>CRI[k]?[k]:CR.filter(c=>c.map.includes(k)).map(c=>c.k)));if(!K.size||wkHelp(t))continue;o[0]++;q.value=t;q.oninput();const L=[...document.querySelectorAll('#hm-r [data-hk]')].map(b=>b.dataset.hk);if(L.some(k=>K.has(k)))o[1]++;else o[2].push(t)}return o}""",Q);print(f"  내 말로 적은 {r[0]}개 가운데 {r[1]}개가 넷 안에");ok(r[1]>=r[0]*.8,"내 말로 적으면 고민이 나옴",r[2][:12])
    g.fill("#hm-q","죽고 싶어요");g.clock.run_for(200);ok("109" in g.inner_text("#hm-r"),"위험한 말에는 전화할 곳 먼저");g.click("#hm-x");g.clock.run_for(200);ok(g.locator("#hm-r [data-hp]").count()==3,"잘 모르겠으면 물음 하나 · 셋 가운데 고르기");g.locator("#hm-r [data-hp]").nth(1).click();g.clock.run_for(900);ok(g.evaluate("!!DP.el&&S.pp.k==='tr_14'"),"잘 모르겠어도 바로 시작");g.context.close()
    # 3. 언제 열어도 할 일은 하나
    C="jlN().c={d:today(),q:'말씀 고맙습니다. 오늘은 어렵습니다.',w:'부탁을 받았을 때',f:'화낼까 봐'};"
    ST={"연습 전":("D(8);ppStart('tr_19');S.pp.i=2;","오늘 연습 시작"),"한마디 고르기":("D(8);ppStart('tr_19');S.pp.i=3;S.nw.d=today();","한마디 고르기"),"말하고 오기":("D(8);ppStart('tr_19');S.pp.i=3;S.nw.d=today();"+C,"말하고 왔어요"),"다 함":("D(8);ppStart('tr_19');S.pp.i=3;jlN().i=7;S.nw.d=today();","친구에게 보내기")}
    for W,HH,fz in((390,780,0),(320,568,0),(360,740,2)):
        for k,(js,t) in ST.items():
            g=new(B+js+H,W,HH,fz);v=g.evaluate(VIS);ok(len(v["go"])==1 and v["go"][0].startswith(t),f"{k} · 큰 단추 하나 {W}",v["go"]);ok(v["over"]<=1 and v["bot"]<=(0 if k=="연습 전" and not fz else 40),f"{k} · 단추가 바로 보임 {W}",[v["over"],v["bot"]]);ok("할 일" in v["t"] and not re.search("undefined|null|NaN",v["t"]),f"{k} · 할 일이 적혀 있음 {W}",v["t"][:200]);g.context.close()
    # 4. 네 탭이 같은 고민 · 34개 모두
    g=new(B+"D(8)"+H);r=[];seen={}
    for k,q in g.evaluate("CR.map(c=>[c.k,c.p.replace(/\\s+/g,' ')])"):
        r+=g.evaluate("""k=>{const bad=[];S.libDone={};ppStart(k);save();for(let i=0;i<8;i++){S.pp.i=i;S.pp.c='bms'[i%3];const t=ppDo(S.pp);if(!t||t.length>62||/undefined|null/.test(t))bad.push(k+' 할 일 '+t)}S.pp.i=2;save();return bad}""",k)
        for t in("s-home","s-lib","s-practice","s-growth"):
            g.click(f'#tabs [data-tab="{t}"]');g.clock.run_for(120);x=g.evaluate("t=>{const h=document.querySelector('#'+t+' .hm1, #'+t+' .u-h');return h?h.innerText.replace(/\\s+/g,' '):''}",t)
            if q not in x:r.append(f"{k} {t} {x[:50]}")
            if t in("s-lib","s-practice"):
                a=g.evaluate("t=>{const h=document.querySelector('#'+t+' .u-h'),q=h.querySelector('h2').textContent;h.querySelector('.u-go').click();const o=!!DP.el;if(o){DP.fb=null;dpClose()}show(t);return [q,o]}",t);g.clock.run_for(60)
                if not a[1]:r.append(f"{k} {t} 안 열림")
                if t=="s-lib":
                    if a[0] in seen:r.append(f"같은 글 {a[0]} {k} {seen[a[0]]}")
                    seen[a[0]]=k
    ok(not r,"고민 38개 · 네 탭이 같은 고민을 도움",r[:8]);g.context.close()
    # 5. 하루가 끝까지 이어짐 · 고르기 → 연습 → 한마디 → 말하고 왔어요 → 내일
    def walk(g):
        T=""
        for _ in range(420):
            g.clock.run_for(900);r=g.evaluate(WALK)
            if r is None:return T
            T+="\n"+r
        return T+"\n못 끝남"
    g=new();g.locator("#wl-t [data-hk]").nth(3).click();T=walk(g);ok("못 끝남" not in T and g.evaluate("[S.nw.n,S.pp.k,S.pp.i]")==[1,"tr_19",1],"첫날을 끝까지",T[-200:])
    v=g.evaluate(VIS);ok(g.evaluate("document.querySelector('.screen.on').id")=="s-home" and len(v["go"])==1,"끝나면 첫 화면에 다음 할 일 하나",v["go"])
    if v["go"] and v["go"][0].startswith("한마디"):g.click("#jl-b");walk(g);v=g.evaluate(VIS)
    ok(v["go"]==["말하고 왔어요"],"고르면 ‘말하고 왔어요’",v["go"]);g.click("#jl-b");walk(g);v=g.evaluate(VIS);ok(g.evaluate("jlN().i")>=1 and "오늘 할 일을 다 했어요" in v["t"] and "내일 할 일" in v["t"],"말하고 오면 계단을 오르고, 내일 할 일이 보임",[g.evaluate("jlN().i"),v["t"][:200]])
    g.evaluate("()=>{const y=addDays(today(),-1);S.nw.d=y;S.nw.mi=null;S.pp.d=y;(S.nw.un||[]).forEach(u=>u.d=y);(S.ld.h||[]).forEach(x=>x.d=y);S.sessions.forEach(x=>x.date=y);save();show('s-home');renderHome()}");g.clock.run_for(500);v=g.evaluate(VIS);ok(len(v["go"])==1 and v["go"][0].startswith("오늘 연습 시작") and "싫은데 거절을 못 해요" in v["t"] and ("계단" in v["t"] or "번째" in v["t"]),"다음 날 같은 고민의 다음 칸",v["t"][:240])
    g.click("#hm-b");g.clock.run_for(300);g.locator("#hm-r [data-hg]").nth(0).click();g.clock.run_for(100);g.locator("#hm-r [data-hk]").nth(1).click();g.clock.run_for(600);ok(g.evaluate("!!DP.el&&S.pp.k!=='tr_19'"),"고민을 바꾸면 바로 새 고민으로");g.context.close()
    ok(not E,"오류 없음",E[:4]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
