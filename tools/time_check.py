#!/usr/bin/env python3
# 0.1초 계산표 · 글을 읽을 시간이 있는지, 끝이 가장 뿌듯한지, 적힌 시간이 맞는지 하루를 통째로 재요 (69.0)
import os,sys,re
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
MK="""()=>{window.TMLOG=[];dpMicOn=async()=>true;AS.st=2;dpHear=async(tk,o)=>{tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1),T=q?400+N*1000/4.5+(q.match(/[.,!?]/g)||[]).length*300:6000;window.RC=(window.RC||[]);RC.push([q,!!document.querySelector('#dp .dp-q.rc'),[...document.querySelectorAll('#dp .dp-q.rc i:not(.k)')].length]);await dpWait(tk,T);const x=q||'네 제 생각은 그래요 왜냐하면 도움이 되기 때문이에요';return {db:-20,nf:-70,hf:-18,sg:[[0,T]],a:400,b:T,dur:T,g:0,lim:T,pt:1,off:0,from:0,loud:.05,TK:[[x,1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*100)}:null}}}"""
B="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'iv',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:9*n,pl:{c:{},b:{},star:9}};S.ppA=today()};"
DAYS=[("첫날","S.nw={n:0,d:'',al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:0},wa:1};ppStart('tr_08')",4),("이틀",B+"D(1);ppStart('tr_19');S.pp.i=1;S.pp.c='b';S.hb=3;S.rv=[{q:'말씀 고맙습니다. 오늘은 어렵습니다.',w:'부탁을 받았을 때',n:0,due:today()},{q:'하나만 말씀드릴게요.',w:'말을 꺼낼 때',n:0,due:today()}]",0),("닷새",B+"D(4);ppStart('tr_11');S.pp.i=4;S.pp.c='s'",0),("열이틀",B+"D(11);ppStart('tr_04');S.pp.i=3;S.pp.c='m'",0)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new():
        c=b.new_context(locale="ko-KR",viewport={"width":390,"height":780});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate(MK);return g
    for nm,js,_ in DAYS:
        g=new();lab=g.evaluate("()=>{"+js+";save();return S.nw.n||ppOn()?crAmt(nwStg())[0]:4}");g.evaluate("()=>{void dpStart()}");t=0;H=[];st=0
        while t<700:
            g.clock.run_for(200);t+=.2;r=g.evaluate("()=>{const e=document.getElementById('dp');return e?[((e.querySelector('h2')||e.querySelector('.nw-in')||{}).textContent||'').trim(),e.innerText]:null}")
            if r is None:break
            if not H or H[-1][0]!=r[0]:H.append([r[0],t,r[1]]);st=t
            if t-st>=2 and round((t-st)*5)%5==0:g.evaluate("()=>{const e=document.getElementById('dp');if(!e)return;const B=[...e.querySelectorAll('.cr-l button:not(:disabled),.pl-c button:not(:disabled),.sn-g button:not(:disabled),.nw-gd button:not(:disabled),.fn-f button')].filter(b=>b.offsetParent);if(B.length&&!e.querySelector('.cr-l .sel'))(B.find(b=>b.dataset.i==='0')||B[0]).click();else{const c=e.querySelector('.nw-go2,#ct-no');if(c&&c.offsetParent)c.click()}}")
        L=g.evaluate("TMLOG");short=[x for x in L if x[4]!=1 and x[3]<400+x[1]/5.5*1000-120 and x[2]<9000];ok(len(L)>8 and not short,f"{nm} · 글 {len(L)}곳에 읽을 시간이 있음",short[:5]);ok(all(x[2]%100==0 for x in L),f"{nm} · 모두 0.1초 단위")
        T=[h[0] for h in H];i=max([k for k,x in enumerate(T) if x=="해냈어요!"] or [-1]);ok(i>0 and len(T)-i-1<=3 and t-H[i][1]<=18,f"{nm} · ‘해냈어요’ 뒤에는 화면 셋, 18초 안",(T[i:],round(t-H[i][1],1)));ok(any("오늘 이 말을 하고 와요" in x for x in T[:i]) and "내일" in H[i][2],f"{nm} · 오늘의 한마디가 끝보다 먼저, 끝에는 내일 예고",T[-14:])
        ok(abs(t/60-lab)<=1.1,f"{nm} · 적힌 {lab}분, 잰 {t/60:.1f}분");rc=g.evaluate("RC");n=g.evaluate("S.nw.n");ok((any(x[1] for x in rc))==(n>1),f"{nm} · {'둘째 날부터 떠올려 말하기' if n>1 else '첫날은 모두 보고 말하기'}",rc[:6]);ok(all(x[2]>0 for x in rc if x[1]),f"{nm} · 가린 글자가 있음")
        if nm=="첫날":ok("내일은 언제 할까요?" in T and g.evaluate("S.hb")==0,"내일 언제 할지 한 번 물음",T[-4:]);ok(len(g.evaluate("S.rv"))==1 and g.evaluate("S.rv[0].due===addDays(today(),1)"),"오늘 한 말이 내일 되살리기로")
        if nm=="이틀":ok("그 말, 기억나요?" in T and g.evaluate("S.rv.length>1&&S.rv.slice(0,2).every(x=>x.n===1&&x.due===addDays(today(),2))"),"되살리면 다음은 이틀 뒤",g.evaluate("JSON.stringify(S.rv)"));ok("내일은 언제 할까요?" not in T,"정한 뒤에는 다시 묻지 않음")
        g.context.close()
    # 되살리는 날 · 1, 2, 4, 7, 14일 · 틀리면 한 걸음 앞으로
    g=new();ok(g.evaluate("JSON.stringify(TM.rec)")=="[1,2,4,7,14]","되살리는 간격이 점점 넓어짐")
    # 가린 글자는 2초 동안 말이 없으면 보여 줌 · 조용히 하기에서는 가리지 않음
    g.evaluate("()=>{S.nw={n:5,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:0}};dpHear=()=>new Promise(()=>0);const tk=dpOpen(null);tmRC=2;void dpRead(tk,{tag:'내 고민',t:'떠올려 봐요',q:'말씀 고맙습니다. 오늘은 어렵습니다.',once:1,soft:1,g:['mind',0,'q']}).catch(()=>0)}");g.clock.run_for(1400);a=g.evaluate("()=>{const q=document.querySelector('#dp .dp-q');return [q.classList.contains('rc'),q.classList.contains('sh')]}");g.clock.run_for(5000);z=g.evaluate("()=>document.querySelector('#dp .dp-q').classList.contains('sh')");ok(a==[True,False] and z,"떠오르지 않으면 2초 뒤 글자를 보여 줌",(a,z))
    H=g.evaluate("""()=>{const o=[],T=['말씀 고맙습니다. 오늘은 어렵습니다.','네, 답해 드리겠습니다.','잠깐 쉬고 다시 이야기하자.','저는 좋아요. 시간이 맞거든요.'];for(const v of [0,1,2])for(const t of T){S.rc={v,h:[]};DP.fb=null;dpClose();dpOpen(null);dpUI('x','y','<p class="dp-q say">'+dpWords(t)+'</p>','');rcShow();const I=[...document.querySelectorAll('#dp .dp-q i')];o.push([v,I.length,I.filter(e=>!e.classList.contains('k')).length])}S.rc={v:0,h:[]};return o}""")
    ok(all(1<=h<=4 for v,n,h in H if v==0) and all(h<n for v,n,h in H) and sum(h for v,n,h in H if v==0)<sum(h for v,n,h in H if v==1)<sum(h for v,n,h in H if v==2),"처음에는 낱말 하나만 가리고, 단계마다 조금씩 늘림",H)
    ok(g.evaluate("()=>{QM=1;const r=rcOk({q:'말씀 고맙습니다. 오늘은 어렵습니다.',tag:'x'});QM=0;return r}")==False,"조용히 하기에서는 가리지 않음")
    g.context.close();g=new();g.evaluate("()=>{S.nw={n:5,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:0}};S.rc={v:1,h:[]};(async()=>{const tk=dpOpen(null);for(let i=0;i<8;i++){tmRC=2;await dpRead(tk,{tag:'내 고민',t:'떠올려 봐요',q:'말씀 고맙습니다. 오늘은 어렵습니다.',once:1,soft:1,g:['mind',0,'q']})}window.OK8=1})()}")
    for _ in range(200):
        g.clock.run_for(500)
        if g.evaluate("window.OK8||0"):break
    ok(g.evaluate("S.rc.v")==2,"여덟 번 모두 해내면 글자를 더 가림",g.evaluate("JSON.stringify(S.rc)"))
    g.evaluate("()=>{DP.fb=null;dpClose()}")
    ok(g.evaluate("()=>{S.nw.d=addDays(today(),-3);return hmCheer().join(' ')}")=="다시 와 줘서 반가워요 쉬어도 계단은 그대로예요","쉬었다 온 날은 잃은 것이 없다고 말함")
    ok(not E,"오류 없음",E[:4]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
