#!/usr/bin/env python3
"""행복 코스 검사 · 자료 30장, 화면 차례, 기록, 기존 것 그대로. 쓰는 법: PAGE=new.html python3 tools/hap_check.py [data|flow|all|wide]  (오류가 있으면 종료코드 1)"""
import json, os, re, sys, threading, functools, http.server
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PAGE = os.environ.get("PAGE", "index.html"); M = (sys.argv[1:] or ["data", "flow", "all", "wide"]); bad = 0
def ok(c, t, x=""):
    global bad; bad += not c; print(("✓ " if c else "✗ ") + t, "" if c else x, flush=True)
D = json.load(open(os.path.join(R, "learn/happy.json"), encoding="utf8")); C = D["cards"]; T26 = json.load(open(os.path.join(R, "core/core26.json"), encoding="utf8"))["trainings"]
if "data" in M:
    ok([c["id"] for c in C] == [f"HAP-{i:03d}" for i in range(1, 31)], "HAP-001부터 030까지 하나씩")
    F = "id group relatedId title scene firstExample principle cue model check transfer mission".split()
    ok(all(isinstance(c.get(f), str) and c[f].strip() for c in C for f in F), "모든 장에 빈칸 없음")
    ok(len(D["groups"]) == 5 and all(sum(c["group"] == g for c in C) == 6 for g in D["groups"]), "다섯 주제에 여섯 장씩")
    ok(all(c["relatedId"] in D["referenceTitles"] for c in C) and all(a["cardId"] in {c["id"] for c in C} for a in D["activities"]), "이어진 번호가 모두 있음")
    ok([x["id"] for x in T26] == [f"TRAINING-{i:03d}" for i in range(1, 27)] and list(D["referenceTitles"]) == [x["id"] for x in T26], "기존 26개 훈련이 그대로 있음")
    ok(len(D["quickPath"]) == 5 and list(D["daily"]) == ["아침", "낮", "밤"] and len({a["cardId"] for a in D["activities"]}) == 5, "지금 힘들어요 다섯 물음, 돌아보기 세 때, 함께 연습 다섯")
    t = {x["id"]: x["t"] for x in T26}; L = [k for k, v in D["referenceTitles"].items() if t[k] != v]; print(f"  · 이름만 쉬운 말로 바뀐 기존 훈련 {len(L)}개")
