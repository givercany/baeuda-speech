# 하루 전체가 내 고민인지 확인 · 고민 26개 하루씩, 첫날 두 번 눌러 시작, 말하고 왔어요, 같은 고민 합치기
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","index.html");bad=[];OV=set()
S0,SN=map(int,(sys.argv[1] if len(sys.argv)>1 else "0/1").split("/"));at=lambda n:SN==1 or S0==n%SN  # 여덟 조각으로 나눠 돌려요
if "const FCM=" not in open(os.path.join(R,PAGE),encoding="utf8").read():print("고민 집중 없음 · 건너뜀");sys.exit(0)
def ok(c,n,x=""):
    print(("  ✓ " if c else "✗ ")+n,"" if c else x)
    if not c:bad.append(n)
MK="()=>{B3.ok&&(B3.stop?B3.stop():0);dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1);await dpWait(tk,900);const x=q||'네 제 생각은 그래요 왜냐하면 도움이 되기 때문이에요';return {db:-20,nf:-70,hf:-18,sg:[[0,1500]],a:900,b:2400,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[x,1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}};crSay=async(tk,t)=>dpWait(tk,600)}"
ST="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'iv',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:9*n,v0:addDays(today(),-n),pl:{c:{},b:{},star:9}}};"
STEP="""P=>{const e=document.getElementById('dp');if(!e)return null;const B=[...e.querySelectorAll('.dp-m button:not(:disabled)')].filter(x=>x.offsetParent&&!x.matches('.dp-okb,.nw-sk,.nw-lv,.fn-m,.fn-g,.nw-rep,.sel,.ok')&&!/듣기|다시 듣|목소리$|상담/.test(x.textContent)),h=(e.querySelector('h2')||e.querySelector('.nw-in b')||{}).textContent||'',t=e.innerText,fn=!!e.querySelector('.fn-f');if(B.length&&!e.querySelector('.cr-l .sel')){const i=P&&P.length?P.shift():null;window._p=P;(i!==null&&B[i]||B[Math.floor(Math.random()*B.length)]).click()}return [h.trim(),t,fn,e.scrollWidth-e.clientWidth>1?[...e.querySelectorAll('*')].filter(x=>!x.matches('.nw-c')&&x.getBoundingClientRect().right>innerWidth+1).map(x=>x.tagName+'.'+x.className+' '+Math.round(x.getBoundingClientRect().right)).slice(0,4).join(' / '):'',i0()]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    c=b.new_context(locale="ko-KR",viewport={"width":390,"height":780});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
    SL="()=>{window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),150);window.cancelAnimationFrame=i=>clearTimeout(i)}"  # 그림은 드문드문 · 점검만 빠르게
    def new(st=""):
        g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.on("console",lambda m:E.append(m.text[:200]) if m.type=="error" and "ERR_" not in m.text and "CORS" not in m.text and "Failed to load" not in m.text else None);g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.evaluate("localStorage.clear()");g.reload();g.evaluate(SL);g.clock.run_for(1500);g.evaluate("()=>{window.i0=()=>S.pp?S.pp.i:-1;"+st+"}");g.evaluate(MK);g.clock.run_for(400);return g
    def walk(g,picks=None,cap=420):
        H=[];T=0;txt="";picks=list(picks or [])
        for k in range(cap):
            g.clock.run_for(900);T+=.9;r=g.evaluate("P=>{window._p=P;const f="+STEP+";const r=f(P);return r?[...r,window._p]:null}",picks)
            if r is None:return H,T,txt,True
            picks=r[5]
            if not H or H[-1][0]!=r[0]:H.append((r[0],round(T)))
            txt+="\n"+r[1]
            if r[3]:OV.add(r[0]+" → "+r[3])
        return H,T,txt,False
    # 1. 첫날 · 두 번 누르면 내 고민부터
    for w in range(6):
        if not at(w):continue
        g=new();f=g.evaluate("w=>{if(w)nwS().w=['pt','iv','nw','cl','ph','gr'][w];nwWelcome();const b=document.querySelector('#wl-t [data-hk]');b.click();return CRI[b.dataset.hk].p}",w);H,T,x,end=walk(g,[]);k=g.evaluate("S.pp&&S.pp.k");n=[h for h,_ in H]
        ok(end and f in x and "나를 알아봤어요" in x and k,f"첫날 {w+1}번째 상황 · 고민을 한 번 누르면 바로 시작해 끝까지 감 {T:.0f}초",H[-6:]);ok(g.evaluate("S.pp&&S.pp.i===1&&nwS().n===1"),"첫 칸이 채워짐",g.evaluate("JSON.stringify([S.pp,S.nw.n])"))
        ok(not any(z in x for z in ("undefined","NaN","null")),"이상한 글 없음");g.close()
    if at(6):g=new();g.evaluate("()=>{document.getElementById('b-free').click();document.getElementById('hm-x').click()}");H,T,x,end=walk(g,[]);ok(end and g.evaluate("!S.pp||!S.pp.k||S.pp.i>=0"),"‘잘 모르겠어요’도 끝까지 감",H[-5:]);g.close()
    # 2. 고민마다 하루 · 처음부터 끝까지
    g=new("("+"()=>{"+ST+"D(3)})()");KS=g.evaluate("CR.map(c=>c.k)");ok(len(KS)==38,"고민 38개")
    r=g.evaluate("""()=>{const bad=[],D0=addDays(today(),-1);let c=0;for(const k of CR.map(c=>c.k))for(let i=0;i<7;i++)for(const n of [1,4,9,20,45]){S.nw.n=n;S.nw.d=D0;ppStart(k);S.pp.i=i;S.pp.c="s";try{const L=nwPlan(),id=nwId(),q=DP.ppq,a=crAmt(nwStg());c++;if(!L.length||L.some(x=>typeof x.run!=="function"))bad.push(k+i+"빈 계획");if(!/^나는 .+ 사람이다\\.$/.test(id))bad.push(k+" "+id);if(!q||q.length!==2)bad.push(k+" 써 볼 말");if(!(a[0]>=2&&a[0]<=15))bad.push(k+" "+a)}catch(e){bad.push(k+i+" "+e.message)}}return [c,bad.slice(0,8)]}""");ok(not r[1],f"계획 {r[0]}가지 모두 만들어짐",r[1])
    ok(g.evaluate("Object.values(FCM).every(f=>PLR[f[0]]&&PLR[f[1]]&&f[3].every(k=>[...EMO,...GRD].some(x=>x.k===k)))"),"고민마다 놀이와 마음 연습이 있음");g.close()
    for z,k in enumerate(KS):
        if z%SN!=S0:continue
        i=(z*3)%7;g=new("("+"()=>{"+ST+f"D({3+z%20});ppStart('{k}');S.pp.i={i};S.pp.c='{'bms'[z%3]}';save();show('s-home');renderHome()"+"})()");g.evaluate("()=>{void dpStart()}");H,T,x,end=walk(g);P=g.evaluate("[S.pp&&S.pp.i,(S.ppD||[]).length,S.nw.d===today()]")
        ok(end and P[2] and (P[0]==i+1 or i==6) and not any(q in x for q in ("undefined","NaN")),f"{k} {i+1}째 날 끝까지 {T:.0f}초",(H[-4:],P));g.close()
    # 3. 말하고 왔어요 · 준비 없이 바로, 고르는 것마다 끝까지
    for a in range(3):
        for q in range(4 if a else 1):
            if not at(a*4+q):continue
            g=new("("+"()=>{"+ST+"D(5);save();show('s-home');renderHome()})()");g.evaluate("()=>uGo(AFO())");H,T,x,end=walk(g,[0,a,q]);n=[h for h,_ in H]
            ok(end and T<110 and "두 팔을 넓게" not in "".join(n[:2]) and "방금 말할 때 어땠어요?" in n[:3],f"말하고 왔어요 {a+1}-{q+1} · {T:.0f}초",H);g.close()
    # 4. 같은 고민은 하나로 · 병원이 먼저인 말
    g=new("("+"()=>{"+ST+"D(5)})()")
    ok(not g.evaluate("Object.entries(DUPM).filter(([a,b])=>!PRAC.some(p=>p.k===a)||!(CRI[b]||PRAC.some(p=>p.k===b))||DUPM[b]).map(String)"),"합친 고민의 대표가 모두 있음",g.evaluate("Object.entries(DUPM).filter(([a,b])=>!PRAC.some(p=>p.k===a)||!(CRI[b]||PRAC.some(p=>p.k===b))||DUPM[b]).map(String)"))
    ok(g.evaluate("PRAC.every(p=>!wkPrac(p.prob||p.name).slice(0,6).some(x=>DUPM[x.k]))"),"찾기에 같은 고민이 두 번 나오지 않음")
    L=g.evaluate("(()=>{const m={};PRAC.filter(p=>!DUPM[p.k]).forEach(p=>{const t=(p.prob||'').replace(/[^가-힣]/g,'');if(t)(m[t]=m[t]||[]).push(p.k)});return Object.values(m).filter(a=>a.length>1)})()");ok(not L,"목록에 글이 똑같은 고민 없음",L)
    for q in ("갑자기 말이 어눌해졌어요","한쪽 얼굴이 마비된 것 같아요"):ok(g.evaluate("q=>(wkHelp(q)||[])[1]",q)=="119",f"‘{q}’는 119")
    for W,HH in ((390,780),(360,640),(320,568)):
        g.set_viewport_size({"width":W,"height":HH});g.evaluate("()=>{ppStart('tr_13');show('s-home');renderHome()}");g.clock.run_for(900);z=g.evaluate("(()=>{const h=document.documentElement;return [h.scrollWidth-innerWidth,h.scrollHeight/innerHeight]})()");ok(z[0]<=0 and z[1]<(1.4 if HH<600 else 1.2 if HH<700 else 1.06),f"첫 화면 {W}×{HH}",z)
        g.evaluate("()=>{show('s-practice');UPG='my';UPC='';UPS='';nwPrac();$('my-mo').click()}");g.clock.run_for(500);ok(g.locator("#af-go").is_visible() and g.evaluate("document.documentElement.scrollWidth<=innerWidth"),f"고민 찾기 {W}×{HH} · 말하고 왔어요 단추",g.evaluate("document.documentElement.scrollHeight/innerHeight"))
    ok(not OV,"가로 넘침 없음",sorted(OV)[:6])
    ok(not E,"스크립트 오류 0",list(dict.fromkeys(E))[:4]);b.close()
print();print("✓ 하루 전체가 내 고민 · 이상 없음" if not bad else f"✗ {len(bad)}건 "+" / ".join(bad[:5]));sys.exit(1 if bad else 0)
