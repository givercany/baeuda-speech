#!/usr/bin/env python3
"""배우다스피치 자동 검수 — 오류가 하나라도 있으면 종료코드 1 (배포 중단).
사용: python3 tools/check.py          (정적 + 화면 점검)
      python3 tools/check.py --static (정적 점검만, 빠름)
"""
import re, sys, os, json, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_rd = lambda n: open(os.path.join(ROOT, n), encoding="utf8").read()
# 시험 주소(new.html)가 고객 앱과 다르면 새로 바뀐 쪽을 점검해요. 고객 앱을 점검하려면 PAGE=index.html
PAGE = os.environ.get("PAGE") or ("new.html" if os.path.exists(os.path.join(ROOT, "new.html")) and _rd("new.html") != _rd("index.html") else "index.html")
HTML = _rd(PAGE); print("점검하는 쪽 ·", PAGE)
HASFIN = "function fin(" in HTML
ERR = []

def err(kind, msg):
    ERR.append(f"[{kind}] {msg}")

# ---------- 1. 정적 점검 ----------
if os.path.exists(os.path.join(ROOT, 'learn', 'weekly.json')) and subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'learn_check.py')]).returncode: err('새 연습', 'learn/weekly.json 을 고쳐 주세요')
# 1-1 금지어 (서원 규칙: 고객 화면에 쓰면 안 되는 말)
for w, why in [("시제품", "'시제품' 금지"), ("장면", "고객 화면엔 '상황'만 사용"), ("성공이란", "'성공이란' 문구 금지")]:
    n = HTML.count(w)
    if n:
        err("금지어", f"'{w}' {n}건 — {why}")
# 1-1b 숫자 뒤 단위 빠짐 (예: "2 중 1개") — 서원 지시: 이런 오타 절대 없게
for m in re.finditer(r"\$\{[^}]{1,20}\} 중 \$\{", HTML):
    err("글자", f"숫자 뒤 '개' 빠짐: …{HTML[m.start()-10:m.end()+10]}…")
for m in re.finditer(r"[0-9] 중 [0-9]", re.sub(r"<script>[\s\S]*?</script>", "", HTML)):
    err("글자", "숫자 뒤 단위 빠짐: " + m.group(0))
# 1-2 비밀값(키·비밀번호) 코드에 들어가면 안 됨
for pat, name in [(r"sk-[A-Za-z0-9]{20,}", "OpenAI 키"), (r"service_role", "Supabase service_role"), (r"-----BEGIN [A-Z ]*PRIVATE KEY", "개인 키")]:
    if re.search(pat, HTML):
        err("비밀값", f"{name} 패턴 발견 — 코드에 넣으면 안 돼요")
# 1-3 자바스크립트 문법
js = "\n".join(re.findall(r"<script>([\s\S]*?)</script>", HTML))
open("/tmp/_chk.js", "w", encoding="utf8").write("[...%s].forEach(s=>new Function(s))" % json.dumps(re.findall(r"<script>([\s\S]*?)</script>", HTML)))
r = subprocess.run(["node", "/tmp/_chk.js"], capture_output=True, text=True)
if r.returncode != 0:
    err("문법", (r.stderr or r.stdout)[:300])
# 1-4 밑줄 텍스트 버튼·취소선 금지
if re.search(r"text-decoration\s*:\s*line-through", HTML):
    err("디자인", "취소선(line-through) 금지")
# 1-5 입력칸 안내 글(placeholder): 괄호 짝이 안 맞거나 '(예)'로 쓴 것 금지
for ph in set(re.findall(r'placeholder="([^"$]*)"', HTML)):
    if ph.count("(") != ph.count(")") - len(re.findall(r"(?:예|예시)\)", ph)) or "(예)" in ph:
        err("오타", "입력칸 안내 글 괄호 오류: " + ph)

# 1-6 기준표 원칙 3 (누르기 먼저, 쓰기는 나중): 쓰기 화면은 예시 누르기가 먼저
if "wxBind(s)" not in HTML or 'data-wx="${n}"' not in HTML:
    err("원칙3", "쓰기 화면에 '예시 누르기'가 빠졌어요")
