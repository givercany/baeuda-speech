#!/usr/bin/env python3
# 작은 폰에서 긴 문장이 들어가는지 · 핵심 훈련의 말하기 화면을 모두 열어 봐요
import os,sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));bad=0
class Q(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*x):pass
srv=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"])
  for W,H in ((320,568),(320,640),(360,640),(375,667),(390,780)):
    cx=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});cx.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=cx.new_page();g.on('pageerror',lambda e:print('E',e));g.goto(f"http://127.0.0.1:{srv.server_port}/new.html");g.wait_for_timeout(1200)
    r=g.evaluate("""async()=>{S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'iv',n:3,d:today(),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};save();show('s-practice');dpOpen(null);dq('.nw-b').style.display='';const B=[],PL_=['정말 또렷해요! 한 글자도 안 놓쳤어요!'];dpMicOn=async()=>true;dpHear=async tk=>{dpPill('<b>소리가 작아요 · 맨 뒷사람에게 들리게 말해요</b>','o');window.RDY=1;return new Promise(()=>0)};
   const wait=ms=>new Promise(r=>setTimeout(r,ms)),go=async(n,f)=>{window.RDY=0;const t=++DP.k;nwHead([{s:3,no:1,of:3},{s:4}],0);DP.two=1;try{f(t).catch(()=>{})}catch(e){B.push(n+' '+e)}for(let i=0;i<30&&!window.RDY;i++)await wait(40);await wait(140);const m=dq('.dp-m');let o=9;for(let z=0;z<14&&(o=m.scrollHeight-m.clientHeight)>3;z++)await wait(60);if(o>3)B.push([n,(dq('h2')||{}).textContent,o])};
   for(const c of CR){const o=crObj(c.k,3);o.r0=0;o.pr=0;o.fx=c.obs[0][1];for(const [i,x] of [...c.do,c.nx[1]||['n2']].entries())if('so'.includes(x[0]))await go(c.k+' '+i,crStep(o,x));if('so'.includes(c.tr[0]))await go(c.k+' tr',t=>crTry(t,o,c.tr,'다시 말하기',1))}
   for(const d of TKL)for(const T of d.T)await go(d.k,t=>dpRead(t,{tag:d.n,t:'이 말을 입에 붙여요',q:T.ex,once:1,soft:1,g:['a:'+d.sc,0,'q dl-r'],top:`<p class="nw-ask">${T.g}</p>`}));DP.two=0;
   // 폰이 들은 말이 아주 길 때의 대답 화면
   const LQ='그 말씀을 들으니까 마음이 조금 무거워요 그래서 오늘은 여기까지만 하고 다음에 다시 만나서 천천히 이야기하면 좋겠다고 생각했어요 괜찮을까요';
   for(const d of TKL)for(const T of d.T){const A=T.I.map(x=>[x[1],x[2]]).sort((a,b)=>b[1].length-a[1].length)[0];for(const L of [LQ,dlS(LQ)]){++DP.k;dlUI(dlObj(d.k,1),'상대 마음','마음이 그대로예요',`<p class="nw-ask dl-me"><small>폰이 들은 내 말</small>“${esc(L)}”</p>${dlQ(d.who,A[1])}${A[0]<1?`<button class="nw-sk dl-no">다르게 말했어요</button>`:''}`,1);await wait(90);const m=dq('.dp-m');let o=9;for(let z=0;z<14&&(o=m.scrollHeight-m.clientHeight)>3;z++)await wait(60);if(o>3)B.push([d.k,'긴 말',o])}}
   return B}""")
    bad+=len(r);print(("✗ " if r else "✓ ")+f"{W}×{H} 말하기 화면 넘침 {len(r)}",r[:4]);cx.close()
sys.exit(bool(bad))
