#!/usr/bin/env python3
# 옛 화면이 남았는지 · 옛 실행 함수와 모든 연습을 직접 불러 보고, 여섯 가지 고객 상태로 단추를 눌러 돌아다녀요. 옛 화면이 한 번이라도 불리면 멈춰요
import re,os,sys,random
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BAD=[];N=int(os.environ.get("N","160"));PAGE=os.environ.get("PAGE","new.html")
def ok(c,t,x=""):print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
B="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'iv',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.ppA=today()};";H="save();show('s-home');renderHome()"
ST={"처음":"","이름만":B+H,"3일":B+"D(3);"+H,"8일":B+"D(8);"+H,"14일":B+"D(14);"+H,"20일":B+"D(20);ppStart('tr_19');S.pp.i=2;"+H,"오늘 마침":B+"D(14);S.nw.d=today();"+H,"디렉터":B+"D(8);"+H+";$('set-director').click()"}
OLD="s-run s-hello s-quiz s-baseline s-result".split()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=set()
    def new(js):
        cx=b.new_context(locale="ko-KR",viewport={"width":390,"height":780});cx.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){};window.open=()=>null");cx.route(re.compile("^https?:"),lambda r:r.fulfill(status=204));g=cx.new_page();g.on("dialog",lambda d:d.dismiss());g.on("pageerror",lambda e:E.add(str(e)[:160]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate("()=>{"+js+"}");g.clock.run_for(600);return g
    g=new(ST["8일"])
    r=g.evaluate("""async()=>{const bad=[];for(const p of PRAC){const n=OLDN;try{p.go()}catch(e){bad.push(p.k+' '+e.message)}if(OLDN!==n||!document.getElementById('dp'))bad.push(p.k);DP.fb=null;dpClose()}return [PRAC.length,bad]}""");ok(not r[1],f"연습 {r[0]}개가 모두 새 화면에서 열림",r[1][:6])
    r=g.evaluate("""()=>{const bad=[],F={runSpec:()=>runSpec(SPECS[0]),runRoutine:()=>runRoutine('full',5),mini:()=>runRoutine('mini',1),runSim:()=>runSim(Object.keys(SIMS)[0]),openSims,runPack:()=>runPack(Object.keys(PACKS)[0],0),openPacks,runCourse:()=>runCourse(COURSES[0].k),runSOS,startMy,showRx,runRx,realDone,d3Pick,showReport,openStrong,openEPreview,runWarm,ivOpen,libRun:()=>libRun(0),t3Run:()=>t3Run(T3[0]),prRead,baseDone,pwRunToday};for(const k in F){const n=OLDN;closeSheet();show('s-home');try{const q=F[k]();if(q&&q.catch)q.catch(()=>0)}catch(e){bad.push(k+' '+e.message)}if(OLDN!==n)bad.push(k+' 옛 화면');if(DP.el){DP.fb=null;dpClose()}closeSheet()}show('s-home');return bad}""");ok(not r,"옛 실행 함수가 모두 새 화면으로 감",r)
    r=g.evaluate("()=>{const o=[];for(const id of ['s-run','s-hello','s-quiz','s-baseline','s-result']){show(id);o.push(document.querySelector('.screen.on').id)}return o}");ok(all(x not in OLD for x in r),"옛 화면은 불러도 열리지 않음",r);g.context.close()
    for name,js in ST.items():
        g=new(js);random.seed(name);seen={};path=[];old=set();em=set();n=0
        for k in range(N):
            r=g.evaluate("()=>{const dp=document.getElementById('dp'),ov=$('ov').classList.contains('on')?$('ov'):null,on=document.querySelector('.screen.on'),top=dp||ov||on;const L=[...(dp||ov?top:document).querySelectorAll('button')].filter(e=>e.offsetParent&&!e.disabled&&!/기록 지우기|모두 지|삭제|내려받/.test(e.textContent)&&(dp||ov||e.closest('.screen.on,#tabs')));window.ZL=L;return [top.id,on.id,L.map(e=>(e.id+' '+e.textContent).trim().replace(/\\s+/g,' ').slice(0,26)),((top.querySelector('h1,h2,h3')||{}).textContent||'').trim().slice(0,20),OLDN,ov?[...ov.querySelectorAll('h2,button')].some(x=>/\\p{Extended_Pictographic}/u.test(x.textContent)):false,ov?[...ov.querySelectorAll('#ov-body>h2,#ov-body>p.big,#ov-body>p.sub')].filter(x=>x.offsetParent&&getComputedStyle(x).textAlign!=='center').length:0]}")
            if r[4] or r[1] in OLD:old.add(" > ".join(path[-4:]))
            if r[5]:em.add("이모지 "+r[3])
            if r[6]:em.add("가운데 맞춤 아님 "+r[3])
            if r[4] or r[1] in OLD or not r[2] or len(path)>12:g.context.close();g=new(js);path=[];continue
            w=[1/(1+seen.get((r[0],r[3] if r[0]!="dp" else "",x),0))**2 for x in r[2]];i=random.choices(range(len(w)),w)[0];x=r[2][i];q=(r[0],r[3] if r[0]!="dp" else "",x);seen[q]=seen.get(q,0)+1;path.append(x);g.evaluate("i=>{ZL[i].click()}",i);g.clock.run_for(500)
        ok(not old and not em,f"{name} · 단추 {len(seen)}가지",(list(old)[:3],list(em)[:4]));g.context.close()
    ok(not E,"스크립트 오류 0",list(E)[:4]);b.close()
print("\n"+("✓ 옛 화면 없음" if not BAD else f"✗ {len(BAD)}건"));sys.exit(bool(BAD))