# 1-7 기준표 원칙 2 (부담 줄이기): 연습 시작 화면은 목표·시간·얻는 것만 (순서 목록 금지)
if HTML.count('<span class="tag">👣 순서</span>'):
    err("원칙2", "연습 시작 화면에 '순서' 목록이 다시 들어갔어요")
print(f"정적 점검 완료 · 오류 {len(ERR)}건")
if "--static" in sys.argv:
    for e in ERR: print(e)
    sys.exit(1 if ERR else 0)

# ---------- 2. 화면 점검 (실제로 눌러 보며) ----------
from playwright.sync_api import sync_playwright
CHK = r"""()=>{const out=[];const root=document.querySelector('.screen.on');if(!root)return out;
const vis=e=>{const r=e.getBoundingClientRect(),s=getComputedStyle(e);return r.height>0&&r.width>0&&s.display!=='none'&&s.visibility!=='hidden'};
const els=[...root.querySelectorAll('h1,h2,h3,p,button,span.tag,label,.bubble,.opt,.chip')].filter(e=>vis(e)&&!e.closest('#actbar')&&!e.closest('#run-status')&&getComputedStyle(e).position!=='fixed');
const txt=e=>e.innerText.trim().replace(/\s+/g,' ');
for(let a=0;a<els.length;a++)for(let b=a+1;b<els.length;b++){const A=els[a],B=els[b];if(A.contains(B)||B.contains(A))continue;const r=A.getBoundingClientRect(),q=B.getBoundingClientRect();const w=Math.min(r.right,q.right)-Math.max(r.left,q.left),h=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);if(w>4&&h>4&&txt(A)&&txt(B))out.push('글자 겹침: '+txt(A).slice(0,16)+' / '+txt(B).slice(0,16))}
const seen={};els.filter(e=>/^(H1|H2|H3|P)$/.test(e.tagName)||e.classList.contains('tag')).forEach(e=>{const t=txt(e);if(t.length>=5)seen[t]=(seen[t]||0)+1});Object.entries(seen).forEach(([t,n])=>{if(n>1)out.push('같은 글 중복: '+t.slice(0,24))});
const bs=[...document.querySelectorAll('#s-run button, #actbar button')].filter(vis);
const back=bs.filter(b=>/^\s*←\s*이전/.test(b.innerText)).length,nxt=bs.filter(b=>/^(다음|다음 문제|다음 연습[^\n]{0,12}|시작하기)\s*▶?$/.test(b.innerText.trim())).length;
if(back>1)out.push('이전 버튼 '+back+'개 중복');if(nxt>1)out.push('다음 버튼 '+nxt+'개 중복');
if(root.scrollWidth>390)out.push('가로 넘침 '+root.scrollWidth);
{const T=root.innerText;[[/\d 중 \d/,'숫자 뒤 단위 빠짐'],[/[^\n ]  +[^\n ]/,'이중 띄어쓰기'],[/(?<!\.)\.\.(?!\.)/,'마침표 중복'],[/\\n|undefined|NaN|\[object/,'코드 글자 노출'],[/“”|““|””/,'따옴표 오류']].forEach(([re,m])=>{const x=re.exec(T);if(x)out.push(m+': '+T.slice(Math.max(0,x.index-12),x.index+14).replace(/\s+/g,' '))})}
return out}"""
INIT = "()=>{S.name='서원';S.track='A';S.onboarded=true;S.help=2;S.myScene={k:'interview',order:['m','b','s'],score:{b:1,m:3,s:1},rxi:0,conf:[{n:5,date:today()}],real:[],date:today(),done:false,when:'오늘',who:'윗사람',want:'떨려도 끝까지 말하기'};S.promise={date:today(),want:'x',done:false};S.lv={pron:3};S.lvl={n:3,ok:1,bad:0};save()}"
FLOWS = {
 "SOS": "runSOS()", "‘나도요’": "runMetoo()", "발음": "runPron()", "비유 말하기": "runAnalog()", "주제 뽑기": "runTopics()",
 "태그": "runTag()", "돌려 말하기": "runDetour()", "나와의 약속": "startPromise()", "처방 보기": "showRx(true)",
 "내 영상": "openSelfVideo()", "도서관": "openLib()", "몸 먼저": "runWarm('calm',()=>{})",
 "3번 반복": "repeat3({day:1,mode:'full',len:10},()=>{})", "WSN": "runWsn()", "마법 문장": "runMagic()",
 "준비하기": "runPrep({st:{},onEnd:()=>{}})", "스펙": "runSpec(SPECS[0])", "연습 팩": "runPack(Object.keys(PACKS)[0],0)",
 "코스": "runCourse(COURSES[0].k)", "1분 루틴": "runRoutine('mini',1)", "10분 루틴": "window.currentDay=()=>5;S.track='B';runRoutine('full',10)",
 "20분 루틴": "window.currentDay=()=>5;S.track='A';runRoutine('full',20)",
}
for _s in ["interview", "talk", "meeting", "firstmeet", "customer", "phone", "negotiate", "daily", "couple", "family"]:
    FLOWS[f"시뮬레이션 {_s}"] = f"runSim('{_s}')"