if set(M) - {"data"}:
    from playwright.sync_api import sync_playwright
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=R); H.log_message = lambda *a: None; V = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=V.serve_forever, daemon=True).start(); U = f"http://127.0.0.1:{V.server_port}/{PAGE}"
    with sync_playwright() as p:
        b = p.chromium.launch(); E = []
        def new(w=360, h=740, fz=0):
            c = b.new_context(viewport={"width": w, "height": h}, permissions=[]); c.add_init_script("window.__mic=0;try{const m=navigator.mediaDevices;m.getUserMedia=()=>{window.__mic++;return Promise.reject(new DOMException('no','NotAllowedError'))}}catch(_){};window.__out=[];const _f=fetch;window.fetch=function(u,o){if(o&&o.method&&o.method!=='GET')__out.push(String(u));return _f.apply(this,arguments)}")
            g = c.new_page(); g.on("pageerror", lambda e: E.append(str(e)[:200])); g.goto(U); rdy(g, fz); return g
        def rdy(g, fz=0): g.wait_for_function("typeof HP!=='undefined'&&HP"); g.evaluate("f=>{const x=document.getElementById('boot');if(x)x.remove();S.onboarded=true;if(f){S.fz=f;fzSet()}show('s-practice');hpOk=1}", fz)
        k = lambda g, q: g.evaluate("q=>{const e=document.querySelector('#dp '+q);if(!e)throw Error('없음 '+q);e.click()}", q)
        X = lambda g: re.sub(r"\s+", " ", g.evaluate("()=>DP.el?DP.el.innerText:''"))
        def path(g, a="not_yet", b_="yes", ex=0):
            """상황에서 견주기까지"""
            k(g, ".nw-go2"); k(g, ".nw-go2")
            if ex: k(g, ".hp-e")
            k(g, ".nw-go2"); k(g, f"[data-v={a}]" if a else ".nw-sk"); k(g, ".tl-s"); k(g, ".nw-go2"); k(g, ".tl-s"); k(g, ".nw-go2"); k(g, f"[data-v={b_}]" if b_ else ".nw-sk")
        if "flow" in M:
            g = new(); g.evaluate("()=>{UPG='tr';UPC='';nwPrac();nwPrac()}"); ok(g.locator("#hp-go").count() == 1 and "오늘 겪은 일로 한 문장 연습하기" in g.inner_text("#hp-go"), "훈련 고르기 목록에 하나만 있음")
            g.evaluate("async()=>{hpSet(HP);HP=null;await hpGet();await hpGet();nwPrac()}"); ok(g.locator("#hp-go").count() == 1 and g.evaluate("HP.cards.length") == 30, "자료를 두 번 불러도 겹치지 않음")
            g.click("#hp-go"); ok(g.inner_text("#dp .nw-go2") == "지금 내 상황 고르기" and g.locator("#dp .tl-2 button").count() == 4, "첫 단추는 지금 내 상황 고르기")
            g.evaluate("hpOk=0"); k(g, ".nw-go2"); x = X(g); ok("가상의 상황으로 연습해도 돼요." in x and "불편하면 언제든 멈춰요." in x and "서로 비난하지 않고 다른 사람의 이야기는 옮기지 않아요." in x, "시작 안내 글"); k(g, ".nw-go2")
            x = X(g); ok(all(t in x for t in ("너무 지쳤어요", "자꾸 비교해요", "거절하기 어려워요", "생각이 복잡해요", "목표에 쫓겨요")) and all(next(c for c in C if c["id"] == i)["title"] in x for i in ("HAP-001", "HAP-009", "HAP-016", "HAP-020", "HAP-025")), "바로 가기 다섯과 실제 제목")
            # 20장 · 글 순서
            c = C[19]; k(g, '[data-id="HAP-020"]'); x = X(g); ok(c["scene"] in x and c["title"] in x and "이럴 때 평소 뭐라고 말하나요?" in x and "다른 상황" in x and "그만하기" in x, "20장 · 상황과 물음, 다른 상황, 그만하기")
            SEE = []; see = lambda: SEE.append(X(g)); k(g, ".nw-go2"); x = X(g); ok(all(t in x for t in ("해 볼게요", "짧게 할게요", "다음에 할게요")), "여유를 물음"); see(); k(g, ".nw-go2"); see(); ok(c["firstExample"] not in X(g), "예는 누르기 전에 안 보임"); k(g, ".hp-e"); ok(c["firstExample"] in X(g) and "정답은 아니에요" in X(g), "‘나를 싫어하나 봐’를 예로 볼 수 있음"); see(); k(g, ".nw-go2"); see(); ok(X(g).count("나요?") == 1 and c["check"] in X(g), "살펴볼 것은 하나만"); ok(not any(c["model"] in s or c["transfer"] in s or c["cue"] in s for s in SEE), "코칭 전에는 고친 예시와 새 상황이 안 보임")
            k(g, "[data-v=not_yet]"); k(g, ".tl-s"); x = X(g); ok(c["principle"] in x and c["cue"] in x and c["model"] not in x, "방법은 하나, 예시는 접힘"); k(g, ".hp-e"); ok(c["model"] in X(g) and "외우지 않아도 돼요" in X(g), "예시 보기"); k(g, ".nw-go2"); k(g, ".tl-s"); x = X(g); ok(c["scene"] in x and "이럴 때 평소 뭐라고 말하나요?" in x and c["model"] not in x and c["transfer"] not in x, "다시 · 같은 상황, 예시는 접힘")
            k(g, ".nw-go2"); ok(c["check"] in X(g), "다시에도 같은 기준"); k(g, "[data-v=yes]"); x = X(g); ok("이번에는 해 봤네요." in x and "아직이에요" in x and "했어요" in x and c["transfer"] not in x, "처음과 다시를 나란히"); k(g, ".nw-go2"); ok(c["transfer"] in X(g) and "같은 방법으로 이번에는 뭐라고 말할까요?" in X(g), "견준 뒤에만 하품 상황"); k(g, ".nw-sk"); ok(c["mission"] in X(g) and "오늘의 1분 연습" in X(g) and not g.evaluate("hpM()['HAP-020']"), "오늘의 1분 연습 · 아직 마친 것 아님"); k(g, ".nw-go2"); ok(g.evaluate("hpM()['HAP-020']===true&&HS===null"), "연습 마치기를 눌러야 마침, 대답은 사라짐")
            # 글 넷
            G = lambda a, b_: (g.evaluate("()=>hpGo('HAP-016',hpHub)"), path(g, a, b_), g.inner_text("#dp h2"))[2]; Z = "한 구절만 다시 해 봐도 좋아요."
            ok([G("yes", "yes"), G("yes", "not_yet"), G("unsure", "yes"), G("", "yes"), G("", "")] == ["두 번 모두 해 봤네요.", Z, Z, Z, Z] and X(g).count("확인하지 않음") == 2, "견주는 말 다섯 가지"); ok(G("not_yet", "not_yet") == Z, "16장 · 두 번 모두 ‘아직이에요’"); k(g, "[data-n=end]"); k(g, ".nw-go2"); ok(g.evaluate("hpM()['HAP-016']===true"), "16장 · 그래도 마칠 수 있음")
            # 그만하기, 다음에, 다시
            n = g.evaluate("hpN(HP.cards)"); g.evaluate("()=>hpGo('HAP-003',hpHub)"); k(g, ".nw-go2"); k(g, '[data-s="2"]'); ok(g.evaluate("HS===null") and g.evaluate("hpN(HP.cards)") == n and "행복도" in X(g), "다음에 할게요 · 끝내고 안 셈"); g.evaluate("()=>hpGo('HAP-003',hpHub)"); path(g); k(g, ".nw-n"); ok(g.evaluate("HS===null&&!hpM()['HAP-003']"), "가운데서 그만하면 안 마친 것"); g.evaluate("()=>hpGo('HAP-003',hpHub)"); ok(g.evaluate("HS.a===null&&HS.b===null"), "다시 열면 대답이 비어 있음"); k(g, ".nw-p"); ok(g.evaluate("HS.c.id") == "HAP-004", "다른 상황"); k(g, ".nw-go2"); k(g, '[data-s="1"]'); ok("한 구절만 말해도 돼요" in X(g), "짧게 · 한 구절만")
            g.evaluate("()=>{hpDone('HAP-016');hpDone('HAP-016')}"); ok(g.evaluate("hpN(HP.cards)") == n, "두 번 마쳐도 한 번만 셈"); ok(g.evaluate("JSON.stringify(S.course)") == '{"baeuda-happiness":{"HAP-020":true,"HAP-016":true}}', "번호와 마침만 남음", g.evaluate("JSON.stringify(S.course)"))
            g.reload(); rdy(g); ok(g.evaluate("hpN(HP.cards)") == 2, "새로 열어도 마친 것이 남음")
            # 저장이 안 돼도
            g.evaluate("()=>{Storage.prototype.setItem=()=>{throw Error('x')};hpGo('HAP-005',hpHub)}"); path(g); k(g, "[data-n=end]"); k(g, ".nw-go2"); ok("연습을 마쳤어요" in X(g), "저장이 안 돼도 이어짐"); g.context.close()
            # 기존 기록 그대로, 서른 장 모두
            g = new(); g.wait_for_function("typeof BQ!=='undefined'&&BQ"); g.evaluate("nwPrac()"); g.wait_for_timeout(2500); A = "()=>{const x=JSON.parse(JSON.stringify(S));delete x.course;return x}"; u0 = g.evaluate("JSON.stringify([uRec().t,rvDue().length,nwNo()])"); q0 = g.evaluate(A); LK = []
            for c in C:
                g.evaluate("i=>hpGo(i,hpHub)", c["id"]); path(g); k(g, "[data-n=end]")
                if c["id"] == "HAP-027": ok(g.evaluate("!DP.el.querySelector('a,[href]')&&![...DP.el.querySelectorAll('button')].some(b=>/전화|보내기|연락/.test(b.textContent))") and "112" in X(g), "27장 · 연락 단추 없음, 안전 안내 있음")
                k(g, ".nw-go2"); g.locator("#dp [data-e=link]").count() and LK.append(c["id"])
            g.wait_for_timeout(700); ok(g.evaluate("hpN(HP.cards)") == 30 and "30개를 모두" in X(g), "서른 장을 모두 마침"); q1 = g.evaluate(A); ok(q1 == q0, "다른 기록은 한 글자도 안 바뀜", [(x, q0.get(x), q1.get(x)) for x in {**q0, **q1} if q0.get(x) != q1.get(x)]); ok(g.evaluate("JSON.stringify([uRec().t,rvDue().length,nwNo()])") == u0, "매일 하는 순서 그대로"); ok(LK == [c["id"] for c in C], f"이어지는 훈련 {len(LK)}장", LK); t = {x["id"]: x["t"] for x in T26}; H_ = g.evaluate("HPA"); ok({k: t["TRAINING-" + k] for k in H_} == H_ and all(t[k] == v or k[-3:] in H_ for k, v in D["referenceTitles"].items()), "이어 준 이름이 기존 26개와 맞음"); ok(g.evaluate("()=>HP.cards.every(c=>hpLk(c)&&hpLk(c).id===c.relatedId&&crObj(hpLk(c).k,1))"), "서른 장 모두 맞는 번호의 훈련으로"); ok(g.evaluate("()=>{const x=CR.find(x=>x.id==='TRAINING-019'),t=x.t;x.t='다른 이름';const r=hpLk(hpC('HAP-016'));x.t=t;return r===null}"), "이름이 또 바뀌면 숨김"); ok(g.evaluate("window.__mic===0&&window.__out.length===0"), "마이크를 안 켜고 밖으로 안 보냄", g.evaluate("window.__out"))
            g.evaluate("()=>{HP.cards[0].relatedId='TRAINING-099';hpGo('HAP-001',hpHub)}"); path(g); k(g, "[data-n=end]"); k(g, ".nw-go2"); ok(g.locator("#dp [data-e=link]").count() == 0, "없는 번호면 연결 숨김"); g.evaluate("()=>hpGo('HAP-006',hpHub)"); path(g); k(g, "[data-n=end]"); k(g, ".nw-go2"); k(g, "[data-e=link]"); ok(g.evaluate("CR.find(x=>x.id==='TRAINING-025').p") in X(g), "이어지는 훈련이 열림", X(g)[:80]); g.context.close()
            # 보조 길
            g = new(); g.evaluate("()=>hpQuick(0)"); Q = []
            for i in range(5): Q.append(g.inner_text("#dp h2")); ok(g.locator("#dp input,#dp textarea").count() == 0, f"지금 힘들어요 {i+1} · 적지 않음"); k(g, ".nw-go2")
            ok(Q == D["quickPath"], "멈춤에서 연결까지 하나씩"); k(g, '[data-g="3"]'); ok("스스로 선택하기" in X(g) and g.evaluate("hpN(HP.cards)") == 0, "고른 주제로 돌아오고 진도와 따로"); k(g, "[data-a]"); a = D["activities"][3]; ok(a["title"] in X(g) and "바꿔요" in X(g), "함께 연습 · 둘이"); k(g, ".tl-2 button"); ok("번갈아" in X(g), "함께 연습 · 혼자"); k(g, ".nw-go2"); ok("이번엔 토요일이라는 범위가 들렸어요." in X(g), "들은 행동 한 가지만")
            for z, L in D["daily"].items():
                g.evaluate("z=>hpBack(z)", z); ok(all(q in X(g) for q in L), f"오늘 돌아보기 · {z}"); k(g, '[data-i="0"]'); ok(g.inner_text("#dp h2") == L[0], f"{z} · 하나만")
            g.evaluate("()=>hpDay()"); ok(g.locator("#dp .hp-d button:not([disabled])").count() == 30, "1일부터 30일 · 잠긴 날 없음")
            # 글쇠로만
            g.evaluate("()=>hpGo('HAP-016',hpHub)"); ok(g.evaluate("document.activeElement.tagName") == "H2", "화면이 바뀌면 제목으로 감"); S_ = []
            for i in range(60):
                g.keyboard.press("Tab"); q = g.evaluate("()=>{const e=document.activeElement;return [!!e.closest('#dp'),e.className,e.textContent.slice(0,12)]}")
                if "nw-go2" in q[1]: g.keyboard.press("Enter"); S_.append(g.inner_text("#dp h2"))
                if len(S_) >= 3: break
            ok(len(S_) == 3 and C[15]["check"] in S_[2], "글쇠만으로 살펴보기까지", S_); g.evaluate("()=>{HS.a='yes';hpChk('a',0,hpTry,hpHow)}"); ok(g.locator("#dp [aria-pressed=true]").count() == 1 and "✓" in g.inner_text("#dp [aria-pressed=true]"), "고른 것이 글자로도 보임"); g.context.close()
        if "all" in M or "wide" in M:
            # 서른 장 모든 화면 · 넘침과 겹침
            Z = [(360, 740, 0), (320, 568, 0)] if "wide" not in M or "all" in M else []
            if "wide" in M: Z += [(390, 780, 0), (320, 568, 1.15)]
            J = """async()=>{const B=new Set(),z=n=>new Promise(r=>setTimeout(r,n));let n=0;const chk=async t=>{n++;await z(45);dpFit();const m=dq('.dp-m'),nb=dq('.nw-b'),o=m.scrollHeight-m.clientHeight,Y=nb.offsetParent?nb.getBoundingClientRect().top:innerHeight;if(o>1)B.add(t+' 넘침 '+o);for(const e of DP.el.querySelectorAll('button,h2,p,b,span')){if(!e.offsetParent||getComputedStyle(e).visibility==='hidden')continue;const r=e.getBoundingClientRect();if(!r.width)continue;if(r.right>innerWidth+.5||r.left<-.5||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline')B.add(t+' 옆 '+e.textContent.slice(0,20));if(!e.closest('.nw-b')&&r.bottom>Y+1)B.add(t+' 겹침 '+e.textContent.slice(0,20));if(e.tagName==='BUTTON'&&r.height<36)B.add(t+' 작은 단추 '+Math.round(r.height)+' '+e.textContent.slice(0,12))}},k=q=>dq(q).click();
             for(const c of HP.cards){const i=c.id.slice(4);hpGo(c.id,hpHub);await chk(i+' 상황');k('.nw-go2');await chk(i+' 여유');k('[data-s="1"]');await chk(i+' 처음');k('.hp-e');await chk(i+' 예');k('.nw-go2');await chk(i+' 살펴보기');k('[data-v=unsure]');k('.tl-s');await chk(i+' 방법');k('.hp-e');await chk(i+' 방법 예시');k('.nw-go2');k('.tl-s');await chk(i+' 다시');k('.hp-e');await chk(i+' 다시 예시');k('.nw-go2');k('.nw-sk');await chk(i+' 견주기');k('.nw-go2');await chk(i+' 새 상황');k('.nw-sk');await chk(i+' 1분');k('.nw-go2');await chk(i+' 끝')}
             hpOk=0;hpHi(hpHub);await chk('약속');hpOk=1;hpHub();await chk('첫 화면');hpPick();await chk('고르기');hpAll();await chk('전체');hpDay();await chk('30일');for(let i=0;i<5;i++){hpTopic(i);await chk('주제'+i);hpQuick(0);hpQuick(i);await chk('힘들어요'+i);const a=HP.activities[i];hpAct(a,hpHub);await chk('함께'+i);k('.nw-go2');await chk('들은 것'+i)}hpQuick(5);await chk('고르기2');hpBack();await chk('언제');for(const x in HP.daily){hpBack(x);await chk(x)}return [[...B],n]}"""
            for w, h, fz in Z: g = new(w, h, fz); r = g.evaluate(J); ok(not r[0], f"모든 화면 {r[1]}개 {w}×{h}{' 큰 글씨' if fz else ''}", r[0][:14]); g.context.close()
        ok(not E, "스크립트 오류 0", E[:3]); b.close()
print("\n" + ("모두 통과" if not bad else f"✗ {bad}건")); sys.exit(bool(bad))
