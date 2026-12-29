#!/usr/bin/env python3
# 고민 풀기와 실전 대화 검수 (62.0) · python3 tools/solve_check.py [조각/조각수] [폭 높이]
import json,os,re,sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html")
a,m=(map(int,sys.argv[1].split("/")) if len(sys.argv)>1 else (0,1));W,H=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (360,640);BAD=[]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*x):pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start();U=f"http://127.0.0.1:{srv.server_port}/{PAGE}"
def ok(c,t,x=""):
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
MOCK="""()=>{dpMicOn=async()=>!QM;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'';await dpWait(tk,700);const n=(q.match(/[가-힣]/g)||[]).length,s=Array(n).fill(1),A=TKL.flatMap(d=>d.T).flatMap(t=>[t.ex,...t.c.map(x=>x[0])]).concat(['삼겹살','음','']),x=A[Math.floor(Math.random()*A.length)];if(!q&&x==='')return {silent:1,sg:[]};return {db:-22,nf:-70,hf:-18,sg:[[0,1500]],a:0,b:1500,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[q||x,1,0]],A:q?{s,ok:n,n,last:n,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}}}"""
LOOK="""()=>{const e=document.getElementById('dp');if(!e)return null;dpFit();const q=s=>(e.querySelector(s)||{}).innerText||'',b=e.querySelector('.dp-m');const B=[...e.querySelectorAll('.nw-gd button:not(:disabled),.cr-l button:not(:disabled),.sn-g button:not(:disabled),.nw-go2')].filter(x=>x.offsetParent);const r={h:q('h2')||q('.nw-in b'),o:b.scrollHeight-b.clientHeight,w:e.scrollWidth-e.clientWidth>1?Math.max(0,...[...e.querySelectorAll('*')].filter(x=>!x.closest('.nw-c')&&x.getBoundingClientRect().width).map(x=>Math.round(x.getBoundingClientRect().right-innerWidth))):0,t:e.innerText,f:!!e.querySelector('.fn-f'),s:DP.sec,n:B.length};if(B.length&&!r.f&&!e.querySelector('.cr-l button.sel'))B[/풀렸어요\\?/.test(r.h)&&Math.random()<.8?0:Math.floor(Math.random()*B.length)].click();return r}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"])
    def new():
        cx=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});cx.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=cx.new_page();E=[];g.on("pageerror",lambda e:E.append(str(e)[:200]));g.on("console",lambda c:E.append(c.text[:200]) if c.type=="error" and "ERR_" not in c.text and "Failed" not in c.text and "404" not in c.text else None)
        g.clock.install();g.goto(U);g.clock.run_for(1500);g.evaluate("()=>{S.name='';S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'iv',n:3,d:today(),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};save();show('s-practice')}");g.evaluate(MOCK);return cx,g,E
    def run(g,X,name,N=420,day=0):
        T=[];same=0
        for z in range(N):
            r=g.evaluate(LOOK)
            if r is None:X.add(name+" 닫힘");return T
            same=same+1 if T and T[-1]==r["h"] else 0
            if not T or T[-1]!=r["h"]:T.append(r["h"])
            if day and same>24:g.evaluate("()=>{const n=document.querySelector('#dp .nw-n');n&&n.offsetParent&&n.click()}");same=0  # 놀이는 다른 검사가 봐요
            if r["s"]==3 and r["o"]>3 and not day:X.add(f"{name} 넘침 {r['h']} {r['o']}")
            if not day and r["w"]>1:X.add(f"{name} 옆 {r['h']} {r['w']}")
            for q in ("undefined","NaN","[object","null"):
                if q in r["t"]:X.add(f"{name} 빈 값 {r['h']}")
            if r["f"]:return T
            g.clock.run_for(900)
            if r["s"] is not None and r["s"]<3 and z>2 and not r["n"]:g.evaluate("()=>{const n=document.querySelector('#dp .nw-n');n&&n.offsetParent&&n.click()}")
        X.add(f"{name} 안 끝남 {T[-3:]}");return T
    if a==0:
        cx,g,E=new()
        r=g.evaluate("()=>{const B=[];TKL.forEach(d=>{if(!DLB[d.k])B.push(d.k+' 탓하는 말의 대답 없음');d.T.forEach((T,i)=>{const x=dlInt(T,T.ex);if(!(x>=0&&T.I[x][1]===1))B.push(d.k+i+' '+T.ex);if(!T.c.some(c=>c[1]>=0&&T.I[c[1]][1]===1))B.push(d.k+i+' 좋은 말 없음');T.c.forEach(([q,j])=>{const y=dlInt(T,q),A=j<0?-1:T.I[j][1],C=y===null?null:y<0?-1:T.I[y][1];if(A!==C)B.push(d.k+i+' '+q)})})});return B}");ok(not r,"실전 대화의 말과 뜻이 모두 맞음",r[:5])
        L=json.load(open(os.path.join(R,"tools","talk.json"),encoding="utf8"));n=0
        for k,i,q,e in L:n+=g.evaluate("([k,i,q])=>{const T=DLI[k].T[i],r=dlInt(T,q);return r===null?null:r<0?-1:T.I[r][1]}",[k,i,q])==e
        print(f"  처음 지은 대답 {len(L)}개 · 뜻이 맞음 {n}");ok(n>=len(L)*.92,"대답의 뜻 알아보기",n)
        r=g.evaluate("()=>CR.filter(c=>[0,1].some(n=>!DLI[ppDl({k:c.k},n)])).map(c=>c.k)");ok(not r,"고민마다 실전 대화가 있음",r)
        r=g.evaluate("""()=>{const B=[];for(let w=0;w<4;w++)for(let q=0;q<5;q++)dlMk({k:'m',w,g:q,q:'좀 도와줘.'}).T.forEach((T,i)=>{const x=dlInt(T,T.ex);if(!(x>=0&&T.I[x][1]===1))B.push([w,q,i])});return B}""");ok(not r,"내 진짜 상황의 말과 뜻이 맞음",r)
        ok("cv.offsetHeight-H" in open(os.path.join(R,PAGE),encoding="utf8").read(),"그림이 자리 크기에 스스로 맞춤");ok(not E,"첫 화면 오류 0",E[:2]);cx.close()
    J=[("d",k,l) for k in range(14) for l in range(4)]+[("p",k,0) for k in range(1,27)]+[("y",k,l) for k in range(7) for l in (0,1)]
    for n,(ty,k,l) in enumerate(J):
        if n%m!=a:continue
        cx,g,E=new();X=set()
        if ty=="d":
            nm=g.evaluate("([k,l])=>{const o=dlObj(TKL[k].k,Math.min(l,2));if(l===3)QM=1;else if(l)AS.st=2;uGo(o);return TKL[k].n}",[k,l])+f" {l+1}";g.clock.run_for(600);run(g,X,nm)
        elif ty=="y":  # 매일 연습 안에서 · 하루를 끝까지, 도중에 닫혔다 열어도 한 칸만
            nm=f"매일 연습 속 고민 풀기 {k}"+(" · 닫혔다 열기" if l else "");g.evaluate("k=>{S.nw.n=5;S.nw.d=addDays(today(),-1);ppStart(['tr_19','tr_08','tr_12','tr_23','tr_11','tr_04','tr_24'][k]);S.pp.i=k;if(typeof jlN==='function'&&k===6)jlN().i=7;S.pp.c='m';S.pp.f=0;S.pp.b={t:'s',sec:2};save();show('s-home');renderHome()}",k);g.clock.run_for(400)
            if "오늘 할 일" not in g.evaluate("(document.getElementById('hm-w')||{}).textContent||''"):X.add("첫 화면에 오늘 할 것이 없음")
            g.evaluate("()=>{dpStart()}");g.clock.run_for(900)
            if l:
                for z in range(260):
                    g.evaluate(LOOK);g.clock.run_for(900)
                    if g.evaluate("k=>!S.pp||S.pp.i!==k||S.pp.d===today()",k):break
                g.reload();g.clock.run_for(1800);g.evaluate(MOCK);g.evaluate("()=>{if(nwS().d!==today())dpStart()}");g.clock.run_for(900)
            if g.evaluate("()=>!!document.getElementById('dp')"):run(g,X,nm,700,1)
            i=g.evaluate("()=>S.pp?S.pp.i:-1")
            if k<6 and i!=k+1:X.add(f"칸이 {k}에서 {i}로 감")
        else:
            nm=g.evaluate("n=>{S.nw.w=['pt','iv','nw','cl','ph','gr'][n%6];S.nw.d='';ppStart(CR[n-1].k);return CR[n-1].p}",k)
            for z in range(10):
                st=g.evaluate("()=>S.pp?S.pp.i:-1")
                if st<0:break
                g.evaluate("()=>{S.pp.d='';if(typeof jlN==='function')jlN().i=S.pp.i>=6?7:Math.min(3,S.pp.i);uGo(ppObj())}");g.clock.run_for(700);T=run(g,X,f"{nm} {st}")
                if g.evaluate("i=>S.pp&&S.pp.i===i",st):X.add(f"{nm} {st} 다음 칸으로 안 감")
                g.evaluate("()=>{DP.fb=null;dpClose();show('s-practice')}");g.clock.run_for(300)
        ok(not E and not X,nm,(E[:2],sorted(X)[:5]));cx.close()
    b.close()
print("\n"+("✓ 고민 풀기와 실전 대화 이상 없음" if not BAD else f"✗ {len(BAD)}건"));sys.exit(bool(BAD))
