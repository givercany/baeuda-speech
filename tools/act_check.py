#!/usr/bin/env python3
# 대사 연기 검수 (67.0) · python3 tools/act_check.py [조각/전체]
# 대사 12개를 카메라 없이, 카메라로 잘했을 때, 표정이 없을 때, 카메라를 막았을 때 끝까지 해 봐요
import time,os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
SI,SN=map(int,(sys.argv[1] if len(sys.argv)>1 else "0/1").split("/"))
def ok(c,t,x=""):
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
INIT="try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}"
SET="""()=>{S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'cl',n:9,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.ac=null;save();show('s-practice');
 window.MOVE=1;window.STOPS=0;setInterval(()=>VO.n++,32);dpMicOn=async()=>true;AS.st=2;crSay=async(tk,t)=>dpWait(tk,900);nmAsk=async()=>false;
 window.HV=0;dpHear=async(tk,o)=>{if(typeof tmMark==='function')tmMark();const q=o.q||'',N=(q.match(/[가-힣]/g)||[]).length,s=Array(N).fill(1),a=VO.n*32;B3.reach(.2);await dpWait(tk,900);B3.reach(.7);await dpWait(tk,900);HV++;const b=VO.n*32;return {db:-24+(HV%5)*2,nf:-70,hf:-18,sg:[[a,b]],a,b,dur:b-a,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[['네',1,0]],A:q?{s,ok:N,n:N,last:N,bad:[],end:true,pass:true,at:s.map((_,i)=>i*(100+HV*30))}:null}};
 fmLoad=async()=>FM={send:async()=>{await new Promise(r=>setTimeout(r,60));FM_CB&&FM_CB({multiFaceLandmarks:window.NOFACE?[]:[[]]})}};mvLoad=async()=>1;
 acFeat=()=>{const f=Array(64).fill(0).map(()=>Math.random()*.002),t=AC.t,w=t&&ACW[t];if(w&&MOVE){let z=0;w.w.forEach(x=>z+=x*x);w.i.forEach((x,i)=>f[x]+=w.w[i]/z*.8)}return f};
 navigator.mediaDevices.getUserMedia=async()=>{if(window.DENY)throw new DOMException('no','NotAllowedError');const c=document.createElement('canvas');c.width=c.height=64;c.getContext('2d').fillRect(0,0,9,9);const st=c.captureStream(5);const t=st.getTracks()[0],q=t.stop.bind(t);t.stop=()=>{STOPS++;q()};return st};HTMLMediaElement.prototype.play=async()=>{};Object.defineProperty(HTMLVideoElement.prototype,'readyState',{get:()=>4})}"""
SEE="""()=>{const e=document.getElementById('dp');if(!e)return null;const n=e.querySelector('.dp-in')||e,B=[];if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflowX!=='hidden')B.push('가로 넘침');const nb=e.querySelector('.nw-b'),m=e.querySelector('.dp-m');if(m&&nb&&nb.offsetParent&&m.scrollHeight>m.clientHeight+8)B.push('세로 넘침 '+(m.scrollHeight-m.clientHeight));if(/undefined|NaN|null|\\[object/.test(e.innerText))B.push('이상한 글');
 const g=e.querySelector('.ac-w .g3'),c=e.querySelector('.ac-m');if(c){const a=g.getBoundingClientRect(),b=c.getBoundingClientRect();if(Math.abs(a.width-b.width)>3||Math.abs(a.top-b.top)>3||Math.abs(a.height-b.height)>3)B.push('그림과 얼굴 칸이 어긋남');if(b.height<76)B.push('얼굴 칸이 너무 작음 '+Math.round(b.height));if(!c.querySelector('video'))B.push('얼굴 칸이 비었음')}
 const t=e.querySelector('h2')?e.querySelector('h2').textContent:'';return [t,e.innerText,!!e.querySelector('.fn-f'),B]}"""
