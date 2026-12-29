#!/usr/bin/env python3
# 진짜처럼 · 여섯 자리에서 끝까지, 가장 어려웠던 것이 다음 연습으로 이어지는지. 면접 준비 · 열 가지 훈련과 스무 날의 순서 (71.0)
import os,sys,re,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
_h=open(os.path.join(R,"tools/home_check.py"),encoding="utf8").read();B=eval(re.search(r'^B=(.*)$',_h,re.M).group(1));H=eval(re.search(r'^H=(.*)$',_h,re.M).group(1))
MK="()=>{window.HN=0;dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1);await dpWait(tk,900);HN++;const L=[['네 저는 매일 연습했습니다 왜냐하면 하고 싶었기 때문입니다 세 번 했습니다',9000,600],['음 그게요',900,6200],['저는 좋아요',2200,1200]],z=window.HF||L[HN%3],t0=VO.n*32;return {db:-20,nf:-70,hf:-18,sg:[[0,q?1500:z[1]]],a:t0+z[2],b:t0+z[2]+z[1],dur:z[1],g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[q||z[0],1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}};crSay=async(tk,t)=>dpWait(tk,600)}"
ST="""c=>{const e=document.getElementById('dp');if(!e)return null;const m=e.querySelector('.dp-m'),B=[...e.querySelectorAll('.cr-l button')].filter(b=>b.offsetParent),z={h:((e.querySelector('h2')||e.querySelector('.nw-in')||{}).textContent||'').trim(),t:e.innerText,over:Math.max(m.scrollHeight-m.clientHeight,m.scrollWidth-m.clientWidth),im:[...m.querySelectorAll('img')].filter(i=>i.complete&&!i.naturalWidth).length};window._c=(window._c||0)+1;if(window._h===z.t)window._s=(window._s||0)+1;else{window._s=0;window._h=z.t}if(window._s<2)return z;if(B.length&&!e.querySelector('.cr-l .sel'))B[c===null?window._c%B.length:Math.min(c,B.length-1)].click();else{const b=[...e.querySelectorAll('[data-lt],.nw-go2,.fn-f button,#ct-no')].find(b=>b.offsetParent&&!b.disabled);if(b)b.click()}return z}"""
K=lambda v:re.sub(r"\d+:\d\d|\d+","",v["t"])
def walk(g,c=None,cap=700):
    T=[]
    for _ in range(cap):
        g.clock.run_for(400);v=g.evaluate(ST,c)
        if v is None:return T,True
        if not T or K(T[-1])!=K(v):T.append(v)
        else:T[-1]["over"]=min(T[-1]["over"],v["over"])
    return T,False