for _k, _c in [("talk","m"),("interview","m"),("meeting","m"),("firstmeet","m"),("negotiate","m"),("phone","m"),("daily","m"),("talk","b"),("daily","s")]:
    FLOWS[f"내 처방 {_k} {_c}"] = f"S.myScene.k='{_k}';S.myScene.order=['{_c}','b','m','s'].filter((x,i,a)=>a.indexOf(x)===i);S.myScene.rxi=0;save();runRx()"
for _t in "ABCDEFGH":
    for _d in (1, 2, 5, 9):
        FLOWS[f"루틴 {_t} {_d}일째"] = f"window.currentDay=()=>{_d};S.track='{_t}';runRoutine('full',5)"
# 매일 3가지 (v31.0): 고민 고르기와 녹음 없이 끝까지 가는 고민 4개
FLOWS["고민 고르기"] = "d3Pick()"
# 매일 연습 (v45.0): 홈의 시작부터 끝까지 '다음'으로 넘기며 모든 화면을 봐요. 며칠째 · 상황 6가지
for _n, _w in [(0, ""), (1, "pt"), (3, "iv"), (5, "cl"), (9, "nw"), (12, "gr"), (13, "ph")]:
    FLOWS[f"매일 연습 {_n + 1}일째"] = f"S.nw={{w:'{_w}',n:{_n},d:'',al:'no',mg:1,h:[[],[],[],[]]}};save();show('s-home');dpStart()"
# 내 말 만들기 12가지 · 고르기 → 완성 → 훈련 네 단계
for _k in range(12):
    FLOWS[f"내 말 만들기 {_k + 1}"] = f"window.__k={_k};S.nw={{w:'',n:2,d:'',al:'no',mg:1,h:[[],[],[],[]]}};save();show('s-home');myMake()"
