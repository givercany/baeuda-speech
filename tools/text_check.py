#!/usr/bin/env python3
# 글씨 크기 · 모든 화면을 네 가지 폰 크기와 큰 글씨로 열어, 너무 작은 글씨·잘린 글씨·넘친 글씨·작은 단추를 찾아요
import os,sys,random,json
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));N=int(os.environ.get("N","30"));PAGE=os.environ.get("PAGE","new.html");BAD={};SIZ={};CNT=0
B="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'iv',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.ppA=today()};";H="save();show('s-home');renderHome()"
ST={"처음":"","3일":B+"D(3);"+H,"20일":B+"D(20);ppStart('tr_19');S.pp.i=2;"+H,"오늘 마침":B+"D(14);S.nw.d=today();"+H,"디렉터":B+"D(8);"+H+";$('set-director').click()"}
LOOK="""()=>{const bad=[],sz={},dp=document.getElementById('dp'),ov=$('ov').classList.contains('on')?$('ov'):null,on=document.querySelector('.screen.on'),R=dp?[dp]:ov?[ov]:[on,$('tabs')];
 const zm=e=>{let z=1;for(let x=e;x;x=x.parentElement){const v=parseFloat(getComputedStyle(x).zoom);if(v&&v!==1)z*=v}return z},vis=e=>e.checkVisibility?e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}):e.offsetParent;
 for(const r of R){if(!r)continue;const w=document.createTreeWalker(r,4);const seen=new Set();while(w.nextNode()){const t=w.currentNode,e=t.parentElement;if(!t.data.trim()||seen.has(e)||e.closest('svg,script,style,textarea,.cf,[aria-hidden=true]')||!vis(e))continue;seen.add(e);const g=document.createRange();g.selectNodeContents(t);const b=g.getBoundingClientRect();if(!b.width||b.height<2)continue;const c=getComputedStyle(e),f=parseFloat(c.fontSize)*zm(e),T=t.data.trim().slice(0,22),W=/[가-힣A-Za-z0-9]/.test(T);if(!W)continue;const k=Math.round(f*2)/2;sz[k]=(sz[k]||0)+1;const id=(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/)[0]:e.tagName.toLowerCase()+(e.parentElement.className?'<.'+String(e.parentElement.className).split(' ')[0]:''));
   if(f<(e.closest('#tabs')?12.9:13.4))bad.push(['작은 글씨',id,k,T]);
   if(b.left<-1.5||b.right>innerWidth+1.5){let x=e,sc=0;while(x&&x!==document.body){const o=getComputedStyle(x).overflowX;if(o==='auto'||o==='scroll')sc=1;x=x.parentElement}if(!sc)bad.push(['화면 밖',id,Math.round(b.right),T])}
   if(b.height>f*2.1&&t.data.length<160&&!e.closest('.dp-q i')){const d=t.data;let pt=null;for(let i=0;i<d.length;i++){if(!/[가-힣]/.test(d[i])){pt=null;continue}g.setStart(t,i);g.setEnd(t,i+1);const y=g.getBoundingClientRect().top;if(pt!==null&&y-pt>f*.6){bad.push(['낱말 끊김',id,k,d.slice(Math.max(0,i-5),i)+'/'+d.slice(i,i+5)]);break}pt=y}}
   let x=e;for(let i=0;i<3&&x;i++,x=x.parentElement){const o=getComputedStyle(x),q=x.getBoundingClientRect();if((o.overflowX==='hidden'||o.overflowX==='clip')&&b.right>q.right+2&&!x.matches('.wk-w')||(o.overflowY==='hidden'||o.overflowY==='clip')&&(b.bottom>q.bottom+4)&&q.height>4&&!x.matches('html,body')){bad.push(['잘린 글씨',id,k,T]);break}}
   const bt=e.closest('button');if(bt){const q=bt.getBoundingClientRect();if(b.right>q.right+1.5||b.left<q.left-1.5||b.bottom>q.bottom+2||b.top<q.top-2)bad.push(['단추 밖 글씨',id,k,T])}}
  r.querySelectorAll('button').forEach(e=>{if(!vis(e))return;const q=e.getBoundingClientRect();if(q.height&&q.height<43&&q.width<innerWidth)bad.push(['작은 단추',e.id?'#'+e.id:'.'+String(e.className).split(' ')[0],Math.round(q.height),e.textContent.trim().slice(0,16)])})}
 if(document.documentElement.scrollWidth>innerWidth+1)bad.push(['가로 넘침',on&&on.id,document.documentElement.scrollWidth,'']);return [bad,sz]}"""
