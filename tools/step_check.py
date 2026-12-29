# 일곱 계단과 걱정 맞혀 보기 확인(66.0) · 앱 밖에서 말한 날에만 올라가는지, 걱정의 수가 맞는지, 멈추는 곳이 없는지
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","index.html");bad=[]
if "const JLT=" not in open(os.path.join(R,PAGE),encoding="utf8").read():print("일곱 계단 없음 · 건너뜀");sys.exit(0)
def ok(c,n,x=""):
    print(("  ✓ " if c else "✗ ")+n,"" if c else str(x)[:400])
    if not c:bad.append(n)
SL="()=>{window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),150);window.cancelAnimationFrame=i=>clearTimeout(i)}"
MK="()=>{dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1);await dpWait(tk,700);return {db:-20,nf:-70,hf:-18,sg:[[0,1500]],a:900,b:2400,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[q||'네 좋아요',1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}};crSay=async(tk,t)=>dpWait(tk,500)}"
ST="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=(n,w,t)=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:w||'cl',n,d:addDays(today(),t?0:-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:9*n,v0:addDays(today(),-n),pl:{c:{},b:{},star:9}};S.gw={v:4,s:4}};"
C="S.ld.c={d:%s,w:'집에 들어갈 때',q:'다녀왔어. 오늘 어땠어?',f:%s,p:0,n:0};"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(st,W=390,H=780):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.on("console",lambda m:E.append(m.text[:200]) if m.type=="error" and "ERR_" not in m.text and "CORS" not in m.text and "Failed to load" not in m.text else None)
        g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.evaluate(SL);g.clock.run_for(1500);g.evaluate("()=>{"+ST+st+";save();show('s-home');renderHome()}");g.evaluate(MK);g.clock.run_for(400);return g
    def walk(g,start,picks,cap=260,stop=None):
        g.evaluate("()=>{void "+start+"}");T=[];picks=list(picks);OV=0
        for k in range(cap):
            g.clock.run_for(700);r=g.evaluate("""P=>{const e=document.getElementById('dp');if(!e)return null;const h=((e.querySelector('h2')||e.querySelector('.nw-in b')||{}).textContent||'').trim(),m=e.querySelector('.dp-m'),B=[...e.querySelectorAll('.dp-m [data-lt],.dp-m .cr-l button,.dp-m .nw-go2')].filter(x=>x.offsetParent&&!x.disabled);let u=0;if(B.length&&!e.querySelector('.cr-l .sel')){const L=e.querySelector('.cr-l');u=1;(L?B[P.length?P[0]:0]||B[0]:B[0]).click();if(L)u=2}const x=[...e.querySelectorAll('.dp-in *')].filter(x=>!x.matches('.nw-c')&&x.getBoundingClientRect().right>innerWidth+1).length;return [h,u,m.scrollHeight-m.clientHeight,x,e.innerText]}""",picks)
            if r is None:return T,True,OV
            if r[1]==2 and picks:picks.pop(0)
            if not T or T[-1]!=r[0]:T.append(r[0])
            OV=max(OV,r[2] if r[2]>3 else 0,r[3]*100)
            for z in ("undefined","NaN","null"):
                if z in r[4]:bad.append(z+" "+r[0])
            if stop and stop in r[4]:return T,False,OV
        return T,False,OV
    J=lambda g,x:g.evaluate("()=>("+x+")")
    # 1. 문장
    g=new("D(3)");r=J(g,"""(()=>{const B=[];if(Object.keys(JLT).sort().join()!==NWW.map(w=>w.k).sort().join())B.push('상황이 다름');for(const k in JLT){const L=JLT[k];if(L.length!==7)B.push(k+' 계단 수');if(L[0][1]!==L[6][1])B.push(k+' 첫 계단과 맨 위가 다름');if(JLF[k].length!==4||new Set(JLF[k]).size!==4)B.push(k+' 걱정');L.forEach(([w,q],i)=>{if(!/[.?!]$/.test(q)||q.length>26||w.length>16)B.push(k+i+' '+q)});JLF[k].forEach(f=>{if(!/거예요$/.test(f))B.push(f)})}return B})()""");ok(not r,"계단 42개와 걱정 24개",r)
    # 2. 고르기 · 첫 계단은 앱에서, 다음은 밖에서
    g=new("D(3,'cl',1);ppStart('tr_19')");T,e,o=walk(g,"jlGo()",[0,1]);x=J(g,"[S.ld.i,S.ld.c&&S.ld.c.q,S.ld.c&&S.ld.c.f,S.ld.c&&S.ld.c.p]");ok(e and x==[1,"다녀왔어. 오늘 어땠어?","말이 안 나올 거예요",1],"첫 계단을 오르고 오늘의 한마디를 고름",(T,x));ok(not o,"넘침 없음",o)
    ok("말하고 왔어요" in g.inner_text("#jl-b") and "집에 들어갈 때" in g.inner_text("#s-home"),"첫 화면에 ‘말하고 왔어요’")
    # 3. 다녀와서 · 걱정이 안 맞음, 조금, 맞음(한 번은 같은 계단), 두 번째는 올라감
    for nm,pk,i,o_ in (("안 그랬어요",[0,0,2],3,0),("조금",[0,1,1],3,1),("그랬어요",[0,2,0],2,2)):
        g=new("D(3,'cl',1);ppStart('tr_19');jlN().i=2;"+C%("today()","'바로 어색해질 거예요'"));T,e,o=walk(g,"jlDone()",pk);x=J(g,"[S.ld.i,S.ld.c,S.ldh.length,S.ldh[0].o,S.ldh[0].p2,S.nw.rl.length]");ok(e and x==[i,None,1,o_,pk[2],1] and not o,"걱정 · "+nm,(T,x,o))
        if o_==2:
            g.evaluate("()=>{"+C%("today()","'바로 어색해질 거예요'")+"}");walk(g,"jlDone()",[0,2,0]);ok(J(g,"S.ld.i")==3,"두 번째는 걱정이 맞아도 올라감",J(g,"S.ld.i"))
    g=new("D(3,'cl',1);ppStart('tr_19');jlN().i=2;"+C%("today()","''"));T,e,o=walk(g,"jlDone()",[0,1]);ok(e and J(g,"[S.ld.i,jlT()[0]]")==[3,0],"걱정이 없던 말은 걱정 수에 안 들어감",T)
    g=new("D(3,'cl',1);ppStart('tr_19');jlN().i=2;"+C%("today()","'화를 낼 거예요'"));T,e,o=walk(g,"jlDone()",[0,2],stop="112");ok(not e,"화를 냈다면 112 안내",T)
    # 4. 못 했어요, 말할 일이 없었어요
    g=new("D(3,'cl',1);ppStart('tr_19');jlN().i=3;"+C%("today()","'화를 낼 거예요'"));walk(g,"jlDone()",[1]);a=J(g,"[S.ld.i,!!S.ld.c]");walk(g,"jlDone()",[1]);z=J(g,"[S.ld.i,!!S.ld.c]");ok(a==[3,True] and z==[2,False],"못 했으면 반 계단, 두 번이면 한 계단 아래",(a,z));ok(J(g,"(S.ldh||[]).length")==0,"말하지 않은 것은 기록하지 않음")
    g=new("D(3,'cl',1);ppStart('tr_19');jlN().i=3;"+C%("today()","''"));walk(g,"jlDone()",[2]);ok(J(g,"[S.ld.i,S.ld.c,S.ld.a]")==[3,None,1],"말할 일이 없었으면 다른 말로")
    # 5. 어제 것부터 묻고 연습으로
    g=new("D(3);ppStart('tr_19');S.pp.i=1;jlN().i=2;"+C%("addDays(today(),-1)","'바로 어색해질 거예요'"));T,e,o=walk(g,"dpStart()",[0,0,2],stop="두 팔을 넓게");ok(T[0]=="말하고 왔어요?" and J(g,"S.ld.i")==3 and not e,"시작하면 어제 한마디부터 묻고 바로 연습",T)
    # 6. 맨 위까지 가야 마지막 재기
    g=new("D(9);ppStart('tr_19');S.pp.i=6");ok(J(g,"ppStep(S.pp)")!="end","계단이 남으면 마지막 재기가 안 나옴");g.evaluate("()=>{jlN().i=7}");ok(J(g,"ppStep(S.pp)")=="end","다 오르면 마지막 재기")
    g=new("D(9,'cl',1);ppStart('tr_19');jlN().i=6;"+C%("today()","'바로 어색해질 거예요'"));T,e,o=walk(g,"jlDone()",[0,0,2]);ok("맨 위까지 올랐어요!" in T and J(g,"S.ld.i")==7,"맨 위 계단",T);ok(not g.locator("#jl-b").is_visible(),"다 오르면 단추가 없어짐")
    # 7. 상황과 고민을 바꾸면
    g=new("D(9);ppStart('tr_19');jlN().i=5;S.ldm={cl:5}");g.evaluate("()=>{S.nw.w='ph'}");a=J(g,"jlN().i");g.evaluate("()=>{S.nw.w='cl';ppStart('tr_18')}");ok(a==0 and J(g,"jlN().i")==3,"새 상황은 처음부터, 올라 본 상황은 중간부터",(a,J(g,"jlN().i")))
    # 8. 모든 상황 × 모든 계단이 화면에 들어옴
    for W,H in ((390,780),(360,640),(320,568)):
        g=new("D(3,'cl',1);ppStart('tr_19');jlN().i=2;S.ldh=[0,0,1,0,2,0,0,1,0,0,2,0].map((o,i)=>({d:'2026-12-1'+i%9,f:JLF.cl[i%4],p:0,o}))",W,H)
        B=[]
        for w in ("pt","iv","nw","cl","ph","gr"):
            for i in range(1,7):
                g.evaluate("([w,i])=>{S.nw.w=w;const L=jlN();L.i=i;L.a=0;L.c=null;void jlGo()}",[w,i]);g.clock.run_for(500);z=g.evaluate("()=>{const m=dq('.dp-m');return Math.max(m.scrollHeight-m.clientHeight,document.documentElement.scrollWidth-innerWidth)}")
                if z>3:B.append((w,i,z))
                g.evaluate("()=>{DP.fb=null;dpClose()}")
        g.evaluate("()=>{S.nw.w='cl';jlView()}");g.clock.run_for(500);z=g.evaluate("()=>{const m=dq('.dp-m');return m.scrollHeight-m.clientHeight}")
        if z>3:B.append(("걱정과 진짜",z))
        ok(not B,f"{W}×{H} 화면에 모두 들어옴",B[:5])
    ok(g.evaluate("()=>jlCard().toDataURL('image/png').length")>20000,"보여 줄 그림이 만들어짐");ok("화를" not in g.evaluate("()=>jlShare.toString()"),"보내는 글에 내 걱정 내용이 없음")
    # 9. 64를 쓰던 기록 · 예전 ‘오늘 써 볼 말’이 남아 있어도
    g=new("D(6);ppStart('tr_19');S.pp.i=5;S.nw.do={d:addDays(today(),-1),k:0,w:'집에서',q:'고마워.'}");ok(J(g,"jlN().i")==3,"풀던 고민은 중간 계단부터",J(g,"jlN().i"))
    ok(not E,"스크립트 오류 0",list(dict.fromkeys(E))[:4]);b.close()
print();print("✓ 일곱 계단 이상 없음" if not bad else f"✗ {len(bad)}건 "+" / ".join(bad[:5]));sys.exit(1 if bad else 0)