FLOWS["면접 준비"] = "S.iv={date:addDays(today(),5)};save();ivOpen()"
FLOWS["면접 답변 만들기"] = "ivBuild(IVQ[0])"
FLOWS["면접 압박 질문"] = "ivPress()"
# 틀 F 점검: 연습 화면마다 제목 상자 1개 · 3줄 이하 · 나가기 버튼 · 안 보이는 글씨 없음
FRAME = r"""()=>{const out=[],sr=document.getElementById('s-run');if(!sr||!sr.classList.contains('on'))return out;
 const ov=document.getElementById('ov');if(ov&&ov.classList.contains('on'))return out;
 const run=document.getElementById('run'),vis=e=>!!(e.offsetParent&&e.getBoundingClientRect().height>0);
 const tb=[...run.querySelectorAll('.tb,.nowbar')].filter(vis);
 if(tb.length===0)out.push('제목 상자가 없어요: '+run.innerText.trim().replace(/\\s+/g,' ').slice(0,30));else if(tb.length>1)out.push('제목 상자가 '+tb.length+'개예요');
 tb.forEach(t=>{const b=t.querySelector('b')||t,cs=getComputedStyle(b),lh=parseFloat(cs.lineHeight)||27,r=document.createRange();r.selectNodeContents(b);const n=Math.round(r.getBoundingClientRect().height/lh);if(n>3)out.push('제목이 '+n+'줄이에요: '+b.textContent.trim().slice(0,24))});
 const ex=document.getElementById('run-exit');if(!ex||!vis(ex))out.push('나가기 버튼이 안 보여요');
 const lum=c=>{const m=/rgba?\(([^)]+)\)/.exec(c);if(!m)return null;const v=m[1].split(',').map(parseFloat);if(v.length>3&&v[3]<0.5)return null;return (0.299*v[0]+0.587*v[1]+0.114*v[2])/255};
 const bgOf=e=>{for(let x=e;x&&x!==sr;x=x.parentElement){const cs=getComputedStyle(x);if(cs.backgroundImage&&cs.backgroundImage!=='none')return cs.backgroundImage.includes('255, 2')||cs.backgroundImage.includes('#FFF')?0.95:0.45;const l=lum(cs.backgroundColor);if(l!==null){const m=/rgba?\(([^)]+)\)/.exec(cs.backgroundColor)[1].split(',').map(parseFloat);if(m.length>3&&m[3]<0.9)continue;return l}}return 0.42};
 const seen=new Set();
 run.querySelectorAll('*').forEach(e=>{if(!vis(e)||e.closest('audio,video,canvas,svg'))return;const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>1);if(!own)return;
  const cs=getComputedStyle(e);if(parseFloat(cs.opacity)<0.6||e.disabled||e.closest('[disabled]'))return;let o=1;for(let x=e;x&&x!==sr;x=x.parentElement)o*=parseFloat(getComputedStyle(x).opacity);if(o<0.6)return;
  const t=lum(cs.color),b=bgOf(e);if(t===null)return;const d=Math.abs(t-b);
  if(d<0.22){const k=e.textContent.trim().slice(0,18);if(!seen.has(k)){seen.add(k);out.push('글씨가 잘 안 보여요: '+k)}}});
 return out.slice(0,4)}"""
# 새 흐름 화면 점검: 제목이 있고, 넘치지 않고, 코드 글자가 안 보이는지
OVER = r"""()=>{const e=document.getElementById('dp');if(!e)return null;const out=[],m=e.querySelector('.dp-m'),T=e.innerText;if(!m)return out;const h=m.querySelector('h2,.nw-in');if(!h||!h.textContent.trim())out.push('제목이 없어요');
 if(/undefined|NaN|\[object|null/.test(T))out.push('코드 글자 노출: '+T.replace(/\s+/g,' ').slice(0,60));if(/장면|시제품|성공이란/.test(T))out.push('금지어: '+T.slice(0,40));if([...m.querySelectorAll('*')].some(x=>{const r=x.getBoundingClientRect();return r.width&&!x.closest('.g3')&&(r.right>392||r.left<-2)}))out.push('가로 넘침');
 if(m.scrollHeight-m.clientHeight>12&&!m.querySelector('.nw-gd,.nw-co'))out.push('세로 넘침 '+(m.scrollHeight-m.clientHeight)+' · '+h.textContent.trim().slice(0,20));return out}"""
# 끝 화면 통일(v46.0): 어떤 연습이든 같은 끝 화면 · 도장 7칸 · 얼굴 3개 · 한 번 누르면 끝
FIN = r"""()=>{const e=document.getElementById('dp');if(!e||!e.querySelector('.fn-f'))return null;const out=[],q=s=>e.querySelectorAll(s).length;if(e.querySelector('h2').textContent!=='해냈어요!')out.push('끝 제목이 달라요');if(q('.fn-f button')!==3)out.push('얼굴이 3개가 아니에요');if(q('.fn-w span')!==7||!q('.fn-w .y.t'))out.push('오늘 도장이 없어요');if(q('.fn-m')>1||q('.fn-g')+q('.rl-c')+q('.my-v')>1)out.push('끝 화면에 할 일이 두 가지예요');if(q('.dp-m button')>6)out.push('끝 화면 버튼이 많아요');return out}"""
OLDEND = "()=>{const r=document.getElementById('run'),e=r&&r.querySelector('.celeb');return !!(e&&e.offsetParent&&!document.getElementById('dp')&&!window.__fin)}"
def finish(pg, name):
    r = pg.evaluate(FIN)
    if r is None: return False
    for x in r + (pg.evaluate(OVER) or []): err("끝 화면", f"{name} · {x}")
    pg.evaluate("()=>{window.__fin=(window.__fin||0)+1;document.querySelectorAll('#dp .fn-f button')[1].click()}"); pg.clock.run_for(1300)
    if pg.evaluate("!!document.querySelector('#dp .fn-f')"): err("끝 화면", f"{name} · 한 번 눌러도 안 끝나요")
    return True