def add(r,where):
    global CNT
    CNT+=1
    for b in r[0]:
        k=(b[0],b[1]);BAD.setdefault(k,[0,b[2:],where]);BAD[k][0]+=1
    for k,v in r[1].items():SIZ[float(k)]=SIZ.get(float(k),0)+v
A=[(320,568,0),(360,740,0),(390,844,0),(430,932,0),(360,740,2)]
if len(sys.argv)>1:i,n=map(int,sys.argv[1].split('/'));A=[a for j,a in enumerate(A) if j%n==i]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=set()
    for W,HH,fz in A:
        def new(js):
            cx=b.new_context(locale="ko-KR",viewport={"width":W,"height":HH});cx.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){};window.open=()=>null");g=cx.new_page();g.on("dialog",lambda d:d.dismiss());g.on("pageerror",lambda e:E.add(str(e)[:160]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate("()=>{"+(f"S.fz={fz};fzSet();" if fz else "")+js+"}");g.clock.run_for(900);return g
        T=f"{W}{' 큰 글씨' if fz else ''}";g=new(ST["20일"]);n=g.evaluate("PRAC.length")
        for i in range(n):
            g.evaluate("i=>{DP.fb=null;if(DP.el)dpClose();PRAC[i].go()}",i);g.clock.run_for(1200);add(g.evaluate(LOOK),T+" 연습 "+g.evaluate("i=>PRAC[i].k",i))
        g.context.close()
        for name,js in ST.items():
            g=new(js);random.seed(name+str(W));seen={};path=[]
            for k in range(N):
                add(g.evaluate(LOOK),T+" "+name+" "+" > ".join(path[-3:]))
                r=g.evaluate("()=>{const dp=document.getElementById('dp'),ov=$('ov').classList.contains('on')?$('ov'):null,on=document.querySelector('.screen.on'),top=dp||ov||on;const L=[...(dp||ov?top:document).querySelectorAll('button')].filter(e=>e.offsetParent&&!e.disabled&&!/기록 지우기|모두 지|삭제|내려받|크게|보통/.test(e.textContent)&&(dp||ov||e.closest('.screen.on,#tabs')));window.ZL=L;return [top.id,on.id,L.map(e=>(e.id+' '+e.textContent).trim().replace(/\\\\s+/g,' ').slice(0,26)),((top.querySelector('h1,h2,h3')||{}).textContent||'').trim().slice(0,20)]}")
                if not r[2] or len(path)>10:g.context.close();g=new(js);path=[];continue
                w=[1/(1+seen.get((r[0],r[3] if r[0]!="dp" else "",x),0))**2 for x in r[2]];i=random.choices(range(len(w)),w)[0];x=r[2][i];q=(r[0],r[3] if r[0]!="dp" else "",x);seen[q]=seen.get(q,0)+1;path.append(x);g.evaluate("i=>{ZL[i].click()}",i);g.clock.run_for(800)
            g.context.close()
        print(T,"화면",CNT,"찾은 것",len(BAD),flush=True)
    b.close()
for k,v in sorted(BAD.items(),key=lambda z:-z[1][0])[:int(os.environ.get("SHOW","60"))]:print(k[0],k[1],v[0],"번",v[1],"|",v[2][:70])
print("글씨 크기",dict(sorted(SIZ.items())));print("오류",list(E)[:4]);print("✓ 글씨 문제 없음" if not BAD and not E else f"✗ {len(BAD)}가지");sys.exit(bool(BAD or E))