def run(g,k,limit=420):
    H=[];X=set();g.evaluate("k=>uGo(uPrac(k)||EMO.find(o=>o.k===k))",k);g.clock.run_for(500);r=g.evaluate(SEE);X|={k+" 시작 · "+x for x in r[3]};H.append(r[1]);g.click(".nw-go2")
    for i in range(limit):
        g.clock.run_for(600);r=g.evaluate(SEE)
        for _ in range(4):  # 화면을 맞추는 일은 진짜 시간에 돌아요 · 느린 컴퓨터에서는 잠깐 기다렸다 다시 봐요
            if r is None or not any("세로" in x for x in r[3]):break
            time.sleep(.25);g.clock.run_for(40);r=g.evaluate(SEE)
        if r is None:return H,X,False
        if not H or H[-1]!=r[1]:H.append(r[1])
        X|={k+" · "+r[0]+" · "+x for x in r[3]}
        if r[2]:return H,X,True
        g.evaluate("()=>{const B=[...document.querySelectorAll('#dp .cr-l button,#dp .dp-o button')].filter(b=>b.offsetParent);if(B.length&&!B.some(b=>b.classList.contains('sel'))){const w=UO?0:0,t=ACI[window.AK]&&B.find(b=>b.textContent===ACI[AK].w[0])||(window.CAM!==undefined&&B.find(b=>/얼굴도 볼래요|목소리만/.test(b.textContent))?B[window.CAM?0:1]:B[0]);(t||B[0]).click()}}")
    return H,X,False
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(W=390,H=780,**v):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});c.add_init_script(INIT);g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate(SET);g.evaluate("v=>Object.assign(window,v)",v);return g
    g=new();K=g.evaluate("ACX.map(x=>x.k)");ok(len(K)==12 and len(set(K))==12,"대사 12개")
    r=g.evaluate("()=>{const B=[],Q=new Set();for(const x of ACX){if(x.w.length!==3)B.push(x.k+' 마음');for(const p of x.P){if(Q.has(p[1]))B.push('겹친 대사 '+p[1]);Q.add(p[1]);if(p[1].length>32)B.push('긴 대사 '+p[1]);if(!p[2].every(t=>ACF[t]))B.push(x.k)}if(x.g==='duo'&&x.P.length!==2||x.g==='two'&&x.P[0][2].length!==2)B.push(x.k+' 갈래')}for(const k in ACB)if(!ACI[ACB[k]])B.push(k);return B}");ok(not r,"대사 자료",r);g.context.close()
    for n,k in enumerate(K):
        if n%SN!=SI:continue
        W,H=((390,780),(320,568),(360,640))[n%3];g=new(W,H,CAM=0,AK=k);h,x,end=run(g,k);T="\n".join(h);ok(end and not x,f"{k} 목소리만 {W}",(end,list(x)[:4],h[-1][:120]));ok("평소 얼굴로" not in T and "내 연기를 봐요" in T and "얼굴\n" not in T.split("내 연기를 봐요")[1][:60],f"{k} 카메라 없이는 얼굴 칸 없음");ok(g.evaluate("k=>acR(k).n",k)==1,f"{k} 기록 남음");g.context.close()
        g=new(W,H,CAM=1,AK=k);h,x,end=run(g,k);T="\n".join(h);F=g.evaluate("k=>acR(k)",k);ME=g.evaluate("k=>ACI[k].P.some(p=>p[2].some(t=>ACW[t]))",k);ok(end and not x,f"{k} 얼굴도 {W}",(end,list(x)[:4],h[-1][:120]));ok("평소 얼굴로" in T and (F.get("f",0)>=3 if ME else "f" not in F),f"{k} 표정이 보이면 얼굴 칸이 참",F);ok(g.evaluate("STOPS")>=1 or not end,"끝나면 카메라 꺼짐");g.context.close()
    if SI==0:
        g=new(CAM=1,AK="ac_hi",MOVE=0);h,x,end=run(g,"ac_hi");T="\n".join(h);ok(end and "입꼬리를 조금 더 올려요" in T and g.evaluate("(acR('ac_hi').f||0)")<3,"표정이 없으면 한 가지만 알려 주고, 그래도 끝까지 감",(end,g.evaluate("acR('ac_hi')")));ok(g.evaluate("acR('ac_hi').lv||0")==0,"표정이 없으면 레벨은 그대로");g.context.close()
        g=new(CAM=1,AK="ac_su",DENY=1);h,x,end=run(g,"ac_su");ok(end and "목소리로 할게요" in "\n".join(h),"카메라를 막아도 목소리로 끝까지",h[-1][:100]);g.context.close()
        g=new(CAM=1,AK="ac_cup",NOFACE=1);h,x,end=run(g,"ac_cup");ok(end and "얼굴이 잘 안 보여요" in "\n".join(h),"얼굴이 안 보이면 목소리로",h[-1][:100]);g.context.close()
        g=new();g.evaluate("()=>{S.ac={cam:1};save()}");h,x,end=run(g,"em_joy");ok(end and not x and "평소 얼굴로" in "\n".join(h),"감정 연기에도 얼굴이 함께 나옴",(end,list(x)[:3]));g.context.close()
        g=new();g.evaluate("()=>{UPG='tr';UPC='emo';UPS='';nwPrac()}");g.clock.run_for(300);n=g.locator("#u-pr [data-ac],#u-mono").count();ok(n==5,"연기 칩에 다섯 가지",n)
        for a,c in (("one",4),("two",4),("duo",4),("em",9)):
            g.click(f'[data-ac="{a}"]');g.clock.run_for(200);m=g.locator("#u-pr .tb-m");m.count() and m.first.click();g.clock.run_for(200);z=g.locator("#u-pr [data-u]").count();ok(z==c,f"{a} 목록 {c}개",z);g.evaluate("upBack()");g.clock.run_for(200)
        r=g.evaluate("()=>{const B=[];for(const k in ACB)for(const n of [0,4]){S.nw.n=n;const L=[];fcEmo(L,k);if(!L.length||L[0].b!=='g')B.push(k+n)}return B}");ok(not r,"날마다 하는 연습에 번갈아 들어감",r);g.context.close()
    ok(not E,"오류 없음",E[:3]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