def bad(T):return [(v["h"][:24],v["over"],v["im"]) for v in T if v["over"]>3 or v["im"] or re.search(r"undefined|null|NaN|\[object",v["t"])]
ONLY=[a[2:] for a in sys.argv if a.startswith("m=")]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(js="",W=390,HH=780,fz=0):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":HH});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate("()=>{"+(f"S.fz={fz};fzSet();" if fz else "")+js+"}");g.evaluate(MK);g.clock.run_for(500);return g
    SZ=[(390,780,0),(320,568,0),(360,640,0),(360,740,2)]
    # 1. 여섯 자리 · 끝까지, 고른 것이 다음 훈련으로
    for i,w in enumerate(["pt","iv","gr","nw","ph","cl"]):
        W,HH,fz=SZ[i%4];g=new(B+f"D(6);ppStart('tr_08');S.pp.i=4;S.pp.dx={{w:'{w}',a:['s','s']}};S.pp.f=0;S.nw.w='{w}'"+H,W,HH,fz);g.evaluate("()=>{void uGo(lpObj())}");T,e=walk(g,1);m=g.evaluate("S.lp.m[0]");J="\n".join(v["t"] for v in T);n=len({x for v in T for x in re.findall(r"([1-6]) / 6",v["t"])});ok(e and m and m["w"]==w and n==6 and "가장 어려웠던 것은?" in J and "이것만 고쳐요" in J,f"진짜처럼 {w} · 여섯 번 이어지고 약한 하나를 찾음",(e,m,n,J[-200:]));ok(not bad(T),f"진짜처럼 {w} · 넘침 없음 {W}×{HH}",bad(T)[:5])
        g.evaluate("()=>{const y=addDays(today(),-1);S.lp.wd=y;S.lp.m[0].d=y;save()}");x=g.evaluate("[lpDue(),lpWeak(),loopKind(),loopDo()]");ok(not x[0] and x[1]==m["h"] and x[2]=="fix" and "undefined" not in x[3],f"다음 날은 그것만 {w}",x);r=g.evaluate("()=>{const L=lpFix();return L.length}");ok(r==2,"훈련 한 걸음과 다시 대답하기")
        g.evaluate("()=>{const y=addDays(today(),-3);S.lp.wd=y;S.lp.m[0].d=y;save()}");ok(g.evaluate("[lpDue(),loopKind()]")==[True,"lp"],f"사흘 뒤 다시 {w}");g.context.close()
    # 2. 고친 뒤 견주기 · 앱이 잰 것에서만 말함
    g=new();r=g.evaluate("""()=>[lpTip({k:'one',w:6,sec:3,x:1}),lpTip({k:'intro',w:.3,sec:3,x:1}),lpTip({k:'why',w:.3,sec:5,x:1,why:0}),lpTip({k:'why',w:.3,sec:5,x:0,why:0}),lpTip({k:'one',w:.3,sec:3,x:1}),lpTip({k:'story',w:.3,sec:70,x:1}),lpTip({man:1,k:'one'})].map(x=>x&&x[2])""");ok(r==["slow","short","why",None,None,"long",None],"다음에 바꿀 것 하나 · 못 들은 것은 말하지 않음",r)
    r=g.evaluate("""()=>[lpTail({x:1,num:0,why:1,me:1},0).bc,lpTail({x:1,num:1,why:0,me:1},0).bc,lpTail({x:1,num:1,why:1,me:0},0).bc,lpTail(null,0).bc]""");ok("숫자" in r[0] and "까닭" in r[1] and "내가 한 일" in r[2] and r[3],"앞의 답에서 빠진 것을 되물음",r);g.context.close()
    # 3. 면접 준비 · 처음부터 첫날 끝까지
    for W,HH,fz in SZ[:3]:
        g=new("",W,HH,fz);g.click("#vi-w0");T,e=walk(g);J="\n".join(v["t"] for v in T);x=g.evaluate("[S.vi.on,S.vi.st.length,(S.vi.mod.story||{}).n||0,S.nw.n,S.pp.dx&&S.pp.dx.w]");ok(e and x[0]==1 and x[3]==1 and x[4]=="iv" and "자기소개 부탁드려요" in J,f"면접 준비 · 첫날 끝까지 {W}",(e,x,J[-160:]));ok(not bad(T),f"면접 준비 첫날 · 넘침 없음 {W}",bad(T)[:5]);g.context.close()
    # 4. 훈련 열 가지 · 종류 다섯
    for i,m in enumerate(["story","key","why","six","tail","un","press","mock","wait","after"]):
        if ONLY and m not in ONLY:continue
        W,HH,fz=SZ[i%4];g=new(B+f"D(6);ppStart('tr_30');S.pp.dx={{w:'iv',a:['s','s']}};S.pp.f=0;const V=viS();V.on=1;V.t={i%5};V.w=0;V.d=addDays(today(),{ -1 if m=='after' else 4});V.my=['우리 지역에서 바꾸고 싶은 것은 뭐예요?'];V.st=[{{c:0,w:['손님이 한꺼번에 몰렸습니다','먼저 물어보고 순서를 정했습니다','서두르면 실수가 늘 것 같았기 때문입니다','실수가 줄었습니다'],d:today()}}]"+H,W,HH,fz);g.evaluate("m=>{void uGo(viObj(m))}",m);T,e=walk(g);x=g.evaluate("m=>(S.vi.mod[m]||{}).n||0",m);ok(e and x==1,f"면접 훈련 {m} 끝까지",(e,x,[v['h'] for v in T][-4:]));ok(not bad(T),f"면접 훈련 {m} · 넘침 없음 {W}×{HH}",bad(T)[:5])
        if m in("wait",):ok(g.evaluate("HN")==0,"면접 전 2분은 소리를 내지 않음",g.evaluate("HN"))
        if m=="after":ok(g.evaluate("S.vi.dn")==g.evaluate("addDays(today(),-1)"),"다녀온 날은 한 번만 물음")
        g.context.close()
    # 5. 스무 날의 순서 · 이야기 → 빈틈없이 → 진짜처럼 → 약한 것 → 다시 진짜처럼
    g=new(B+"D(2);ppStart('tr_30');S.pp.i=2;S.pp.dx={w:'iv',a:['s','s']};S.pp.f=0;S.nw.w='iv'"+H);S20=g.evaluate("""()=>{const o=[],V=viS(),t0=today,add=addDays,K=['intro','why','story','tail','un','press','end'];V.on=1;V.t=0;V.w=1;V.d='';let day=t0();const T=today;for(let i=0;i<20;i++){const D=add(t0(),i);window.__d=D;const f=()=>D;const m=(new Function('f','return (function(){const _t=today;today=f;try{return viToday()}finally{today=_t}})()'))(f);o.push(m);const M=V.mod;(M[m]=M[m]||{n:0}).n++;M[m].d=D;if(m==='story')V.st=[{c:0,w:['가','나','다','라'],d:D}];if(m==='mock')lpS().m.push({d:D,w:'iv',h:K[(i*3)%7],g:-1,r:[]})}return o}""") if g.evaluate("(()=>{try{today=today;return true}catch(_){return false}})()") else None
    if S20:
        mk=[i for i,m in enumerate(S20) if m=="mock"];ok(S20[0]=="story" and len(mk)>=4 and set(S20)>={"story","key","tail","why","un","mock"} and all(3>=b-a>=2 for a,b in zip(mk[1:],mk[2:])),"스무 날의 순서 · 진짜처럼이 사흘마다 돌아옴",S20);print("  "+" → ".join(S20))
    g.context.close()
    # 6. 면접 날과 다음 날 첫 화면
    for d,w,b_ in((0,"오늘 면접이에요","면접 전 2분"),(-1,"면접 다녀왔어요?","오늘 이야기 정리하기"),(3,"","오늘 연습 시작")):
        g=new(B+f"D(6);ppStart('tr_30');S.pp.i=2;S.pp.dx={{w:'iv',a:['s','s']}};S.pp.f=0;const V=viS();V.on=1;V.t=0;V.w=0;V.d=addDays(today(),{d})"+H);t=g.inner_text("#s-home");ok(w in t and b_ in t and "undefined" not in t,f"면접 {d}일 · 첫 화면",t[:300]);g.context.close()
    g=new(B+"D(6);ppStart('tr_30');S.pp.i=2;S.pp.dx={w:'iv',a:['s','s']};S.pp.f=0;viS().on=1;viS().d=addDays(today(),5)"+H);g.click('#tabs [data-tab="s-practice"]');g.clock.run_for(200);ok(g.locator("#u-pr .tb-g [data-g]").count()==4,"연습실 칸은 넷");g.click('#u-pr [data-g="vi"]');g.clock.run_for(200);ok(g.locator("#u-pr [data-m]").count()==10 and "면접까지 5일" in g.inner_text("#u-pr"),"면접 준비 방");g.click("#vi-x");g.fill("#vs-q","동아리에서 맡은 일은 뭐예요");g.click("#vs-y");ok(g.evaluate("S.vi.my[0]")=="동아리에서 맡은 일은 뭐예요?","내 질문을 더함");g.context.close()
    ok(not E,"오류 없음",E[:4]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
