"""핵심 철학 검사 · 존재하는 이유와 믿음 여섯이 앱 안에서 정말 지켜지는지"""
import os,sys,re
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","index.html");bad=0
def ok(c,t,x=""):
    global bad
    bad+=not c;print(("✓ " if c else "✗ ")+t,"" if c else str(x)[:400],flush=True)
WHY="누구나 자신의 생각과 감정을 편안하게 표현하고, 서로를 이해하며, 자신의 인생을 주도적으로 살아갈 수 있도록 돕기 위해 존재한다."
B=["사람은 변화할 수 있다.","모든 사람에게는 자기만의 이야기가 있다.","실수할 수 있는 환경에서 새로운 시도가 가능해진다.","좋은 소통은 자신과 상대방을 함께 존중하는 데서 시작한다.","말하기를 배우는 과정에서 자신을 더 깊이 이해할 수 있다.","배운 것은 실제 삶에서 사용할 수 있어야 한다."]
MK="()=>{dpMicOn=async()=>true;crSay=async t=>dpWait(t,300);window.NO=0;dpHear=async(tk,o)=>{await dpWait(tk,500);const q=o.q||'',n=(q.match(/[가-힣]/g)||[]).length,f=window.FAIL&&NO++<1,s=Array(n).fill(f?0:1);return {db:-20,nf:-70,hf:-18,sg:[[0,1500]],a:900,b:2400,dur:1500,g:0,lim:1500,pt:1,off:0,from:0,loud:.05,TK:[[q||'네 제 생각은 그래요',1,0]],A:q?{s,ok:f?0:n,n,last:f?0:n,bad:[],end:!f,pass:!f,at:s.map((_,i)=>i*100)}:null}}}"
ST="S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();const D=n=>{S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'pt',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy1:6,sy:54,pl:{c:{},b:{},star:9}};S.ppA=today();ppStart('tr_08');S.pp.i=2;save()};"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(W=390,H=780,fz=0):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(2600)
        if fz:g.evaluate(f"()=>{{S.fz={fz};fzSet()}}")
        g.evaluate(MK);return g
    # 1. 만든 이유 · 원문 그대로, 나의 성장에서 열림
    for W,H,fz in((390,780,0),(320,568,0),(360,740,2)):
        g=new(W,H,fz);ok(not g.evaluate("/만든 이유/.test($('s-welcome').innerText)"),f"첫 화면은 고민 하나 {W}");g.evaluate("whOpen()");g.clock.run_for(500);t=g.evaluate("$('ov-body').innerText");ok(WHY in t and all(x in t for x in B),f"만든 이유 · 원문 그대로 {W}",t[:200]);ok(g.evaluate("$('ov-body').scrollWidth<=$('ov-body').clientWidth+1&&[...document.querySelectorAll('.wh-l img,.wh-i')].every(i=>!i.complete||i.naturalWidth>0)"),f"만든 이유 · 옆으로 넘치지 않고 그림이 있음 {W}");g.click("#wh-x");g.clock.run_for(400)
        g.evaluate("()=>{"+ST+"D(5);show('s-home');renderHome()}");g.click('#tabs [data-tab="s-growth"]');g.clock.run_for(400);ok(g.evaluate("!!document.querySelector('.wh-g .wh-b')"),f"나의 성장에 단추 {W}");g.evaluate("document.querySelector('.wh-g .wh-b').click()");g.clock.run_for(400);ok(WHY in g.evaluate("$('ov-body').innerText"),f"나의 성장에서 열림 {W}");g.evaluate("closeSheet()");g.context.close()
    # 2. 변화 · 처음과 지금을 견줌 / 3. 실수 · 다시 할 길 / 4. 존중 / 6. 실제 삶
    g=new();x=g.evaluate("""()=>({cr:CR.length,own:CR.filter(c=>[...c.do,...(c.nx||[]),c.tr].some(z=>z&&/[or]/.test(z[0]))).length,life:CR.filter(c=>(FCL[c.n]||[]).length<2).map(c=>c.p),dl:Object.values(DLI).filter(d=>!/마음|의견|걱정|묻고|물어|괜찮|나는|모르면|받아서|확인|이유|멈추|고르기/.test(d.want)).map(d=>d.k),who:WHQ.length,opt:WHQ.every(q=>q[1].length===4&&q[1].every(a=>/^(저는|사람들은)/.test(a)&&a.length<=34))})""")
    ok(x["cr"]==38 and not x["life"],"실제 삶 · 고민 38개 모두 오늘 써 볼 말이 있음",x["life"]);ok(not x["dl"],"존중 · 대화마다 상대 마음과 내 뜻이 함께 있음",x["dl"]);ok(x["who"]>=12 and x["opt"],"내 이야기 · 물음 열둘, 고를 말 넷씩",x)
    s=re.sub(r"<script[^>]*application/json.*?</script>","",open(os.path.join(R,PAGE),encoding="utf8").read(),flags=re.S);h=[m for m in re.findall(r'dpPill\([^)]{0,160}(?:틀렸|실패|못했어요|부족)[^)]{0,40}\)',s) if "복사" not in m];ok(not h,"실수 · 연습 중에 창피를 주는 말이 없음",h[:3])
    g.evaluate("()=>{window.FAIL=1;S.name='하늘';S.track='A';S.onboarded=true;const tk=dpOpen({k:'x'});nwHead([{s:3,no:1,of:1},{s:4}],0);window.R=null;dpRead(tk,{tag:'훈련',t:'말해요',q:'저는 끝까지 말해요.',once:1}).then(r=>R=r)}")
    for _ in range(60):
        g.clock.run_for(400)
        if g.evaluate("!!R"):break
    ok(g.evaluate("!!R&&!!R.ok&&NO>=2"),"실수 · 틀리면 저절로 다시 할 기회가 있음",g.evaluate("[R,NO]"));g.context.close()
    # 5. 나를 이해 · 사흘마다 묻고, 모으고, 다시 떠올림
    g=new();D=g.evaluate("()=>{"+ST+"const o=[];for(let n=0;n<15;n++){D(n);S.me=[];if(whDue())o.push(n+1)}return o}");ok(D==[3,6,9,12,15],"나의 이야기 · 사흘마다",D)
    for W,H,fz in((390,780,0),(320,568,0),(360,740,2)):
        g=new(W,H,fz);g.evaluate("()=>{"+ST+"D(5);S.me=[];S.rv=[];NWU={k:'wh',src:'wh',n:'나',t:'나의 이야기',w:['','',''],sc:['mind',0],L:[],key:'',back:'s-home',qk:1};const u=uPlan;uPlan=()=>{uPlan=u;const L=whSteps();let n=0;L.forEach(x=>{if(x.b)n++;x.no=n||1});L.forEach(x=>x.of=n);return L};NWB='s-home';DP.fb=null;void dpStart()}");V=0;own=W==320
        for _ in range(140):
            g.clock.run_for(400);r=g.evaluate("""own=>{const e=$('dp');if(!e)return null;const m=e.querySelector('.dp-m'),o=m.scrollHeight-m.clientHeight,B=[...e.querySelectorAll('.cr-l button')].filter(b=>b.offsetParent);window.OV=(window.OT===m.innerText?Math.min(OV,o):o);window.OT=m.innerText;if(B.length&&!e.querySelector('.cr-l .sel')){if(own){const b=$('vi-o');if(b&&!window.WHO1){window.WHO1=1;b.click();const a=e.querySelector('textarea');a.value='저는 바다 냄새를 맡으면 편해요.';a.dispatchEvent(new Event('input'));e.querySelector('.nw-go2').click()}}else B[1].click()}return OV}""",own)
            if r is None or g.evaluate("(S.me||[]).length"):break
            V=max(V,r if r else 0)
        g.clock.run_for(800);m=g.evaluate("[S.me.length,S.me[0]&&S.me[0].a,(S.rv||[]).length]");ok(m[0]==1 and m[1]==("저는 바다 냄새를 맡으면 편해요." if own else "저는 요즘 맛있는 것을 먹을 때 웃어요.") and m[2]==1,f"나의 이야기 · 고르고 말하고 모음 {W}",m);ok(V<=3,f"나의 이야기 · 넘침 없음 {W}",V)
        g.evaluate("()=>{DP.fb=null;dpClose();show('s-growth');UGG='pow';nwGrow()}");g.clock.run_for(400);ok(g.evaluate("S.me[0].a===(document.querySelector('.wh-m b')||{}).textContent"),f"나의 성장에 보임 {W}");g.context.close()
    ok(not E,"오류 없음",E[:3]);b.close()
print("✗ "+str(bad)+"건" if bad else "핵심 철학 검사 끝 · 문제 0");sys.exit(1 if bad else 0)