def over(pg, name):
    found = set(); n = 0; left = 0
    def look():
        r = pg.evaluate(OVER)
        for x in r or []:
            if x not in found: found.add(x); err("새 흐름", f"{name} · {n}번째 화면 · {x}")
        return r is not None
    for n in range(90):
        pg.clock.run_for(450)
        if not look(): break
        if finish(pg, name): continue
        t = pg.evaluate(r"""()=>{const e=document.getElementById('dp');if(!e)return 'x';const g=[...e.querySelectorAll('.nw-gd button:not([disabled])')];const v=q=>{const b=e.querySelector(q);return b&&b.offsetParent?b:null};if(/왜 할까요/.test(e.innerText)){const w=[...e.querySelectorAll('.u-w b')].map(b=>b.textContent.trim());if(w.length!==3||w.some(x=>x.length<3))window.__why=(window.__why||0)+100;else window.__why=(window.__why||0)+1}if(/두 번째|2번째/.test(e.innerText))window.__two=1;
          if(g.length){const h=e.querySelector('h2').textContent,i=/무슨 말을/.test(h)?window.__k||0:/무엇을 준비할까요/.test(h)?window.__iv||0:0;(g[i]||g[0]).click();return h}
          const b=v('.nw-go2')||v('.nw-n')||v('.dp-n');if(b){b.click();return b.textContent}return ''}""")
        left = left + 1 if not t else 0
        if left > 25: err("새 흐름", f"{name} · {n}번째 화면에서 멈춰요"); break
    else: err("새 흐름", f"{name} · 끝까지 가지 못했어요")
    if HASFIN and pg.evaluate("window.__fin||0") != 1: err("끝 화면", f"{name} · 같은 끝 화면이 {pg.evaluate('window.__fin||0')}번 나와요")
    if UNI and not name.startswith("내 말"):
        w = pg.evaluate("window.__why||0")
        if not w or w >= 100: err("새 흐름", f"{name} · 왜 · 효과 · 행동이 다 보이지 않아요")
        if not name.startswith(("매일", "훈련")) and not pg.evaluate("window.__two||0"): err("새 흐름", f"{name} · 두 번 되풀이하지 않아요")
    if n < 5: err("새 흐름", f"{name} · 화면이 {n}개뿐이에요")
# 한 가지 방식(v48.0): 연습실 353개 · 놀이 · 훈련 · 도서관 · 코스 · 면접이 모두 시작 화면 → 두 번 되풀이 → 같은 끝 화면
UNI = "function uGo(" in HTML
if UNI:
    _k = re.findall(r'"k":"([a-zA-Z0-9_]+)"', "")
    _new = {k: v for k, v in FLOWS.items() if k.startswith(("매일 연습", "내 말 만들기"))}
    _pre = "S.nw={w:'pt',n:3,d:'',al:'no',mg:1,h:[[],[],[],[]]};save();show('s-practice');"
    for i in range(0, 353): _new[f"연습실 {i + 1}번째"] = _pre + f"uGo(uPrac(PRAC[{i}].k))"
    for i in range(0, 940, 19): _new[f"도서관 {i}번"] = _pre + f"uGo(uLib(LIB.map((_,j)=>j).find(j=>j>={i}&&LIB_HIDE[j]===undefined&&LIB_PF(j))))"
    for g in "order pick feel catch walk beat stop pose dice".split(): _new[f"놀이 {g}"] = _pre + f"uGo(uPlay('{g}'))"
    for i in range(4): _new[f"훈련 {i + 1}"] = _pre + f"uGo(uTr({i}))"
    for i in range(0, 38, 5): _new[f"코스 {i + 1}"] = _pre + f"runCourse(COURSES[{i}].k)"
    for i in range(1, 5): _new[f"면접 준비 {i}"] = _pre + f"window.__iv={i};ivOpen()"
    FLOWS.clear(); FLOWS.update(_new)
