#!/usr/bin/env python3
# 나를 알아봐요 · 고민마다 끝까지 알아보고 맞는 훈련으로, 수업 숙제와 연습 요약이 오가고, 탭마다 할 일이 보여요 (70.0)
import os,sys,json,re,random
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
B="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'iv',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:9*n,pl:{c:{},b:{},star:9}};S.ppA=today()};"
HM=";save();show('s-home');renderHome()"
MK="()=>{dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1);await dpWait(tk,900);const x=q||'네 제 생각은 그래요 왜냐하면 도움이 되기 때문이에요';return {db:-20,nf:-70,hf:-18,sg:[[0,1500]],a:900,b:2400,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[x,1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}};crSay=async(tk,t)=>dpWait(tk,600)}"
WALK="()=>{const e=document.getElementById('dp');if(!e)return null;const t=e.innerText,B=[...e.querySelectorAll('.dp-m button:not(:disabled)')].filter(x=>x.offsetParent&&!x.matches('.dp-okb,.nw-sk,.nw-lv,.fn-m,.fn-g,.nw-rep,.sel,.ok,#ct-go')&&!/듣기|다시 듣|목소리$|상담/.test(x.textContent));if(B.length&&!e.querySelector('.cr-l .sel'))B[(window._w=(window._w||0)+1)%(e.querySelector('.pl-c,.sn-g')?B.length:1)].click();return t}"
VIS="""()=>{const on=document.querySelector('.screen.on'),V=[...on.querySelectorAll('button')].filter(b=>b.offsetParent),go=V.filter(b=>{const c=getComputedStyle(b).backgroundColor.match(/\\d+/g).map(Number);return c[0]<200&&c[1]<120&&c[2]<90&&b.offsetWidth>90&&b.offsetHeight>40}),T=$('tabs'),tb=T&&T.offsetParent?T.getBoundingClientRect().top:innerHeight;return {go:go.map(b=>b.textContent.trim()),bot:go.length?Math.round(go[0].getBoundingClientRect().bottom-tb):0,over:document.documentElement.scrollWidth-innerWidth,t:on.innerText,n:V.length}}"""
ST="()=>{const e=document.getElementById('dp');if(!e)return null;const m=e.querySelector('.dp-m'),B=[...e.querySelectorAll('.cr-l button')];return {t:e.innerText,n:B.length,sel:!!e.querySelector('.cr-l .sel'),over:Math.max(m.scrollHeight-m.clientHeight,m.scrollWidth-m.clientWidth),cut:B.filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent),lt:[...e.querySelectorAll('[data-lt]')].map(b=>b.textContent),im:[...e.querySelectorAll('.dp-m img')].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src)}}"
def dx(g,pick,me=0,see=None):
    """고민을 누른 뒤 첫날 연습이 시작될 때까지(결과에서 ‘맞아요’를 누르면 바로 시작 · 76.0) · 고른 순서와 지나간 화면"""
    H=[]
    for _ in range(90):
        g.clock.run_for(400);v=g.evaluate(ST)
        if v is None:return H
        h=v["t"]
        if "분 남음" in h:
            if see:see(g)
            return H
        if not H or H[-1]["t"]!=h:H.append(v)
        if any("첫 연습 시작" in x or "내일부터" in x for x in v["lt"]):
            if see:see(g)
            return H
        if v["n"] and not v["sel"]:g.evaluate("i=>document.querySelectorAll('#dp .cr-l button')[i].click()",min(v["n"]-1,pick.pop(0) if pick else 0))
        elif "맞아요" in v["lt"]:
            if me:g.evaluate("()=>document.querySelector('#dp [data-lt=\"1\"]').click()");me=0
            else:g.evaluate("()=>document.querySelector('#dp [data-lt=\"0\"]').click()")
    return H+[{"t":"못 끝남","over":0,"cut":[],"im":[],"n":0,"lt":[]}]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(js="",W=390,HH=780,fz=0):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":HH});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.add_style_tag(content="*:not(#_a#_b),*:not(#_a#_b)::before,*:not(#_a#_b)::after{transition:none!important}");g.evaluate("()=>{"+(f"S.fz={fz};fzSet();" if fz else "")+js+"}");g.evaluate(MK);g.clock.run_for(700);return g
    # 1. 고민 38개 · 끝까지 알아보고, 고른 답에 맞는 훈련이 앞에 와요 · 작은 폰부터 큰 글씨까지
    rnd=random.Random(70);SZ=[(390,780,0),(320,568,0),(360,640,0),(360,740,2)];r=[];ways=set()
    for z,(W,HH,fz) in enumerate(SZ):
        g=new("",W,HH,fz);K=g.evaluate("CR.map(c=>c.k)")
        for j,k in enumerate(K):
            if j%4!=z and z:continue
            g.evaluate("()=>{if(DP.el){DP.fb=null;dpClose()}S.nw=undefined;S.pp=null;S.cr={};S.ld=null;save()}");g.evaluate("k=>{hmGo(k)}",k);A=[rnd.randrange(6),rnd.randrange(3),rnd.randrange(3),rnd.randrange(3),rnd.randrange(4),rnd.randrange(3)];H=dx(g,list(A));e=g.evaluate("()=>{const P=S.pp,L=dxEx(P);return {k:P.k,c:P.c,d:P.d,dx:P.dx,f:P.f,b:!!P.b,L,dl:[ppDl(P,0),ppDl(P,1)],w:S.nw.w,wn:dxWn(P),dos:Array.from({length:8},(_,i)=>ppDo({...P,i}))}}")
            for v in H:
                if v["over"]>2 or v["cut"] or v["im"]:r.append(f"{k} {W} 넘침 {v['over']} {v['cut']} {v['im']} {v['t'][:40]!r}")
                if re.search("undefined|null|NaN|\\[object",v["t"]):r.append(f"{k} 글자 {v['t'][:80]!r}")
            a=e["dx"]["a"] if e["dx"] else [];good=e["dx"] and len(a)==1 and a[0]==e["c"] and any("이렇게 풀어요" in v["t"] for v in H) and e["b"] and e["f"] is not None and e["wn"] and k not in e["L"][:2] and len(set(e["L"][:2]))==2 and all(e["dl"]) and e["dl"][0]!=e["dl"][1] and not [t for t in e["dos"] if len(t)>70 or re.search("undefined|null",t)]
            if not good or "못 끝남" in H[-1]["t"]:r.append(f"{k} {W} {json.dumps(e,ensure_ascii=False)[:300]}")
            else:
                if e["d"]!=k and e["L"][0]!=e["d"]:r.append(f"{k} 고른 곳이 맨 앞이 아님 {e['d']} {e['L']}")
                ways.add((e["c"],e["L"][0]))
        g.context.close()
    ok(not r,"고민 38개 · 끝까지 알아보고, 화면이 넘치지 않고, 맞는 훈련이 맨 앞",r[:6]);ok(len(ways)>=9,f"답에 따라 첫 훈련이 달라짐 {len(ways)}가지",ways)
    # 2. 한 번만 묻고, 바로 말해 보고, 맞는지는 고객이 정해요 (76.0)
    g=new();g.evaluate("()=>{hmGo('tr_08')}");H=dx(g,[1,0,1,0]);n1=sum(1 for v in H if v["n"]);ok(n1==4 and g.evaluate("[S.pp.c,S.pp.d,S.nw.w]")==["b","tr_01","iv"],"네 번만 누르면 까닭을 찾음",(n1,g.evaluate("[S.pp.c,S.pp.d,S.nw.w]")));T=H[-1]["t"];ok("이렇게 풀어요" in T and "어깨를 툭 내리고" in T and "면접" in T,"결과에 고른 곳을 푸는 방법과 자리가 보임",T);ok(any("몸이 먼저 굳어요" in v["t"] and "면접 볼 때" in v["t"] and "앱이 들은 것" in v["t"] for v in H),"결과에 언제, 무엇이 먼저, 앱이 들은 것");g.context.close()
    g=new();g.evaluate("()=>{hmGo('tr_08')}");H=dx(g,[0,2,1,2]);n2=sum(1 for v in H if v["n"]);i2=[next((j for j,v in enumerate(H) if x in v["t"]),-1) for x in ("말하기 바로 전에는","소리 내어","방금 얼마나 어려웠어요?","이렇게 풀어요")];ok(n2==4 and not any("말하고 나면 어때요?" in v["t"] or "말하는 동안에는" in v["t"] for v in H) and i2==sorted(i2) and i2[0]>=0 and g.evaluate("[S.pp.c,S.pp.d,S.pp.f]")==["s","tr_11",2],"먼저 말해 보고, 얼마나 어려웠는지는 말한 다음에 물음",(n2,g.evaluate("S.pp.dx.a")));g.context.close()
    g=new();g.evaluate("()=>{hmGo('tr_08')}");H=dx(g,[0,0,0,0,2,1],1);ok(g.evaluate("[S.pp.c,S.pp.d,S.pp.dx.me]")==["s","tr_11",1],"‘조금 달라요’를 누르면 내가 고른 것으로",g.evaluate("[S.pp.c,S.pp.d,S.pp.dx.me]"));g.context.close()
    # 3. 도중에 닫아도 다시 이어서 · 마이크가 없어도 끝까지
    g=new();g.evaluate("()=>{hmGo('tr_19')}");g.clock.run_for(900);g.click("#dp .dp-x");g.clock.run_for(700);x=g.evaluate("[!!DP.el,document.querySelector('.screen.on').id]");ok(not x[0] and x[1] in("s-home","s-welcome"),"닫으면 첫 화면",x);g.evaluate("()=>{void dpStart()}");g.clock.run_for(700);ok("누구 앞에서" in g.inner_text("#dp"),"다시 시작하면 알아보기부터",g.inner_text("#dp")[:80]);g.context.close()
    g=new();g.evaluate("()=>{dpMicOn=async()=>false;hmGo('tr_19')}");T="";
    for _ in range(80):
        g.clock.run_for(500);v=g.evaluate(ST)
        if not v or "분 남음" in v["t"]:T=v and v["t"] or "";break
        g.evaluate("()=>{const c=document.querySelector('#dp .cr-l button');if(c&&!document.querySelector('#dp .cr-l .sel'))return c.click();const a=[...document.querySelectorAll('#dp button')].find(b=>b.offsetParent&&/맞아요|다 말했어요|해냈어요/.test(b.textContent));if(a)a.click()}")
    ok("분 남음" in T,"마이크가 없어도 끝까지",T[:100] or (g.evaluate(ST) or {}).get("t","")[:200]);g.context.close()
    # 4. 알아본 뒤 첫날이 끝까지 · 같은 것을 다시 묻지 않음
    def walk(g):
        T=[]
        for _ in range(420):
            g.clock.run_for(900);r=g.evaluate(WALK)
            if r is None:return T
            T.append(r)
        return T+["못 끝남"]
    g=new();g.evaluate("()=>{hmGo('tr_08')}");T=walk(g);J="\n".join(T);ok("못 끝남" not in J and g.evaluate("[S.nw.n,S.pp.i]")==[1,1],"알아보기부터 첫날 끝까지",T[-1][:200]);q=[t for t in T if re.search("얼마나 어려(워|웠어)요",t)];ok(len(q)==1 and "무엇이 가장 먼저 와요?" not in J,"같은 것을 두 번 묻지 않음",len(q));ok("처음과 방금" in J,"훈련하기 전과 뒤를 견줌");
    # 밖에서 두 번 어려웠으면 연습을 다시 찾음
    g.evaluate("()=>{S.pp.i=2;S.pp.hd=1;const L=jlN();L.c={d:today(),q:'안녕하세요.',w:'인사할 때',f:'',n:0};save();void jlDone()}");T=[]
    for _ in range(60):
        g.clock.run_for(600);v=g.evaluate(ST)
        if v is None:break
        T.append(v["t"])
        if v["n"] and not v["sel"]:g.evaluate("i=>document.querySelectorAll('#dp .cr-l button')[i].click()",2 if "말할 때 어땠어요?" in v["t"] else 0)
        elif v["lt"]:g.evaluate("()=>document.querySelector('#dp [data-lt]').click()")
        else:g.evaluate("()=>{const b=[...document.querySelectorAll('#dp button')].find(b=>b.offsetParent&&/^좋아요/.test(b.textContent.trim()));if(b)b.click()}")
    J="\n".join(T);ok("맞는 연습을 다시 찾아요" in J and "이제 먼저 풀 것" in J and g.evaluate("S.pp.hd")==0 and not g.evaluate("!!DP.el"),"두 번 어려우면 알아보기를 다시",J[-300:]);g.context.close()
    # 5. 탭마다 한 줄, 할 일, 끝나면, 큰 단추 하나
    for W,HH,fz in((390,780,0),(320,568,0),(360,740,2)):
        g=new(B+"D(8);ppStart('tr_19');S.pp.i=3;S.pp.dx={w:'cl',a:['m','m']};S.pp.f=0"+HM,W,HH,fz)
        for t,w in(("s-lib","알아보는 곳"),("s-practice","해 보는 곳"),("s-growth","보는 곳")):
            g.click(f'#tabs [data-tab="{t}"]');g.clock.run_for(300);v=g.evaluate(VIS);l=g.evaluate("t=>[...document.querySelectorAll('#'+t+' .wy-s')].filter(x=>x.offsetParent).map(x=>x.textContent)",t);ok(len(l)==1 and w in l[0] and v["over"]<=1 and len(v["go"])==1 and (t=="s-growth" or "할 일" in v["t"] and "끝나면" in v["t"]) and v["bot"]<=(0 if not fz else 60),f"{t} · 무엇을 하는 곳인지, 할 일, 단추 하나 {W}",(l,v["go"],v["bot"],v["over"]))
        ok(g.evaluate("[...document.querySelectorAll('#tabs button')].every(b=>b.querySelector('svg')&&b.scrollWidth<=b.clientWidth+1)"),f"탭 그림과 글씨가 잘리지 않음 {W}");g.context.close()
    g=new(B+"D(8);ppStart('tr_19');S.pp.i=3;S.wy={d:today(),l:1}"+HM);g.click('#tabs [data-tab="s-lib"]');g.clock.run_for(300);v=g.evaluate(VIS);ok(v["go"]==["이제 말해 보러 가기"],"알아본 날은 연습실로 이어짐",v["go"]);g.click("#wy-p");g.clock.run_for(300);ok(g.evaluate("document.querySelector('.screen.on').id")=="s-practice","누르면 연습실");g.context.close()
    # 6. 수업 숙제 · 만들기 → 링크 → 받기 → 매일 첫 훈련 → 요약 → 수업 준비
    g=new();g.evaluate("()=>{window.OUT=[];Object.defineProperty(navigator,'share',{value:undefined,configurable:true});Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{OUT.push(t)}},configurable:true});openCoach()}");g.clock.run_for(500);g.click("#ls-d");g.clock.run_for(300);g.click("#lm-g");ok("한마디를 적어" in g.inner_text("#lm-e") and not g.evaluate("OUT.length"),"한마디가 비면 보내지 않음");g.select_option("#lm-k","11");g.clock.run_for(100);ok(g.locator("#lm-s button").count()==3 and g.input_value("#lm-d")=="11","고민을 고르면 훈련과 한마디 세 개를 골라 줌");g.locator("#lm-s button").first.click();q=g.input_value("#lm-q");g.fill("#lm-m","<b>천천히</b> 해요");g.evaluate("()=>{$('lm-n').value=addDays(today(),1)}");g.click("#lm-t");g.clock.run_for(200);ok(q in g.inner_text("#ov-body"),"수강생에게 보일 화면");g.click("#lm-b");g.clock.run_for(200);ok(g.input_value("#lm-q")==q and g.input_value("#lm-k")=="11","돌아와도 적은 것이 그대로");g.click("#lm-g");g.clock.run_for(300);msg=g.evaluate("OUT[0]||''");ok("#h=" in msg and q in msg and "<" not in msg,"보낼 글",msg[:200]);g.context.close()
    hs=re.search(r"#h=[\w-]+",msg).group(0);c=b.new_context(locale="ko-KR",viewport={"width":390,"height":780});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE)+hs);g.clock.run_for(1600);T=g.inner_text("#ov-body");ok("수업 숙제가 왔어요" in T and q in T and "천천히" in T and "<b>" not in T and "내일" not in T and g.evaluate("location.hash")=="","링크를 열면 숙제가 바로 보임",T);g.evaluate(MK);g.click("#ls-y");T=walk(g);J="\n".join(T);ok("못 끝남" not in J and "수업에서 한 말을 해요" in J and "코치 한마디" in J and g.evaluate("[S.pp.k,S.hw.c,S.nw.n]")==["tr_11",1,1],"숙제가 오늘 첫 훈련으로 들어가고 하루가 끝남",(T[-1][:120],g.evaluate("[S.pp.k,S.hw,S.nw.n]")))
    g.evaluate("()=>{const y=addDays(today(),-1);S.nw.d=y;S.nw.mi=null;S.pp.d=y;S.sessions.forEach(x=>x.date=y);S.hw.at=addDays(today(),-1);S.hw.l=y;S.hw.n=today();jlN().c=null;save();show('s-home');renderHome()}");g.clock.run_for(300);v=g.evaluate(VIS);ok("수업 숙제" in v["t"] and q in v["t"] and "오늘 수업이에요" in v["t"] and len(v["go"])==1,"다음 날 첫 화면에 숙제와 수업 날",v["t"][:200]);g.evaluate("()=>{window.OUT=[];Object.defineProperty(navigator,'share',{value:undefined,configurable:true});Object.defineProperty(navigator,'clipboard',{value:{writeText:async t=>{OUT.push(t)}},configurable:true})}");g.click("#ls-h");g.clock.run_for(200);T=g.inner_text("#ov-body");ok("연습한 날" in T and "이름, 목소리" in T,"보내기 전에 무엇이 가는지 보임",T[:200]);g.locator(".ls-c button").nth(1).click();g.click("#ls-g");g.clock.run_for(300);m2=g.evaluate("OUT[0]||''");d=g.evaluate("t=>{const m=/#r=([\\w-]+)/.exec(t);return m?LSB.d(m[1]):null}",m2);ok(d and not [k for k,x in d.items() if isinstance(x,str) and not re.fullmatch(r"[bms]|pt|iv|gr|nw|ph|cl||20\d\d-\d\d-\d\d",x)] and "하늘" not in json.dumps(d,ensure_ascii=False) and d["q"]==1,"요약에는 숫자와 번호만",d);g.context.close()
    rs=re.search(r"#r=[\w-]+",m2).group(0);g=new();g.evaluate("h=>{location.hash=h}",rs);g.clock.run_for(400);T=g.inner_text("#ov-body");ok("수업 준비" in T and "먼저 묻기" in T and "함께 하기" in T and "숙제로 내기" in T and "말이 길어지고 핵심이 없어요" in T,"코치가 열면 수업 순서가 보임",T[:300]);g.click("#ls-m");g.clock.run_for(200);ok(g.input_value("#lm-k")=="11","다음 숙제가 이어서 채워짐");g.context.close()
    # 이상한 링크 · 모르는 값은 버리고, 앱은 그대로
    g=new(B+"D(3);ppStart('tr_08');S.pp.i=4"+HM);z=g.evaluate("""()=>{const u=(t,o)=>lsRead('#'+t+'='+LSB.e(o));return [u('h',{v:1,k:99,d:1,q:'안녕하세요'}),u('h',{v:1,k:1,d:1,q:''}),u('h',{v:2,k:1,d:1,q:'안녕하세요'}),lsRead('#h=%%%'),lsRead('#h=abcdefghijkl'),u('h',{v:1,k:1,d:1,q:'<img src=x onerror=alert(1)>안녕',n:'2027-99-99'}),u('r',{v:1,k:3,c:'<',d:999,n:1e9,a:['w','x'],q:7})]}""");ok(z[:5]==[None]*5 and "<" not in z[5]["q"] and z[5]["n"]=="" and z[6]["c"]=="b" and z[6]["d"]==0 and z[6]["n"]==0 and z[6]["a"] is None and z[6]["q"]==-1,"이상한 링크는 걸러 냄",z)
    ok(g.evaluate("()=>{lsTake({k:8,d:1,q:'안녕하세요. 반갑습니다.',n:'',m:''});return [S.pp.i,S.pp.d,S.pp.c,ppEx(S.pp,0)]}")==[4,"tr_01","b","tr_01"],"같은 고민의 숙제는 하던 계단을 지킴");g.evaluate("()=>{lsPaste()}");g.fill("#ls-p","그냥 글");g.click("#ls-g");ok("끝까지 복사" in g.inner_text("#ls-e"),"다른 글을 붙이면 알려 줌");g.fill("#ls-p",msg);g.click("#ls-g");g.clock.run_for(200);ok("수업 숙제가 왔어요" in g.inner_text("#ov-body"),"보낸 글을 붙여 넣어도 숙제가 들어옴")
    ok(g.evaluate("()=>{S.hw.at=addDays(today(),-20);S.hw.n=addDays(today(),-15);return lsHw()}") is None,"수업이 두 주 지나면 숙제가 저절로 끝남");g.context.close()
    ok(not E,"오류 없음",E[:4]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
