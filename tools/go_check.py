#!/usr/bin/env python3
# 할 일, 달라지는 것, 이어 하기, 개인정보 안내, 수강권 검수 (67.0)
import os,re,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","new.html");BAD=[]
def ok(c,t,x=""):
    print(("✓ " if c else "✗ ")+t+("" if c else f"  {x}"),flush=True);c or BAD.append(t)
ST="""n=>{S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();S.crM=1;S.sessions=Array.from({length:n},(_,i)=>({date:addDays(today(),-i-1),mode:'full',day:n-i,track:'A'}));S.nw={w:'pt',n,d:addDays(today(),-1),al:'no',h:[[],[],[],[]],rl:[],sy:30,un:[],pl:{c:{},b:{},star:9}};if(n>2)ppStart('tr_08');save();show('s-home');renderHome()}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get("CHROME","/usr/bin/google-chrome") if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    def new(W=390,H=780,n=5):
        c=b.new_context(locale="ko-KR",viewport={"width":W,"height":H});c.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}");g=c.new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.clock.install();g.goto("file://"+os.path.join(R,PAGE));g.clock.run_for(1500);g.evaluate(ST,n);g.clock.run_for(400);return g
    # 시작 화면 전부
    for W,H in((320,568),(390,780)):
        g=new(W,H);r=g.evaluate("""async()=>{const bad=[],K=[...PRAC.map(p=>p.k),...CR.map(c=>c.k),...ACX.map(x=>x.k),...TKL.map(d=>d.k)],O=[...K.map(k=>()=>CRI[k]?crObj(k,1):uPrac(k)),...EMO.map(o=>()=>o),...GRD.map(o=>()=>o),...PL.map(p=>()=>uPlay(p.id)),...[0,1,2,3].map(i=>()=>uTr(i)),...UWK.map(o=>()=>o),...Object.values(SNX).map(o=>()=>o)];let n=0;for(const f of O){const o=f();if(!o)continue;show('s-practice');uGo(o);const e=document.querySelector('#dp .u-w1');n++;if(!e){bad.push(o.k+' 칸 없음');DP.fb=null;dpClose();continue}const L=[...e.querySelectorAll('small')].map(x=>x.textContent),T=[...e.querySelectorAll('b')].map(x=>x.textContent);if(o.src!=='q'&&(!L.includes('할 일')||!L.includes('달라지는 것')))bad.push((o.k||o.n)+' '+L);if(T.some(t=>!t||t.length>62||/undefined|null/.test(t)))bad.push((o.k||o.n)+' 글 '+T);const m=dq('.dp-m');if(m.scrollWidth>m.clientWidth+1)bad.push((o.k||o.n)+' 가로');const b=dq('.nw-go2');if(!/약 \\d+분/.test(b.textContent))bad.push((o.k||o.n)+' 버튼 '+b.textContent);DP.fb=null;dpClose()}return [n,bad]}""");ok(r[0]>250 and not r[1],f"시작 화면 {r[0]}개에 할 일과 달라지는 것 {W}",r[1][:6]);g.context.close()
    # 탭마다 큰 버튼
    for n in(0,5,12):
        g=new(n=n);T={}
        for t in("s-home","s-practice","s-lib","s-growth"):
            g.evaluate("t=>document.querySelector(`#tabs [data-tab=\"${t}\"]`).click()",t);g.clock.run_for(500);T[t]=g.evaluate("()=>{const e=document.querySelector('.screen.on .nw-go');return e?e.textContent.trim():''}")
        ok(all(re.search(r"약 \d+분",x) for t,x in T.items() if n or t!="s-home"),f"네 탭의 큰 버튼에 할 일과 시간 (연습 {n}일)",T);g.context.close()
    # 이어 하기 · 느낌마다 다음 하나
    g=new();r=g.evaluate("""()=>{const bad=[],K=[...PRAC.map(p=>p.k),...CR.map(c=>c.k),...ACX.map(x=>x.k),...TKL.map(d=>d.k),...EMO.map(o=>o.k)];for(const k of K)for(const v of ['e','m','h']){const x=ctPick(k,v);if(!x||x[0]===k||!uPrac(x[0])||!x[1])bad.push(k+v)}S.sbSt={d:today(),hard:{tr_04:[30,25]}};if(ctPick('tr_19','h')[0]==='tr_04')bad.push('모두 어려워한 연습을 또 권함');S.sbSt=null;return bad}""");ok(not r,"모든 연습에 이어 할 것이 있음",r[:8])
    for W,H in((320,568),(390,780)):
        g.set_viewport_size({"width":W,"height":H})
        for k,v in(("tr_19","e"),("ac_hi","m"),("d_no","e"),("decline","h")):
            g.evaluate("([k,v])=>{if(DP.el){DP.fb=null;dpClose()}S.nw.un=[];show('s-practice');ctGo(v,{k,src:CRI[k]?'r':ACI[k]?'a':DLI[k]?'d':'p'},'s-practice')}",[k,v]);g.clock.run_for(500);x=g.evaluate("()=>{const m=dq('.dp-m');return [m.scrollWidth-m.clientWidth,m.scrollHeight-m.clientHeight,DP.el.innerText,!!$('ct-go')]}");ok(x[3] and x[0]<2 and x[1]<9 and "달라지는 것" in x[2],f"이어 하기 {k} {v} {W}",x)
    g.evaluate("()=>{DP.fb=null;dpClose();S.nw.un=[1,2,3].map(i=>({d:today(),k:'x'+i,src:'p'}));ctGo('m',{k:'tr_19',src:'r'},'s-practice')}");g.clock.run_for(400);ok("오늘은 충분히" in g.inner_text("#dp") and g.locator(".nw-go2").inner_text()=="오늘은 여기까지","세 개를 하면 쉬자고 함");g.click("#ct-no");g.clock.run_for(300);ok(not g.evaluate("!!DP.el"),"여기까지를 누르면 끝")
    g.evaluate("()=>{S.nw.un=[];ctGo('m',{k:'tr_19',src:'r'},'s-practice')}");g.clock.run_for(400);g.click("#ct-go");g.clock.run_for(9000);x=g.evaluate("[!!DP.el,(NWU||{}).ct,DP.sec]");ok(x[0] and x[1]==1 and x[2]==3,"이어 하기를 누르면 준비 운동 없이 바로",x);ok("분 남음" in g.inner_text("#dp .nw-lf"),"얼마나 남았는지 보임",g.inner_text("#dp .nw-lf"));g.context.close()
    # 고객 의견으로 배우기
    g=new();r=g.evaluate("""()=>{const q='단체 사진 찍자고 말하기가 민망해요',a=wkPrac(q)[0];tnUse({v:1,on:'2027-01-01',say:{tr_20:['단체 사진 찍자고 말하기가 민망해요','사진 찍어 달라는 말을 못 해요']},up:['tr_21','없는것'],down:['tr_04'],news:[{d:'2027-01-01',t:'거절 연습의 첫 문장을 더 짧게 했어요'}]});const b=wkPrac(q)[0].k,c=ctPick('tr_19','h')[0],d=ctPick('tr_19','m')[0];tnUse({v:2});tnUse(null);return [b,c,d,TUNE.up,TUNE.news.length]}""");ok(r[0]=="tr_20" and r[1]!="tr_04" and r[2]=="tr_21" and r[3]==["tr_21"] and r[4]==1,"의견에서 배운 말과 순서를 씀",r);g.context.close()
    import subprocess,json,tempfile
    TC=os.path.join(R,"tools","tune_check.py");ok(subprocess.run([sys.executable,TC],capture_output=True).returncode==0,"배운 것 파일")
    for bad in({"say":{"tr_19":["제 번호는 01012345678 이에요"]}},{"up":["zzz"]},{"news":[{"d":"2027-01-01","t":"효과가 100% 입증됐어요"}]},{"html":"x"}):
        f=tempfile.NamedTemporaryFile("w",suffix=".json",delete=False);json.dump({**{"v":1,"on":"2027-01-01","say":{},"up":[],"down":[],"news":[]},**bad},f);f.close();ok(subprocess.run([sys.executable,TC,f.name],capture_output=True).returncode==1,"잘못된 배움은 막음 "+str(list(bad)));os.unlink(f.name)
    # 개인정보 안내
    g=new(320,568);g.evaluate("pvGo()");g.clock.run_for(400);t=g.inner_text("#ov");ok("서울" in t and "1년" in t and "14살" in t and g.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),"개인정보 안내",t[:80]);g.click("#pv-x");g.clock.run_for(300)
    # 수강권 · 평소에는 잠그지 않고, 켜면 무료 날이 지난 뒤에만
    ok(g.evaluate("SELL.on===0&&!slLock()"),"지금은 잠그지 않음");g.evaluate("slGo()");g.clock.run_for(400);ok(g.locator(".sl-t button").count()==3 and g.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),"수강권 화면");g.click("#sl-x");g.clock.run_for(300)
    r=g.evaluate("""()=>{SELL.on=1;SELL.from=today();const a=[slLeft(),slLock()];SELL.from='2020-01-01';S.sessions=[{date:addDays(today(),-8)}];a.push(slLeft(),slLock());S.cp={m:1,k:'',s:today(),at:today(),e:addDays(today(),30)};a.push(!!cdOn(),slLock());return a}""");ok(r==[7,False,0,True,True,False],"켜면 7일 무료, 그 뒤 잠김, 코드로 풀림",r)
    g.evaluate("()=>{S.cp=null;S.code='';save();show('s-home');renderHome();void dpStart()}");g.clock.run_for(500);ok(g.locator("#sl-g").count()==1 and not g.evaluate("!!DP.el"),"잠기면 수강권 화면으로");g.context.close()
    ok(not E,"오류 없음",E[:3]);b.close()
print("모두 통과" if not BAD else f"✗ {len(BAD)}건");sys.exit(bool(BAD))