only = [a for a in sys.argv[1:] if not a.startswith("--")]
for a in sys.argv[1:]:
    if a.startswith("--shard="):
        i, n = map(int, a[8:].split("/"))
        keys = list(FLOWS)
        only = [k for j, k in enumerate(keys) if j % n == i]
with sync_playwright() as p:
    kw = {"executable_path": "/usr/bin/google-chrome"} if os.path.exists("/usr/bin/google-chrome") else {}
    b = p.chromium.launch(**kw, args=["--no-sandbox", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, permissions=["camera", "microphone"])
    # 글과 3D 움직임(v49.0): 단계마다 동작이 있고, 꼭 맞아야 하는 말은 정해진 동작이 나와야 해요
    if "const UX={" in HTML:
        pg = ctx.new_page(); pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(800)
        r = pg.evaluate("""()=>{const o=[...PRAC.map(p=>uPrac(p.k)),...(typeof EMO!=="undefined"?[...EMO,...GRD]:[]),...LIB.map((_,i)=>i).filter(i=>LIB_HIDE[i]===undefined&&LIB_PF(i)).map(uLib)],bad=[],K=["talk","throw","why","end","feel","pose","walk"],D3=B3.acts?B3.acts():[],src=[...document.scripts].map(s=>s.textContent).join("");let n=0;
          const has=k=>src.includes("\\n "+k+":(t,o)=>")||src.includes("},"+k+":(t,o)=>")||/^eye[LCR3]$/.test(k)||D3.includes(k);
          for(const x of o){if(UX[x.k]&&UX[x.k].split(" ").length!==x.L.length)bad.push(x.n+" · 단계 수와 동작 수가 달라요");uSeq(x).forEach((A,i)=>{if(!A.length)bad.push(x.n+" "+(i+1)+"단계 · 동작이 없어요");A.forEach(a=>{n++;const s=uSp(a[0])[0];if(s.startsWith("a:")?!has(s.slice(2).replace("!","")):!K.includes(s))bad.push(x.n+" "+(i+1)+"단계 · 없는 동작 "+s)})})}
          const G={"어깨를 귀까지 올렸다 툭 내려요":"shdrop","두 발로 바닥을 꾹 눌러요":"press","입을 크게 벌려요":"fopen","물 한 모금 마셔요":"water","4초 들이쉬고 6초 내쉬기를 5번 해요":"breath","주먹을 5초 꽉 쥐었다 풀어요":"fist","고개를 한 번 끄덕여요":"nod","손뼉을 쳐요":"clap","입술을 “부르르” 털어요":"ftrill","누워서 배에 손을 올려요":"liebelly","네 발로 엎드려요":"quad","의자에 앉았다 일어나요":"squat","입꼬리를 살짝 올려요":"fsmile","종이에 한 줄 써요":"write","녹음해서 다시 들어요":"hear","왼쪽 사람에게 눈 5초":"eyeL","제자리에서 10번 걸어요":"march","손을 털어요":"shakehands","걱정 하나를 떠올려요":"think","배에 손을 얹고 숨 쉬어요":"belly"};
          for(const k in G){const a=uActs(k)[0][0];if(a!=="a:"+G[k]+"|0")bad.push("‘"+k+"’ 말에 "+G[k]+" 대신 "+a)}
          return [n,bad]}""")
        for x in r[1][:20]: err("움직임", x)
        # 말하기인지 안내인지(v50.0): 소리 내는 화면에는 읽을 말이나 빈칸이 있고, 연습 시간에 녹음·영상·비교를 시키지 않아요
        if "function tPlan" in HTML:
            r2 = pg.evaluate("""()=>{const bad=[];let n=0;const o=[...PRAC.map(p=>uPrac(p.k)),...(typeof EMO!=="undefined"?[...EMO,...GRD]:[]),...LIB.map((_,i)=>i).filter(i=>LIB_HIDE[i]===undefined&&LIB_PF(i)).map(uLib)];
              for(const x of o){if(x.g&&typeof PLR!=="undefined"&&typeof PLR[x.g]!=="function")bad.push((x.n||x.k)+" · 훈련이 열리지 않아요: "+x.g);uSeq(x);const T=x.li!==undefined?"도서관 "+x.li:x.n;for(const z of x.L){n++;const ty=z.ty||(z.mic?"say":"body"),at=T+" · "+z.x.slice(0,24);if(!["say","own","body","snd","think"].includes(ty))bad.push(at+" · 모르는 종류 "+ty);
                if(ty==="say"&&!/[가-힣]/.test(z.q||""))bad.push(at+" · 읽을 말이 없어요");if(ty==="say"&&/[~＿○+]|적고|“/.test(z.q))bad.push(at+" · 읽을 말에 기호나 안내가 섞였어요: "+z.q.slice(0,30));if(x.li===undefined&&/서원|\\(예\\)|\\(#/.test(z.x+(z.q||"")+(z.fr||"")))bad.push(at+" · 고객 화면에 맞지 않는 글이에요");if(ty==="say"&&x.li===undefined){const m=/[‘']([^’']{3,40})[’'](을|를)? ?(하고 |이라고 |라고 )?말/.exec(z.x),N=t=>t.replace(/[^가-힣]/g,"");if(m&&N(m[1]).length>=4&&!/[(]/.test(m[1])&&!N(z.q).includes(N(m[1])))bad.push(at+" · 시키는 말과 읽을 말이 달라요: "+z.q.slice(0,24))}if(ty==="own"&&/[~○+]/.test(z.fr||""))bad.push(at+" · 빈칸이 기호로 보여요: "+z.fr);
                if(x.li!==undefined){if(/녹음|녹화|(두|찍은) 영상|다시 찍|나란히/.test(z.x))bad.push(at+" · 연습 중에 할 수 없는 일이에요");if((ty==="say"||ty==="own")&&/(?<!인)(정해|준비해|골라|찾아|적어|써)요$/.test(z.x))bad.push(at+" · 말하기인지 안내인지 헷갈려요");if(/^(고|를|을|이라고|,) |,,|\\( ?\\)|를말|을말/.test(z.x))bad.push(at+" · 글이 끊겼어요")}}}
              const h=document.getElementById("s-home");if(h&&[...h.querySelectorAll("button")].some(b=>/곧 말할 일/.test(b.textContent)&&getComputedStyle(b).display!=="none"))bad.push("첫 화면에 ‘곧 말할 일’이 보여요");return [n,bad]}""")
            for x in r2[1][:30]: err("말하기·안내", x)
            print(f"  말하기·안내 {r2[0]}단계 점검 끝")
            for f in ("asr/worker2.js", "asr/enc.bin"):
                if "worker2.js" in HTML and not os.path.exists(os.path.join(ROOT, f)): err("음성 인식", f + " 파일이 없어요")
        print(f"  글과 움직임 {r[0]}곳 점검 끝"); pg.close()
    for name, js in FLOWS.items():
        if only and name not in only: continue
        pg = ctx.new_page(); pg.clock.install(); perr = []
        pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")  # 그림은 자리만, 빠르게
        pg.on("pageerror", lambda x: perr.append(str(x)[:100]))
        pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.clock.run_for(800)
        pg.evaluate(INIT)
        try: pg.evaluate("()=>{show('s-run');" + js + "}")
        except Exception as e: err("시작 실패", f"{name}: {str(e)[:80]}"); pg.close(); continue
        pg.evaluate("()=>{window.__rr=0;['runRoutine','runSOS','runPack','runCourse','runSim','repeat3','runMetoo','runPron','runWsn','runMagic','runPrep','runSpec','runTag','runTopics','runDetour','runAnalog','runWarm','ivOpen','ivList','ivBuild','ivShow','ivPress','ivDk','ivSit','ivMock','ivWait','ivSpeak','ivSpeakIntro'].forEach(n=>{const f=window[n];if(typeof f==='function')window[n]=function(){window.__rr++;return f.apply(this,arguments)}})}")
        if UNI or name.startswith(("매일 연습", "내 말 만들기")):
            over(pg, name)
            for e in perr[:2]: err("자바스크립트 오류", f"{name}: {e}")
            print(f"  {name} 점검 끝"); pg.close(); continue
        found = set(); prevsig = None; prevsec = None; prevrr = 0
        for step in range(40):
            pg.clock.run_for(1500)
            if os.environ.get("DUMP"):
                for x in pg.evaluate(os.environ["DUMP"]): print("DUMP|"+name+"|"+x)
                if os.environ.get("SHOT") and (os.environ.get("SHOTALL") or pg.evaluate("()=>!!document.querySelector('#run .sayq')")): pg.screenshot(path=os.environ["SHOT"]+"/"+str(abs(hash(name))%9999)+"_"+str(step)+".png")
            if HASFIN and pg.evaluate(OLDEND):
                pg.clock.run_for(300)
                if pg.evaluate(OLDEND) and "옛 끝" not in found: found.add("옛 끝"); err("끝 화면", f"{name} · 예전 끝 화면이 그대로예요")
            if finish(pg, name): pg.clock.run_for(300); continue
            for x in pg.evaluate(CHK):
                if x not in found: found.add(x); err("화면", f"{name} · {step}번째 화면 · {x}")
            for x in pg.evaluate(FRAME):
                if x not in found: found.add(x); err("틀", f"{name} · {step}번째 화면 · {x}")
            sig = pg.evaluate("()=>[document.querySelectorAll('#run-steps u.on').length,document.querySelectorAll('#run-steps u').length]")
            rr = pg.evaluate("window.__rr||0")
            if rr != prevrr: prevsig = None; prevsec = None; prevrr = rr  # 처음부터 다시 시작한 경우는 비교하지 않음
            if name.startswith("루틴") and prevsig and sig and sig[1] and prevsig[1] == sig[1] and sig[0] < prevsig[0]: err("동그라미", f"{name} · 채워진 동그라미가 {prevsig[0]}→{sig[0]}로 줄었어요")
            prevsig = sig if sig and sig[1] else prevsig
            lt = pg.evaluate("document.getElementById('run-left')?document.getElementById('run-left').textContent:''")
            m = re.search(r"약 (?:(\d+)분)? ?(?:(\d+)초)?", lt or "")
            sec = (int(m.group(1) or 0) * 60 + int(m.group(2) or 0)) if m and (m.group(1) or m.group(2)) else None
            if sec is not None and prevsec is not None and sec > prevsec + 40: err("남은 시간", f"{name} · {prevsec}초→{sec}초로 늘어남")
            if sec is not None: prevsec = sec
            ok = False
            for sel in ["#run button.btn:visible:not([disabled])", "#run .opt:visible:not(.sel)", "#run button:visible:not(.link):not([disabled])", "#actbar button:visible"]:
                loc = pg.locator(sel); n = loc.count()
                for k in range(min(n, 5)):
                    try: t = loc.nth(k).inner_text(timeout=1500)
                    except Exception: continue
                    if re.search("이전|나가기|뒤로|다시|바꾸기|한 번 더|설정|건너", t): continue
                    try: loc.nth(k).click(timeout=600); ok = True; break
                    except Exception: pass
                if ok: break
            if not ok: pg.clock.run_for(30000)
        for e in perr[:2]:
            if "no supported sources" in e: continue  # 시험 환경에 녹음 파일이 없어서 생기는 경고
            err("자바스크립트 오류", f"{name}: {e}")
        print(f"  {name} 점검 끝 · 끝 화면 {pg.evaluate('window.__fin||0')}번")
        pg.close()
    b.close()

print("\n===== 검수 결과 =====")
if ERR:
    for e in ERR: print("✗", e)
    print(f"\n오류 {len(ERR)}건 — 배포를 멈춰요. 고친 뒤 다시 검수하세요.")
    sys.exit(1)
print("✓ 오류 0건 — 배포해도 좋아요.")
