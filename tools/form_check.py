"""공식 검사 · 모든 연습이 신호등 세 마디(나만 그래? 너도 돼 나도 돼!)와 몸, 마음, 말을 똑같이 쓰는지"""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PAGE=os.environ.get("PAGE","index.html");bad=0
def ok(c,t,x=""):
    global bad
    bad+=not c;print(("✓ " if c else "✗ ")+t,"" if c else str(x)[:400],flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None,args=["--no-sandbox"]);E=[]
    for W,H in((390,780),(320,568)):
        g=b.new_context(locale="ko-KR",viewport={"width":W,"height":H}).new_page();g.on("pageerror",lambda e:E.append(str(e)[:200]));g.goto("file://"+os.path.join(R,PAGE));g.wait_for_timeout(900);g.evaluate("()=>{S.onboarded=true;S.asrNo=today();S.track='A';S.name='하늘'}")
        if W==390:
            x=g.evaluate("""()=>{const has=o=>uPlan(o).some(z=>/f4Mk/.test(String(z.run))),B=[];const T=(n,o)=>{try{if(!f4Say(o))B.push(n+' 첫마디 없음');else if(!has(o))B.push(n+' 공식 카드 없음');if(!T4[t4K(o)])B.push(n+' 틀 없음')}catch(e){B.push(n+' '+e.message)}};
              CR.forEach(c=>[0,1,2].forEach(m=>T(c.k+m,crObj(c.k,m))));Object.keys(DLI).forEach(k=>T(k,uPrac(k)));ACX.forEach(a=>T(a.k,uPrac(a.k)));Object.keys(SNX).forEach(k=>T(k,uPrac(k)));PRAC.filter(p=>p.k!=='aft').forEach(p=>T(p.k,uPrac(p.k)));
              const three=CR.filter(c=>c.c!=='v'&&c.n!==12&&(F1[c.n]||'').split(/(?<=[.?!])\\s/).length!==3).map(c=>c.k);const ask=CR.filter(c=>c.c==='r'&&!/\\?$/.test(F1[c.n]||'')).map(c=>c.k);const self=CR.filter(c=>c.c==='b'&&!/괜찮아/.test(F1[c.n]||'')).map(c=>c.k);
              return {B,three,ask,self,n:PRAC.length+CR.length+Object.keys(DLI).length+ACX.length+Object.keys(SNX).length,f:TLB.join(),l:TL.map(x=>x.n+x.r).join(),w:W3.length,t:Object.keys(T4).join()===LGR.map(g=>g[0]).join()}}""")
            ok(not x["B"],f"연습 {x['n']}개 모두 몸, 마음, 말 공식 카드로 끝남",x["B"][:8]);ok(not x["three"],"첫마디는 세 마디",x["three"]);ok(not x["ask"],"사람에게 할 말은 물어보며 끝남",x["ask"]);ok(not x["self"],"나에게 할 말에는 ‘괜찮아’가 있음",x["self"]);ok(x["f"]=="몸,마음,말" and x["l"]=="나만 그래?이유,너도 돼원리와 방법,나도 돼!행동" and x["w"]==3 and x["t"],"세 마디와 몸, 마음, 말, 네 틀이 도서관 묶음과 같음",x)
            h=g.evaluate("""()=>{const B=[],K=[...CR.map(c=>crObj(c.k,1)),...PRAC.filter(p=>p.k!=='aft').map(p=>uPrac(p.k)),...Object.keys(DLI).map(k=>uPrac(k)),...ACX.map(a=>uPrac(a.k))];for(const o of K){try{if(DP.el){DP.fb=null;dpClose()}uGo(o);const n=o.k,t=[...document.querySelectorAll('#dp .nw-st b')].map(b=>b.textContent).join();if(t!=='나만 그래?,너도 돼,나도 돼!')B.push(n+' 시작 '+t);if(document.querySelector('#dp .nw-st .n b')?.textContent!=='나만 그래?')B.push(n+' 빨간불 아님');const L=uPlan(o),z=L.map((_,i)=>{nwHead(L,i);return document.querySelector('#dp .nw-st .n b').textContent});if(z.some((v,i)=>i&&z[i-1]==='나도 돼!'&&v!=='나도 돼!'))B.push(n+' 거꾸로 '+z);if(z.at(-1)!=='나도 돼!')B.push(n+' 초록불로 안 끝남')}catch(e){B.push(o&&o.k+' '+e.message)}}DP.fb=null;dpClose();return [B,K.length]}""");ok(not h[0],f"연습 {h[1]}개 모두 빨간불에서 시작해 초록불로 끝남",h[0][:10])
        r=g.evaluate("""async()=>{const B=new Set(),z=n=>new Promise(r=>setTimeout(r,n));for(const c of CR)for(const m of [0,1]){if(DP.el){DP.fb=null;dpClose()}const x=crObj(c.k,1);uGo(x);await z(50);const s=m?f4Step(()=>x):f4Two(x)[0];if(!s)continue;s.run(DP.k).catch(()=>{});await z(220);const e=document.querySelector('#dp .dp-m'),v=e.scrollHeight-e.clientHeight;if(v>1||e.scrollWidth>e.clientWidth+1)B.add(c.k+(m?' 카드 ':' 말 ')+v)}DP.fb=null;dpClose();return [...B]}""");ok(not r,f"고민마다 내 말과 공식 카드가 한 화면에 {W}",r)
        g.evaluate("()=>{show('s-home');openGuide()}");g.wait_for_timeout(300);ok(g.evaluate("[...document.querySelectorAll('#ov-body .gd-l b')].map(x=>x.textContent).join()==='나만 그래?,너도 돼,나도 돼!'&&document.querySelectorAll('#ov-body .t4-w b').length===3&&document.querySelector('#ov-body').scrollWidth<=document.querySelector('#ov-body').clientWidth+1"),f"사용법에 세 마디와 몸, 마음, 말 {W}");g.context.close()
    ok(not E,"스크립트 오류 0",E[:3]);b.close()
print("\n"+("모두 통과" if not bad else f"✗ {bad}건"));sys.exit(bool(bad))
