#!/usr/bin/env python3
# 마이크가 늦게 열릴 때 · '다음'이 바로 넘어가고, 여는 중인 마이크를 다음 화면이 이어받고, 기다린 사람은 그대로 말할 수 있는지
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));BAD=[];PAGE=os.environ.get("PAGE","new.html")
def ok(c,t,x=""):print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox","--use-fake-device-for-media-stream","--use-fake-ui-for-media-stream","--autoplay-policy=no-user-gesture-required"]);E=[]
    def new(ms,deny=0):
        cx=b.new_context(locale="ko-KR",viewport={"width":390,"height":780},permissions=["microphone"]);cx.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){};window.GM=0;{const m=navigator.mediaDevices,g=m.getUserMedia.bind(m);m.getUserMedia=c=>{GM++;return new Promise((r,x)=>setTimeout(()=>%s,%d))}}"%("x(new Error('no'))" if deny else "g(c).then(r,x)",ms));g=cx.new_page();g.on("pageerror",lambda e:E.append(str(e)[:160]));g.goto("file://"+os.path.join(R,PAGE));g.wait_for_timeout(1200)
        g.evaluate("""()=>{S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'iv',n:4,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};save();show('s-practice');dpOpen(null);dq('.nw-b').style.display='';window.R=[];window.say=i=>{const t=++DP.k;dpUI('시험','화면 '+i,'','');const a=performance.now();dpMicOn(t).then(v=>R.push([i,v,Math.round(performance.now()-a)]),e=>R.push([i,String(e),Math.round(performance.now()-a)]))}}""");return g
    g=new(2500);g.evaluate("say(1)");g.wait_for_timeout(300);g.evaluate("say(2)");g.wait_for_timeout(300);r=g.evaluate("R");ok(len(r)==1 and r[0][1]=="x" and r[0][2]<520,"여는 중에 ‘다음’을 누르면 0.3초 안에 넘어감",r)
    g.wait_for_timeout(2600);r=g.evaluate("[R,GM,VO.on,!!(VO.s&&VO.s.getTracks()[0].readyState==='live')]");ok(len(r[0])==2 and r[0][1][1] is True and r[1]==1 and r[3],"다음 화면이 같은 마이크를 이어받음(한 번만 엶)",r)
    g.wait_for_timeout(500);n=g.evaluate("VO.n");g.wait_for_timeout(600);ok(g.evaluate("VO.n")>n,"이어받은 마이크로 소리가 들어옴");g.evaluate("()=>{DP.fb=null;dpClose()}");g.wait_for_timeout(200);ok(g.evaluate("!VO.s&&!VO.on"),"연습을 닫으면 마이크가 꺼짐");g.context.close()
    g=new(1500);g.evaluate("say(1)");g.wait_for_timeout(2300);r=g.evaluate("[R,GM]");ok(r[0] and r[0][0][1] is True and r[1]==1,"기다린 사람은 그대로 말할 수 있음",r);g.context.close()
    g=new(2000);g.evaluate("say(1)");g.wait_for_timeout(200);g.evaluate("()=>{DP.fb=null;dpClose()}");g.wait_for_timeout(2600);ok(g.evaluate("!VO.s&&!VO.on"),"여는 중에 나가면 나중에 열려도 바로 꺼짐",g.evaluate("[!!VO.s,VO.on]"))
    g.evaluate("()=>{dpOpen(null);R.length=0;say(3)}");g.wait_for_timeout(2800);r=g.evaluate("R");ok(r and r[0][1] is True,"나갔다 다시 들어와도 열림",r);g.context.close()
    g=new(800,1);g.evaluate("say(1)");g.wait_for_timeout(1300);r=g.evaluate("R");ok(r and r[0][1] is False,"마이크를 막은 사람은 막힌 것으로 앎",r);g.context.close()
    ok(not E,"스크립트 오류 0",E[:3]);b.close()
print("\n"+("✓ 마이크 이상 없음" if not BAD else f"✗ {len(BAD)}건"));sys.exit(bool(BAD))
