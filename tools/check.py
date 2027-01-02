#!/usr/bin/env python3
"""배우다스피치 자동 검수 — 오류가 하나라도 있으면 종료코드 1 (배포 중단).
사용: python3 tools/check.py          (정적 + 화면 점검)
      python3 tools/check.py --static (정적 점검만, 빠름)
"""
import time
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
if os.path.exists(os.path.join(ROOT, 'learn', 'tune.json')) and subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'tune_check.py')]).returncode: err('배운 것', 'learn/tune.json 을 고쳐 주세요')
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
# 1-8 핵심 훈련 26 (v59.0): 번호 26개 · 겹침 · 빈칸 · 출처 표시 · 쓰면 안 되는 말 · 화면 자료와 파일이 같은지
if "\nconst CR=[" in HTML:
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from core_check import check as _core
    for x in _core(os.path.join(ROOT, "core", "core26.json"), HTML): err("핵심 훈련", x)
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
    FLOWS[f"매일 연습 {_n + 1}일째"] = f"S.pp=null;window.__day=null;S.nw={{w:'{_w}',n:{_n},d:'',al:'no',mg:1,h:[[],[],[],[]]}};save();show('s-home');dpStart()"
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
    pg.evaluate("()=>{window.__fin=(window.__fin||0)+1;document.querySelectorAll('#dp .fn-f button')[1].click()}"); pg.clock.run_for(2400)
    if pg.evaluate("!!document.querySelector('#dp .fn-f')"): err("끝 화면", f"{name} · 한 번 눌러도 안 끝나요")
    return True
def over(pg, name):
    found = set(); n = 0; left = 0; seen = []  # 실패하면 어느 화면이었는지 남겨요
    def look():
        r = pg.evaluate(OVER)
        for x in r or []:
            if x not in found: found.add(x); err("새 흐름", f"{name} · {n}번째 화면 · {x}")
        return r is not None
    lib = LEARN and name.startswith("도서관")
    for n in range(90):
        pg.clock.run_for(450)
        if not look(): break
        seen.append(pg.evaluate("()=>{const e=document.getElementById('dp');return e?((e.querySelector('h2')||e.querySelector('.nw-in')||{}).textContent||'').trim().slice(0,20):''}"))
        # 시계는 빨리 돌리지만 마이크는 진짜 시간에 열려요 · 같은 화면이 이어지면 진짜로 기다려요 (걸음 수 기준은 그대로 90)
        if len(seen) > 5 and len(set(seen[-6:])) == 1: time.sleep(.25)
        if lib:  # 도서관(v51.0): 말하지 않고 눌러서 익히고, 한눈에 카드에서 딱 맞는 연습으로 이어져요
            if pg.evaluate("!!document.querySelector('#dp .nw-mic,#dp .nw-lv,#dp .nw-rec')"): err("도서관", f"{name} · 말하는 화면이 나와요")
            if pg.evaluate("!!document.querySelector('#dp .lb-e')"):
                pg.evaluate("document.querySelector('#dp .lb-go').click()"); pg.clock.run_for(400)
                if not pg.evaluate("!!document.querySelector('#dp .nw-go2')&&document.getElementById('s-practice').classList.contains('on')"): err("도서관", f"{name} · 연습실로 이어지지 않아요")
                return
        if finish(pg, name): continue
        if pg.evaluate("window.__fin||0") and pg.evaluate("!!document.getElementById('ct-go')||!!document.getElementById('ct-no')"):  # 이어 하기(v67.0): 끝 화면 다음에 할 일을 하나만 권해요 · 그만하기를 누르면 바로 닫혀요
            r = pg.evaluate("()=>{const t=document.getElementById('dp').innerText;return t.includes('다음 연습')&&t.includes('끝나면')&&t.includes('오늘은 여기까지')}")
            if not r: err("이어 하기", f"{name} · 다음 연습, 끝나면, 그만하기가 다 보이지 않아요")
            pg.evaluate("()=>[...document.querySelectorAll('#dp button')].find(b=>b.textContent.trim()==='오늘은 여기까지').click()"); pg.clock.run_for(500)
            if pg.evaluate("!!document.getElementById('dp')"): err("이어 하기", f"{name} · 그만하기를 눌러도 안 닫혀요")
            break
        t = pg.evaluate(r"""()=>{const e=document.getElementById('dp');if(!e)return 'x';{const D=window.__day||(window.__day=[0,0,0]),x=e.innerText;if(/(^|\n)왜\n/.test(x))D[0]=1;if(/이렇게 (돼요|풀어요)/.test(x))D[1]=1;if(/하고 와요/.test(x))D[2]=1}const g=[...e.querySelectorAll('.nw-gd button:not([disabled])')];const v=q=>{const b=e.querySelector(q);return b&&b.offsetParent?b:null};if(window.__lv&&/레벨 \d 도전/.test(e.innerText))window.__lv=2;if(e.querySelector('.u-w')){const w=[...e.querySelectorAll('.u-w b')].map(b=>b.textContent.trim());if(w.length!==(e.querySelector('.u-w1')?2:3)||w.some(x=>x.length<3))window.__why=(window.__why||0)+100;else window.__why=(window.__why||0)+1}if(/두 번째|2번째/.test(e.innerText)||[...e.querySelectorAll('.dp-tag,.nw-in,.dp-in>h2')].some(x=>/한 번 더/.test(x.textContent)))window.__two=1;{const c=[...e.querySelectorAll('.cr-l button:not(:disabled)')];if(c.length&&!e.querySelector('.cr-l .sel,.cr-l .ok')){c[0].click();return 'cr'}}if(window.__lv&&v('#u-lv')){v('#u-lv').click();return 'lv'}
          if(g.length){const h=e.querySelector('h2').textContent,i=/무슨 말을/.test(h)?window.__k||0:/무엇을 준비할까요/.test(h)?window.__iv||0:0;(g[i]||g[0]).click();return h}
          const b=v('.nw-go2')||v('.nw-n')||v('.dp-n');if(b){b.click();return b.textContent}return ''}""")
        left = left + 1 if not t else 0
        if left > 25: err("새 흐름", f"{name} · {n}번째 화면에서 멈춰요"); break
    else: err("새 흐름", f"{name} · 끝까지 가지 못했어요 · 마지막 화면 {seen[-8:]}")
    if "function ptTick" in HTML and pg.evaluate("PT.s") <= 0: err("연습 시간", f"{name} · 연습한 시간이 안 올라가요")
    if HASFIN and pg.evaluate("window.__fin||0") != 1: err("끝 화면", f"{name} · 같은 끝 화면이 {pg.evaluate('window.__fin||0')}번 나와요")
    if UNI and not name.startswith("내 말"):
        w = pg.evaluate("window.__why||0"); dd = pg.evaluate("window.__day||[]")
        # 매일 연습(76.0): 따로 된 상자 대신 흐름 속에서 · 왜(방법 화면) → 이렇게 돼요 → 밖에서 하고 와요
        if name.startswith("매일 연습") and sum(dd) == 3 and w < 100: w = 1
        if not w or w >= 100: err("새 흐름", f"{name} · 왜 · 효과 · 행동이 다 보이지 않아요 {dd}")
        if name.startswith("레벨업"):
            if pg.evaluate("window.__lv") != 2: err("레벨업", f"{name} · 레벨 도전 화면이 안 나와요")
        elif not name.startswith(("매일", "훈련")) and not pg.evaluate("window.__two||0"): err("새 흐름", f"{name} · 두 번 되풀이하지 않아요")
    if n < 5 and not name.startswith("레벨업"): err("새 흐름", f"{name} · 화면이 {n}개뿐이에요")
# 한 가지 방식(v48.0): 연습실 353개 · 놀이 · 훈련 · 도서관 · 코스 · 면접이 모두 시작 화면 → 두 번 되풀이 → 같은 끝 화면
UNI = "function uGo(" in HTML
LEARN = "function uLearn(" in HTML
if UNI:
    _k = re.findall(r'"k":"([a-zA-Z0-9_]+)"', "")
    _new = {k: v for k, v in FLOWS.items() if k.startswith(("매일 연습", "내 말 만들기"))}
    _pre = "S.nw={w:'pt',n:3,d:'',al:'no',mg:1,h:[[],[],[],[]]};save();show('s-practice');"
    for i in range(0, 353): _new[f"연습실 {i + 1}번째"] = _pre + f"uGo(uPrac(PRAC[{i}].k))"
    for i in range(0, 940, 19): _new[f"도서관 {i}번"] = _pre + f"uGo(uLib(LIB.map((_,j)=>j).find(j=>j>={i}&&LIB_HIDE[j]===undefined&&LIB_PF(j))))"
    for g in "order pick feel catch walk beat stop pose dice".split(): _new[f"놀이 {g}"] = _pre + f"uGo(uPlay('{g}'))"
    for i in range(4): _new[f"훈련 {i + 1}"] = _pre + f"uGo(uTr({i}))"
    for g in "bdgjsoun" if "\nSND=[" in HTML else (): _new[f"헷갈리는 소리 {g}"] = _pre + f"S.snd={{sn_{g}:{{n:{ord(g) % 4}}}}};uGo(SNX.sn_{g})"
    for i in range(1, 39) if "\nconst CR=[" in HTML else (): _new[f"핵심 훈련 {i}"] = _pre + f"uGo(crObj('tr_{i:02d}',{i % 3}))"
    for i in range(0, 38, 5): _new[f"코스 {i + 1}"] = _pre + f"runCourse(COURSES[{i}].k)"
    for i in range(1, 5): _new[f"면접 준비 {i}"] = _pre + f"window.__iv={i};ivOpen()"
    if LEARN:
        for i in range(0, 353, 27): _new[f"레벨업 {i + 1}"] = _pre + f"{{const o=[...PRAC.slice({i}),...PRAC].map(p=>uPrac(p.k)).find(uHasLv);window.__lv=1;S.pTry={{[o.k]:today()}};S.lvP={{[o.k]:{i // 27 % 5 + 1}}};uGo(o)}}"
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
    ctx = b.new_context(locale="ko-KR",viewport={"width": 390, "height": 844}, permissions=["camera", "microphone"])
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
                if(x.li!==undefined){if(/녹음|녹화|(두|찍은) 영상|다시 찍|나란히/.test(z.x))bad.push(at+" · 연습 중에 할 수 없는 일이에요");if((ty==="say"||ty==="own")&&/(?<!인)(정해|준비해|골라|찾아|적어|써)요$/.test(z.x))bad.push(at+" · 말하기인지 안내인지 헷갈려요");if(/(공포|말하기)를 줄여 말해|^(고|를|을|이라고|,) |,,|\\( ?\\)|를말|을말/.test(z.x))bad.push(at+" · 글이 끊겼어요")}}}
              const h=document.getElementById("s-home");if(h&&[...h.querySelectorAll("button")].some(b=>/곧 말할 일/.test(b.textContent)&&getComputedStyle(b).display!=="none"))bad.push("첫 화면에 ‘곧 말할 일’이 보여요");return [n,bad]}""")
            for x in r2[1][:30]: err("말하기·안내", x)
            print(f"  말하기·안내 {r2[0]}단계 점검 끝")
            for f in ("asr/worker5.js", "asr/enc.bin"):
                if "worker5.js" in HTML and not os.path.exists(os.path.join(ROOT, f)): err("음성 인식", f + " 파일이 없어요")
        # 소리 판정(v51.1): 누구나 그렇게 말하는 소리와 숫자는 맞게, 다른 말과 빠진 말은 틀리게
        if "const asNum" in HTML:
            for x in pg.evaluate("""()=>{const T=(t,h,w)=>{const k=[...h].filter(c=>c!==" ").map((c,i)=>[c,.93,300+i*180]),A=asJudge(t,k,null);return A.pass===w?0:"“"+t+"” 을 “"+h+"” 로 말하면 "+(A.pass?"통과돼요":"안 통과돼요")};
              return [T("네가 늦어서 걱정했어.","니가 늦어서 걱정했어",true),T("회의는 세 시에 시작합니다.","회의는 3시에 시작합니다",true),T("나의 마음을 말할게요.","나에 마음을 말할게요",true),T("안녕하세요. 만나서 반갑습니다.","안녕하세요 만나서 반갑습니다",true),T("안녕하세요. 만나서 반갑습니다.","안녕하세요 헤어져서 반갑습니다",false),T("저는 끝까지 할 수 있습니다!","저는 할 수",false),T("오늘 날씨가 정말 좋네요.","내일 만나요 우리",false),T("물 한 잔 부탁드려요.","빵 두 개 부탁드려요",false)].filter(Boolean)}"""): err("소리 판정", x)
        print(f"  글과 움직임 {r[0]}곳 점검 끝"); pg.close()
    # 도서관과 연습실(v51.0): 688개 질문을 두 가지 폰 크기로 모두 열어 봐요 · 까닭 세 칸, 방법 셋, 실수 하나, 딱 맞는 연습, 넘침 없음
    SH = next(([int(x) for x in a[8:].split("/")] for a in sys.argv[1:] if a.startswith("--shard=")), [0, 1])
    if LEARN and (not only or len(sys.argv) > 1 and any(a.startswith("--shard=") for a in sys.argv)):
        for W, H in ((390, 780), (320, 640)):
            pg = b.new_page(locale="ko-KR",viewport={"width": W, "height": H})
            pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
            pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            r = pg.evaluate(r'''async([sh,of])=>{const bad=[],T=t=>String(t).replace(/<[^>]+>/g,"");S.track="A";S.asrNo=today();S.nw={w:"",n:3,d:"",al:"no",h:[[],[],[],[]],pl:{c:{},b:{},star:9}};let n=0;
              const shown=LIB.map((_,i)=>i).filter(i=>LIB_HIDE[i]===undefined&&LIB_PF(i));for(const i of shown)if(!LCH[i])bad.push("도서관 "+i+" · 까닭과 방법이 없어요");
              const fit=(i,w)=>{const m=document.querySelector("#dp .dp-m");if(m.scrollHeight-m.clientHeight>6)bad.push("도서관 "+i+" "+w+" · 세로 넘침 "+(m.scrollHeight-m.clientHeight));if([...m.querySelectorAll("*")].some(x=>!x.closest(".g3")&&x.getBoundingClientRect().right>innerWidth+1))bad.push("도서관 "+i+" "+w+" · 가로 넘침");const g=m.querySelector(".g3");if(g&&g.offsetHeight<52)bad.push("도서관 "+i+" "+w+" · 그림이 너무 작아요 "+g.offsetHeight);if(/undefined|NaN|null|서원|장면|\(#/.test(m.innerText))bad.push("도서관 "+i+" "+w+" · 보이면 안 되는 글")};
              {const st=document.createElement("style");st.textContent="*,*::before,*::after{animation:none!important;transition:none!important}";document.head.append(st)}dpOpen(null);const P=q=>[...document.querySelectorAll("#dp .pl-c button")].find(b=>b.dataset.i===String(q)),z=()=>new Promise(r=>setTimeout(r));
              for(const K of Object.keys(LCH)){const i=+K;if(i%of!==sh)continue;n++;const [c,s,m,k]=LCH[i],p=uPrac(k);if(new Set(c).size!==3||c.some(x=>!/요$|요[!?.]$/.test(x)))bad.push("도서관 "+i+" · 까닭 세 칸이 이상해요");if(new Set([...s,m]).size!==4||!m)bad.push("도서관 "+i+" · 방법과 실수가 겹쳐요");if(!p){bad.push("도서관 "+i+" · 없는 연습 "+k);continue}
                for(let j=0;j<3;j++){const a=lAct(s[j],i,j);if(a&&!B3.acts().includes(a.slice(2).split("|")[0]))bad.push("도서관 "+i+" · 없는 동작 "+a)}
                const go=f=>{f(++DP.k,i).catch(()=>{})};lHead(0);go(lA);P(0).click();await z();dpFit();fit(i,"답");lHead(1);go(lW);fit(i,"까닭");for(const q of [0,1,2])P(q).click();await z();dpFit();fit(i,"까닭 끝");if(!document.querySelector("#dp .lb-c"))bad.push("도서관 "+i+" · 까닭을 순서대로 눌러도 안 끝나요");lHead(2);go(lH);fit(i,"방법");for(const q of [3,0,1,2])P(q).click();await z();dpFit();fit(i,"방법 끝");lHead(3);go(lR);fit(i,"기억");if(new Set([0,1,2].map(q=>P(q).textContent)).size!==3)bad.push("도서관 "+i+" · 기억 문제에 같은 답이 있어요");P(0).click();await z();dpFit();fit(i,"기억 끝");
                lEnd(i,"s-lib");const e=document.querySelector("#dp .lb-e");if(!e.querySelector(".lb-go").textContent.includes(p.n))bad.push("도서관 "+i+" · 연습 이름이 달라요");const M=document.querySelector("#dp .dp-m");if(M.scrollHeight-M.clientHeight>90)bad.push("도서관 "+i+" 카드 · 너무 길어요 "+(M.scrollHeight-M.clientHeight));if(/undefined|서원|장면/.test(e.innerText))bad.push("도서관 "+i+" 카드 · 보이면 안 되는 글");if(typeof lQA==="function"){lQA(i,"s-lib");await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const m=document.querySelector("#dp .dp-m"),o=m.scrollHeight-m.clientHeight;if(o>8)bad.push("도서관 "+i+" 바로 답 · 세로 넘침 "+o);if([...m.querySelectorAll("*")].some(x=>!x.closest(".g3")&&x.getBoundingClientRect().right>innerWidth+1))bad.push("도서관 "+i+" 바로 답 · 가로 넘침");DP.el.classList.remove("qa","qs");const L=lNext(i);if(L.length<2||!L.includes(i))bad.push("도서관 "+i+" · 다음 질문이 없어요")}dpClose();dpOpen(null)}
              for(const x of PRAC.map(q=>uPrac(q.k)))if(uHasLv(x)){const H=v=>{const d=document.createElement("div");d.innerHTML=uCue(x.say,v);return d.textContent},h=t=>(t.match(/[가-힣]/g)||[]).length,a=h(x.say);if(!(h(H(2))<a&&h(H(3))<=h(H(2))&&h(H(3))>0&&h(H(4))===0&&h(H(5))===0))bad.push("레벨 "+x.n+" · 가리기가 레벨에 안 맞아요")}
              return [n,bad]}''', SH)
            for x in r[1][:30]: err(f"도서관 {W}", x)
            print(f"  도서관 {W}폭 {r[0]}개 점검 끝 · 고칠 것 {len(r[1])}"); pg.close()
    # 나의 성장(v52.0): 힘마다 연습이 있고, 해낸 만큼만 자라고 줄지 않으며, 두 가지 폰 크기에서 모든 화면이 넘치지 않아요
    if "function gwV(" in HTML and (not only or SH[0] == 0):
        for W, H in ((390, 780), (320, 640)):
            pg = b.new_page(locale="ko-KR",viewport={"width": W, "height": H}); er = []; pg.on("pageerror", lambda x: er.append(str(x)[:120]))
            pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
            pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            for x in pg.evaluate(r"""async()=>{const bad=[],z=t=>new Promise(r=>setTimeout(r,t||0));S.track="A";S.asrNo=today();S.onboarded=true;S.nw={w:"nw",n:9,d:"",al:"no",sy:0,h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.lvP={};S.gp={};
              let p=-1;for(const [w,r] of [[0,0],[10,0],[29,0],[30,0],[60,0],[90,1],[150,1],[240,2],[260,3],[400,5],[430,7],[900,9]]){S.nw.sy=w;S.nw.rl=Array.from({length:r},()=>({d:"2026-01-01",k:0,r:0}));const v=gwV();if(!(v>=p&&v<=4))bad.push("자라는 값이 거꾸로 가요 "+w+"/"+r+" "+v);p=v;const t=gwBar();if(/undefined|NaN|-\d/.test(t.replace(/<[^>]+>/g,"")))bad.push("남은 수가 이상해요 "+t.replace(/<[^>]+>/g," "))}
              if(gwV()!==4)bad.push("끝까지 자라지 않아요");S.nw.sy=0;S.nw.rl=[];
              for(const q of POW){const o=gwPick(q.c);if(!o||PW[o.k]!==q.c)bad.push(q.n+"을 키울 연습이 없어요")}for(const x of PRAC)if(PW[x.k]&&PWK[PW[x.k]]===undefined)bad.push(x.k+" 힘 이름이 틀려요");for(const id in GPG)if(PWK[GPG[id]]===undefined)bad.push("놀이 힘 "+id);
              const fit=n=>{const m=document.querySelector("#dp .dp-m");if(!m)return bad.push(n+" 화면이 없어요");if(m.scrollHeight-m.clientHeight>8)bad.push(n+" · 세로 넘침 "+(m.scrollHeight-m.clientHeight));if([...m.querySelectorAll("*")].some(x=>!x.closest(".g3")&&x.getBoundingClientRect().right>innerWidth+1))bad.push(n+" · 가로 넘침");if(/undefined|NaN|null|서원/.test(m.innerText))bad.push(n+" · 보이면 안 되는 글")};
              const st=document.createElement("style");st.textContent="*,*::before,*::after{animation:none!important;transition:none!important}";document.head.append(st);
              for(let s=1;s<5;s++){S.nw.sy=GWQ[s][0];S.nw.rl=Array.from({length:GWQ[s][1]},()=>({d:"2026-01-01",k:0,r:0}));S.gw={v:s-1,s:s-1};gwUp();await z(60);fit("자란 날 "+s);const k=document.querySelector("#dp .nw-go2");k.click();await z(30);if(document.querySelector("#dp"))bad.push("자란 날 화면이 안 닫혀요")}
              S.nw.sy=40;S.nw.rl=[];S.gw={v:1,s:1};S.un=0;S.nw.un=[{d:"2026-01-01",k:"decline",n:"거절",src:"p",v:"h"}];const w0=gwW();gwUse("s-growth");await z(80);const T=q=>document.querySelectorAll("#dp .nw-gd button")[q];fit("누구에게");T(0).click();await z(320);fit("어떤 말");T(0).click();await z(320);fit("어땠어요");T(2).click();await z(400);fit("써 본 뒤");if(gwW()-w0!==10)bad.push("실제로 쓴 말이 10만큼 자라지 않아요 "+(gwW()-w0));if(!gwDid())bad.push("오늘 써 본 말이 안 남아요");DP.fb=null;dpClose();
              S.gvl=[];show("s-growth");nwGrow();await z(500);const g=document.getElementById("s-growth");for(const c of [".gw-u",".gp-c",".gv-c"])if(!g.querySelector(c))bad.push("나의 성장에 "+c+" 칸이 없어요");if(document.documentElement.scrollWidth>innerWidth+1)bad.push("나의 성장 · 가로 넘침");UGG="pow";nwGrow();const M=[...g.querySelectorAll(".gp-m button")].map(x=>x.getBoundingClientRect());if(M.length!==7)bad.push("힘이 7개가 아니에요");M.forEach((a,i)=>M.slice(i+1).forEach(b=>{if(Math.hypot(a.x-b.x,a.y-b.y)<a.width-6)bad.push("힘 동그라미가 겹쳐요")}));if(/undefined|NaN/.test(g.innerText))bad.push("나의 성장 · 코드 글자");if(g.querySelectorAll(".nw-go").length>1)bad.push("나의 성장 · 손가락 안내가 여러 개예요");
              return bad}"""): err(f"나의 성장 {W}", x)
            for x in er[:3]: err(f"나의 성장 {W}", "자바스크립트 오류 " + x)
            print(f"  나의 성장 {W}폭 점검 끝"); pg.close()
    # 네 탭의 첫 화면(v55.0): 큰 단추 하나와 그림 칸 둘. 한 화면에 들어오고, 묶어도 빠진 것이 없으며, 뒤로 가기가 한 단계씩 가요
    if "const PGR=" in HTML and (not only or SH[0] == 0):
        for W, H, LIM in ((390, 780, 1.08), (360, 740, 1.1), (320, 640, 1.32)):
            pg = b.new_page(locale="ko-KR",viewport={"width": W, "height": H}); er = []; pg.on("pageerror", lambda x: er.append(str(x)[:120]))
            pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
            pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            for x in pg.evaluate(r"""async LIM=>{const bad=[],z=t=>new Promise(r=>setTimeout(r,t||0)),d=document,A=q=>[...d.querySelectorAll(q)].filter(e=>e.offsetParent),tab=t=>d.querySelector(`#tabs [data-tab="${t}"]`).click();S.track="A";S.asrNo=today();S.onboarded=true;const N0=()=>({w:"nw",n:9,d:"",al:"no",sy:0,h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}});S.nw=N0();S.name="하늘";
              const fit=(n,l)=>{const h=d.documentElement.scrollHeight/innerHeight;if(h>(l||LIM))bad.push(n+" · 화면 "+h.toFixed(2)+"개 길이예요");if(d.documentElement.scrollWidth>innerWidth+1||A(".screen.on *").some(e=>!e.closest(".g3")&&e.getBoundingClientRect().right>innerWidth+1))bad.push(n+" · 가로 넘침");const t=d.querySelector(".screen.on").innerText;if(/undefined|NaN|null/.test(t)||n!=="무료 상담"&&/서원/.test(t))bad.push(n+" · 보이면 안 되는 글");for(const e of A(".screen.on .tb-g button,.screen.on .tb-p button,.screen.on .tb-b")){const r=e.getBoundingClientRect();if(r.width<36||r.height<39.5)bad.push(n+" · 누르기 작은 단추 "+e.textContent+" "+r.width.toFixed(1)+"×"+r.height.toFixed(1))}for(const m of A(".screen.on .tb-g img,.screen.on .tb-t img"))if(m.complete&&!m.naturalWidth)bad.push(n+" · 그림이 없어요 "+m.getAttribute("src"))};
              const all=q=>{let m,c=0;while((m=A(".screen.on .tb-m")[0])&&c++<60)m.click();return A(q).map(e=>e.dataset.u)},miss=(n,want,got)=>{const g=new Set(got.map(String)),L=want.filter(k=>!g.has(String(k)));if(L.length)bad.push(n+" · 찾을 수 없는 것 "+L.length+"개: "+L.slice(0,5).join(", "))},two=(n,k)=>{const c=A(".screen.on .tb-g button").length;if(c!==(k||2))bad.push(n+" 그림 칸이 "+c+"개예요")};
              const chips=k=>{const L=A(".screen.on .tb-p button").map(e=>e.dataset.c);if(L.length>(k||4))bad.push("갈래가 너무 많아요 "+L);return L},tap=q=>{const e=A(".screen.on "+q)[0];if(e)e.click();else bad.push("단추가 없어요 "+q)},home=n=>{let k=0;while(k<5&&!A(".screen.on .u-go").length&&appBack())k++;if(!A(".screen.on .u-go").length)bad.push(n+" · 뒤로 가기로 첫 화면에 못 가요");return k},step=(n,k)=>{const h=home(n);if(h!==k)bad.push(n+" · 뒤로 가기가 "+h+"번이에요")};
              tab("s-home");renderHome();await z(1000);fit("오늘");if(A("#hm-t0 [data-hk]").length!==4)bad.push("오늘 · 고민 넷이 없어요");if(/곧 말|1분/.test(d.querySelector("#s-home").innerText.replace(/약 \d+분/g,"")))bad.push("오늘 · 빼기로 한 글이 보여요");d.querySelector("#hm-o").click();await z(60);/* 그림 네 칸 → 고민 목록 (76.0) */if(A("#hm-r [data-hg]").length!==4)bad.push("오늘 · 고민 그림 칸이 넷이 아니에요");(A("#hm-r [data-hg]")[0]||{click(){}}).click();await z(40);if(A("#hm-r [data-hk]").length<4)bad.push("오늘 → 다른 고민 찾기가 안 열려요");closeSheet();
              S.nw.n=0;tab("s-home");renderHome();await z(60);if(A("#s-home [data-hk]").length!==4||A("#h-start").some(e=>e.offsetParent))bad.push("첫날 · 고민 넷만 있어야 해요");S.nw=N0();S.nw.d=today();ppStart("tr_19");jlN().i=7;save();tab("s-home");renderHome();await z(60);fit("오늘 마친 뒤",LIM+.08);if(!A("#s-home .tb-co").length)bad.push("오늘 마친 뒤 · 상담 단추가 없어요");S.nw=N0();S.pp=null;S.ld=null;
              tab("s-practice");await z(80);fit("연습실");two("연습실",4);let got=[];const op=g=>{tab("s-practice");tap(`.tb-g [data-g="${g}"]`)};
              op("my");fit("고민 찾기");two("고민 찾기",4);if(A("#my-mb .btn").some(x=>x.offsetParent))bad.push("고민 찾기 · 다른 길이 처음부터 펴져 있어요");tap("#my-mo");fit("고민 찾기 · 다른 방법");if((L=>L.length-(L.some(t=>t==="책으로 찾기")?1:0)!==4/* 책으로 찾기는 책 글을 받은 뒤에만 */)(A("#my-mb .btn").filter(x=>x.offsetParent).map(x=>x.textContent)))bad.push("고민 찾기 · 다른 길이 다 안 보여요 "+A("#my-mb .btn").map(x=>x.textContent));tap(".tb-n");fit("곧 말해야 해요");if(["u-s1","u-iv","nw-chg"].some(i=>!$(i))||!A('[data-my=""]').length)bad.push("곧 말해야 해요 · 빠진 단추가 있어요");step("곧 말해야 해요",2);
              for(const g of LGR){op("my");tap(`[data-g="${g[0]}"]`);fit("고민 "+g[1]);for(const c of chips()){tap(`.tb-p [data-c="${c}"]`);const L=all("[data-u]");if(!L.length)bad.push("고민 "+c+" · 비어 있어요");got.push(...L)}step("고민 "+g[1],2)}miss("고민 찾기",[...PRAC.map(p=>p.k).filter(k=>typeof DUPM==="undefined"||!DUPM[k]),...UWK.map((x,i)=>"w"+i)],got);
              for(const [g,n,c] of [["day","매일",NWT.length],["play","놀이",(typeof snOpen==="function"?1:0)+PL.filter(p=>plOk(p.id)).length+(B3.ok?1:0)],["emo","연기",ACG.length+2],["gd","지키기",GDG.length]]){op("tr");chips();tap(`.tb-p [data-c="${g}"]`);fit(n,LIM+.1);const m=A(".screen.on .tb-m")[0];if(m)m.click();if(A(".tb-t button").length!==c)bad.push(n+" · "+c+"개가 아니에요 "+A(".tb-t button").length)}
              got=[];for(const g of GDG){op("tr");tap('[data-c="gd"]');tap(`[data-gg="${g[0]}"]`);got.push(...all("[data-u]"));if(!/112/.test($("u-pr").innerText))bad.push("지키는 힘 · 112 안내가 없어요");step("지키는 힘",2)}miss("지키는 힘",GRD.map(o=>o.k),got);got=[];for(const g of [...ACG.map(g=>g[0]),"em"]){op("tr");tap('[data-c="emo"]');tap(`[data-ac="${g}"]`);got.push(...all("[data-u]"));step("연기",2)}miss("연기",[...ACX,...EMO].map(o=>o.k),got);op("tr");tap('[data-c="emo"]');$("u-mono").click();miss("1분 독백",PRAC.filter(p=>/^mono/.test(p.k)).map(p=>p.k),all("[data-u]"));
              S.sessions=[1,2,3].map(i=>({date:addDays(today(),-i)}));S.pt={d:{[today()]:200},t:400};S.gvl=[];save();tab("s-growth");await z(80);fit("나의 성장",LIM+.05);two("나의 성장");if(!A("#ug-s").length)bad.push("나의 성장 · 설정 단추가 없어요");if(!A(".tb-co").length)bad.push("나의 성장 · 상담 단추가 없어요");
              for(const [q,n,w,c] of [['[data-g="pow"]',"7가지 힘",".gp-m button"],['[data-g="pow"]',"내 목소리",".gv-r","voice"],['[data-g="pow"]',"연습 시간",".pt-c","log"],[".tb-co","무료 상담",'[data-co="1"]'],["#ug-s","설정","#set-reset"]]){tab("s-growth");tap(q);if(c)tap(`[data-c="${c}"]`);fit(n,LIM+.05);if(!A(w).length)bad.push(n+" · 내용이 안 보여요");if(A(".screen.on .tb-b").length!==1)bad.push(n+" · 돌아가기가 하나가 아니에요");tap(".tb-b");if(UGG||!A(".tb-g button").length)bad.push(n+" · 돌아가기가 안 돼요");tap(q);step(n,1)}tap('[data-g="use"]');if(!/누구에게|걱정/.test((d.querySelector("#dp h2")||{}).textContent||""))bad.push("써 본 말이 안 열려요");DP.fb=null;dpClose();
              {const k=[S.nw,S.pt,S.gp,S.sessions,S.lvP];S.nw={w:"nw",n:0,d:"",al:"no",h:[[],[],[],[]],pl:{c:{},b:{},star:0}};S.pt={d:{},t:0};S.gp={};S.lvP={};S.sessions=[];tab("s-growth");await z(60);fit("첫날 나의 성장",LIM+.05);tap('[data-g="pow"]');for(const g of ["pow","voice","log"]){tap(`[data-c="${g}"]`);if(UGG!==g||!A(".tb-b").length)bad.push("첫날 "+g+" 칸이 안 열려요")}[S.nw,S.pt,S.gp,S.sessions,S.lvP]=k}
              tab("s-lib");await z(80);fit("도서관");two("도서관",3);const q=$("lib-q");if(q.placeholder!=="긴장, 발표, 면접, 자신감, 발음"||!q.offsetParent)bad.push("도서관 · 찾기 칸 예시가 달라요 "+q.placeholder);const sh=LIB.map((_,i)=>i).filter(i=>LIB_HIDE[i]===undefined&&LIB_PF(i)),LT=sh.map(i=>(uLib(i)||{}).t||"").sort((a,b)=>b.length-a.length)[0],F=FAQ.flatMap(f=>f[1]);
              /* 오늘의 물음은 날마다 바뀌어요 · 가장 긴 물음이 나오는 날도 오늘 미리 재요 */{const h=$("u-lib").querySelector("h2"),b=h.textContent;h.textContent=LT;fit("도서관 가장 긴 물음");h.textContent=b}
              if(F.length!==30||new Set(F).size!==30||F.some(i=>!sh.includes(i)||!LCH[i]))bad.push("자주 묻는 질문이 30개가 아니에요 "+new Set(F).size);tap('[data-g="#faq0"]');got=[];for(const c of chips(5)){tap(`[data-c="${c}"]`);fit("자주 묻는 질문 "+c,LIM);const L=A("[data-u]").map(e=>e.dataset.u);if(L.length!==6)bad.push("자주 묻는 질문 "+c+" · 6개가 아니에요");got.push(...L)}miss("자주 묻는 질문",F,got);step("자주 묻는 질문",1);
              got=[];for(const g of LGR){tab("s-lib");tap('[data-g="#sub"]');two("주제별",4);tap(`.tb-g [data-g="${g[0]}"]`);fit("도서관 "+g[1],LIM+.05);for(const c of chips()){tap(`.tb-p [data-c="${c}"]`);got.push(...all("[data-u]"))}step("도서관 "+g[1],2)}tab("s-lib");tap('.tb-g [data-g="hb"]');for(const c of chips(5)){tap(`.tb-p [data-c="${c}"]`);fit("인간 "+c,LIM+.05);const L=all("[data-u]");if(L.length!==20)bad.push("인간 "+c+" · 20개가 아니에요 "+L.length);got.push(...L)}step("인간",1);miss("도서관",sh,got);if(LGR.length!==4)bad.push("고민 찾기에 다른 갈래가 끼었어요");
              for(const w of FAQ.map(f=>f[0])){tab("s-lib");q.focus();if(A(".tb-p button").length!==5)bad.push("찾기 · 예시 낱말이 안 보여요");tap(`[data-c="${w}"]`);if(A("#lib-body [data-u]").length<5)bad.push("찾기 "+w+" · 나온 것이 너무 적어요");fit("찾기 "+w,LIM+.05);step("찾기 "+w,1)}
              S.libMem={[sh[2]]:{n:0,d:addDays(today(),-3)}};tab("s-lib");if(lDue().length&&!/떠올리기/.test($("u-lib").innerText))bad.push("도서관 · 다시 떠올릴 것이 안 보여요");fit("도서관 떠올리기",LIM+.05);
              return [...new Set(bad)]}""", LIM): err(f"탭 {W}", x)
            for x in er[:3]: err(f"탭 {W}", "자바스크립트 오류 " + x)
            print(f"  네 탭 첫 화면 {W}폭 점검 끝"); pg.close()
        # 빠진 낱말 짚기(v56.0): 낱말이 빠지면 통과하지 않고 그 말을 짚어요 · 다 들리면 통과해요
        if "A.wd" in HTML:
            pg = b.new_page(locale="ko-KR"); pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            for x in pg.evaluate(r"""()=>{const bad=[],q="오늘은 약속이 있어서 어려워요.",f=(L,w)=>{const k=L.map((x,i)=>[x,.95,i*300]);k.fit={o:[...q.replace(/[^가-힣]/g,"")].map((c,i)=>[.95,0,i*150]),s:-3,g:-3,w};return k};
              S.asFix=0;const J=(L,w)=>{const k=f(L,w);return asJudge(q,k,k.fit)};let A=J(["▁오늘은","▁약속이","▁있어서","▁어려워요."],[[-9,0],[-9,0],[-9,0],[-9,0]]);if(!A.pass||A.wd)bad.push("다 말했는데 통과하지 않아요");
              for(const i of [0,1,2]){const W=q.replace(".","").split(" "),w=W.map((_,j)=>j===i?[20,21]:[-9,0]);A=J(W.filter((_,j)=>j!==i).map(x=>"▁"+x),w);if(A.pass)bad.push("낱말이 빠졌는데 통과해요 "+W[i]);if(!A.wd||A.wd.w!==W[i]||!A.wd.no)bad.push("빠진 말을 못 짚어요 "+W[i]);const m=dpJudge({q},{A,TK:[["가",.9,0]],hf:-18,db:-20,g:0,lim:1500,pt:1,dur:3000});if(m[0]||!m[1].includes(W[i]))bad.push("빠진 말 안내가 달라요 "+m[1])}
              A=J(["▁오늘은","▁생일이","▁있어서","▁어려워요."],[[-9,0],[2,18],[-9,0],[-9,0]]);if(A.pass||!A.wd||A.wd.w!=="약속이"||A.wd.no)bad.push("다르게 말한 낱말을 못 짚어요");return bad}"""): err("빠진 낱말", x)
            pg.close(); print("  빠진 낱말 짚기 점검 끝")
        # 핵심 훈련 26(v59.0): 목록 · 컨디션 세 가지 · 견주기 · 지난번에 정한 일 · 수업 자료 화면 · 녹취록에서 이름 지우기
        for W, H in ((390, 780), (320, 640)) if "\nconst CR=[" in HTML else ():
            pg = b.new_page(locale="ko-KR",viewport={"width": W, "height": H}); er = []; pg.on("pageerror", lambda x: er.append(str(x)[:120]))
            pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
            pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            for x in pg.evaluate(r"""async()=>{const bad=new Set(),z=t=>new Promise(r=>setTimeout(r,t||0)),d=document;S.name="하늘";S.track="A";S.asrNo=today();S.onboarded=true;S.nw={w:"iv",n:9,d:"",al:"no",h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.cr={};
              if(CR.length!==38||crCk().length)bad.add("자료 · "+crCk().join(", "));const P=new Set(PRAC.map(p=>p.prob)),A=B3.acts?B3.acts():0;for(const c of CR){if(P.has(c.p))bad.add(c.id+" · 옛 연습과 고민이 같아요");for(const m of c.map)if(!PRAC.some(p=>p.k===m))bad.add(c.id+" · 없는 연습 "+m);for(const x of [c.sc[0],...c.do.filter(x=>x[0]==="b").map(x=>"a:"+x[2])])if(A&&/^a:/.test(x)&&!A.includes(x.slice(2)))bad.add(c.id+" · 없는 동작 "+x)}
              for(const k in CFX){const o=uPrac(k);if(!o)bad.add("고친 설명 · 없는 연습 "+k);else for(const x of o.L||[])if(x.a&&A&&!A.includes(x.a.slice(2).split("|")[0].replace("!","")))bad.add(k+" · 없는 동작 "+x.a)}
              const L=new Set(Object.values(CRC).flat());if(L.size!==38)bad.add("고민 목록에 없는 핵심 훈련이 있어요 "+L.size);const G=CRG.flatMap(g=>g[2]);if(G.length!==38||new Set(G).size!==38)bad.add("네 갈래에 빠지거나 겹친 것이 있어요");
              const wide=n=>{if(d.documentElement.scrollWidth>innerWidth+1)bad.add(n+" · 가로 넘침");if(/undefined|NaN|null|\[object/.test((d.querySelector("#dp")||d.querySelector(".screen.on")).innerText))bad.add(n+" · 이상한 글")};
              show("s-practice");UPG="my";UPC=UPS="";nwPrac();wide("고민");if(!$("cr-go"))bad.add("핵심 훈련 단추가 없어요");else $("cr-go").click();await z(50);let n=0;for(const g of CRG){d.querySelector(`#u-pr [data-c="${g[0]}"]`).click();const m=d.querySelector("#u-pr .tb-m");if(m)m.click();n+=d.querySelectorAll("#u-pr [data-u]").length;wide("목록 "+g[1])}if(n!==38)bad.add("목록에 38개가 다 안 보여요 "+n);
              S.crT={k:"tr_07",d:"2026-01-01"};nwPrac();if(!d.querySelector(".cr-t"))bad.add("지난번에 정한 일을 안 물어요");appBack();if(UPG!=="my")bad.add("뒤로 가기가 틀려요");
              for(const [c] of Object.entries(CRC)){const g=LGR.find(g=>g[3].includes(c));UPG="my";UPC=g[0];UPS=c;UPN=99;nwPrac();const K=[...d.querySelectorAll("#u-pr [data-u]")].map(b=>b.dataset.u);for(const i of CRC[c])if(!K.includes(CR[i-1].k))bad.add("고민 "+c+" · 핵심 훈련 "+i+" 없음");const N=PRAC.filter(p=>uCt(p)===c&&(typeof DUPM==="undefined"||!DUPM[p.k])).length;if(K.filter(k=>PRAC.some(p=>p.k===k)).length!==N)bad.add("고민 "+c+" · 옛 연습이 사라졌어요");wide("고민 "+c)}UPG=UPC=UPS="";UPN=5;nwPrac();
              d.querySelector("#u-pr .u-go").click();await z(80);if(d.querySelectorAll("#dp .cr-m button").length!==3)bad.add("시작할 때 컨디션을 안 물어요");wide("컨디션");d.querySelectorAll("#dp .cr-m button")[0].click();await z(500);if(!d.querySelector("#dp .nw-go2")||!d.querySelector("#dp .cr-st"))bad.add("시작 화면에 멈출 때가 없어요");DP.fb=null;dpClose();
              const len=m=>uPlan(crObj("tr_08",m)).length;if(!(len(2)<len(1)))bad.add("컨디션이 달라도 순서가 같아요");
              const V=crUp;if(V({t:"w",v:3},{t:"w",v:1})!==1||V({t:"w",v:1},{t:"w",v:3})!==-1||V({t:"a",v:9},{t:"a",v:9})!==0||V({t:"e",v:1},{t:"e",v:3})!==1||V({t:"g",v:0},{t:"g",v:.6})!==1||V({t:"m"},{t:"m"})!==0)bad.add("처음과 지금 견주기가 틀려요");
              if(typeof crToday==="function"){/* 60.0 · 매일 연습 속 핵심 훈련 */NWU=null;NW_K=null;S.cr={};const P=(n,w)=>{S.nw={w:w||"iv",n,d:"",al:"no",h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};return nwPlan().length};P(0);if(S.nw.cd)bad.add("첫날부터 핵심 훈련이 나와요");for(const w of ["pt","iv","nw","cl","ph","gr",""]){S.cr={};const G=new Set();for(let n=1;n<39;n++){P(n,w);const k=crDayK();if(crDayK()!==k)bad.add("같은 날 핵심 훈련이 바뀌어요");G.add(k);S.cr[k]={n:1,d:"2026-01-"+String(n).padStart(2,"0"),ok:1}}if(G.size!==38||CR.length!==38)bad.add((w||"상황 없음")+" · 서른여덟 날에 38개를 다 못 해요 "+G.size);P(39,w);if(!S.cr[crDayK()])bad.add("다 한 뒤에 다시 돌아가지 않아요")}
               let q=0;for(let i=0;i<6;i++){const c=crAmt(i)[1];if(c<q)bad.add("연습량이 줄어요 "+i);q=c}S.nw.fe=[{d:"2026-01-01",v:0}];S.nw.w="iv";S.cr={};S.nw.cd=null;if(CRI[crDayK()].c!=="b")bad.add("어려웠던 다음 날 몸 훈련이 안 나와요");
               const V=SVG().slice(1);if(SVG()[0][2]!==SVEX||SVEX.length!==40)bad.add("녹음실에 목소리 예시가 없어요");if(V[0][2].length+V[1][2].length!==38||new Set([...V[0][2],...V[1][2]]).size!==38)bad.add("녹음실에 멘트 38개가 없어요");if(CR.some(c=>c.line[0].length>46))bad.add("멘트가 너무 길어요");S.cr={};S.nw={w:"iv",n:9,d:"",al:"no",h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}}}
              const m=crMask("김하늘님은 010-1234-5678, a@b.com, 1990년 1월 2일, 제주대학교에 다녀요. 선생님");if(/하늘|010|@|1990|제주대/.test(m)||!/선생님/.test(m))bad.add("이름 지우기가 틀려요 "+m);const I=crIn("00:29 강사: 결론부터 말하고 이유를 붙여 볼게요.\n00:40 수강생: 거절을 못 하겠어요. 부탁이 어려워요.\n00:50 강사: 우울해서 병원에 다니고 거절을 못 해요.");if(I.L.length!==1||I.L[0].id!=="TRAINING-011"||I.L[0].at!=="00:29"||I.skip!==1)bad.add("녹취록 읽기가 틀려요 "+JSON.stringify(I));
              openCoach();await z(200);if(!$("cr-dgo"))bad.add("수업 자료 단추가 없어요");else{$("cr-dgo").click();await z(60);wide("수업 자료");for(const c of CR){CDT=c.k;crDir("one");wide("수업 자료 "+c.n);if(d.querySelectorAll("#cr-dir .cd-r").length<11)bad.add("수업 자료 "+c.n+" · 빠진 칸")}appBack();await z(40);appBack();await z(40);if(!d.querySelector("#cc-home").offsetParent)bad.add("수업 자료에서 뒤로 가기가 안 돼요")}
              return [...bad]}"""): err(f"핵심 훈련 {W}", x)
            for x in er[:3]: err(f"핵심 훈련 {W}", "자바스크립트 오류 " + x)
            print(f"  핵심 훈련 {W}폭 점검 끝"); pg.close()
        # 헷갈리는 소리(v58.0): 그림 34장, 두 말의 차이, 문장, 날마다 늘어나는 양, 판정 세 가지, 두 가지 폰 크기에서 넘침 없음
        for W, H in ((390, 780), (320, 640)) if "\nSND=[" in HTML else ():
            pg = b.new_page(locale="ko-KR",viewport={"width": W, "height": H}); er = []; pg.on("pageerror", lambda x: er.append(str(x)[:120]))
            pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
            pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            for x in pg.evaluate(r"""async()=>{const bad=new Set(),z=t=>new Promise(r=>setTimeout(r,t||0)),d=document;S.name="하늘";S.track="A";S.asrNo=today();S.onboarded=true;S.nw={w:"nw",n:9,d:"",al:"no",h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.snd={};
              const used=new Set();for(const o of SND){if(!B3.acts().includes(o.sc[0].slice(2)))bad.add(o.k+" · 없는 동작");for(const p of o.P){for(const w of [p[0],p[1]]){used.add(w);if(!SNW.includes(w)||!SNT[SNK[w]])bad.add(w+" · 그림이나 도움말이 없어요")}if(p[0]===p[1]||SNK[p[0]]===SNK[p[1]]||![0,1].includes(p[3]))bad.add(o.k+" · 두 말의 차이가 없어요 "+p)}if(!/요\.$/.test(o.q))bad.add(o.k+" · 문장 끝");}
              if(used.size!==SNW.length)bad.add("안 쓰는 그림이 있어요");if(snQ("풀")!=="저는 풀을 봐요."||snQ("차")!=="저는 차를 봐요.")bad.add("을, 를이 틀려요");
              for(const u of [...SNW.map(snI),...SND.map(o=>"p3/"+o.k+".webp")]){const m=new Image();m.src=u;await m.decode().catch(()=>bad.add("그림 파일이 없어요 "+u))}
              const say=o=>uPlan(o).length,o=SNX.sn_b,c=[0,1,2,3].map(n=>{S.snd={sn_b:{n}};return say(o)});if(!(c[0]<c[1]&&c[1]<=c[2]&&c[2]<c[3]))bad.add("날마다 늘지 않아요 "+c);
              const F=(m,s)=>({TK:{fit:{s:0,alt:[-m]}},A:{s:s||Array(7).fill(1)}});if(snCmp(F(5),"풀").k!==1||snCmp(F(-5),"풀").k!==-1||snCmp(F(0),"풀").k!==0||snCmp(F(5,[1,1,1,0,0,0,0]),"풀").k!=="cut"||snCmp({TK:{},A:null},"풀")!==null)bad.add("소리 판정이 틀려요");
              const fit=n=>{const m=d.querySelector("#dp .dp-m"),o=m.scrollHeight-m.clientHeight;if(o>8)bad.add(n+" · 세로 넘침 "+o);if([...m.querySelectorAll("*")].some(x=>!x.closest(".g3")&&x.getBoundingClientRect().right>innerWidth+1))bad.add(n+" · 가로 넘침");if(/undefined|NaN|null/.test(m.innerText))bad.add(n+" · 이상한 글");if(m.querySelectorAll(".u-ty").length>1)bad.add(n+" · 표시가 두 개예요")};
              show("s-practice");snOpen(1);await z(60);if(d.querySelectorAll("#u-pr [data-sn]").length!==8)bad.add("여덟 칸이 아니에요");if(d.documentElement.scrollWidth>innerWidth+1)bad.add("목록 · 가로 넘침");appBack();await z(60);if(UPS!=="pron"||!$("u-snl"))bad.add("뒤로 가면 발음으로 안 가요");$("u-snl").click();await z(60);d.querySelector("[data-sn=sn_n]").click();await z(120);fit("시작");DP.fb=null;dpClose();
              const st=d.createElement("style");st.textContent="*{animation:none!important;transition:none!important}";d.head.append(st);dpMicOn=async()=>true;AS.st=2;let v=1;dpWait=()=>new Promise((r,x)=>setTimeout(()=>r(),0));let stop=0;
              for(const o of SND){o.T={hit:0,fix:0,all:0};dpOpen(null);d.querySelector("#dp .nw-b").style.display="";for(const p of o.P){for(const m of [9,-9,0]){dpHear=async()=>({db:-20,nf:-70,hf:-18,A:{s:Array(8).fill(1),ok:8,n:8,pass:true},TK:{fit:{s:0,alt:[-m]}}});let k=0;const w0=dpWait;dpWait=()=>{dpFit();fit(o.k+" "+p[0]+" "+m);return new Promise(r=>setTimeout(r,0))};const pn=performance.now.bind(performance);let q=0;performance.now=()=>pn()+(q+=300);const r=await snSay(++DP.k,o,p,m>0?0:1);performance.now=pn;dpWait=w0;if((m>0)!==!!r.ok)bad.add(o.k+" "+p[0]+" · 결과가 틀려요 "+m)}
                {const w0=dpWait;dpWait=()=>{dpFit();fit(o.k+" 누르기");return new Promise(r=>setTimeout(r,0))};const tk=++DP.k,iv=setInterval(()=>{const b=[...d.querySelectorAll("#dp .sn-g button:not(:disabled)")];if(b.length)b[0].click()},20);await snTap(tk,o,p);clearInterval(iv);dpWait=w0}}dpClose()}
              return [...bad]}"""): err(f"헷갈리는 소리 {W}", x)
            for x in er[:3]: err(f"헷갈리는 소리 {W}", "자바스크립트 오류 " + x)
            print(f"  헷갈리는 소리 {W}폭 점검 끝"); pg.close()
        # 디렉터 모드와 바로 답 보기(v56.0): 새 모양 · 뒤로 가기 · 넘침 · 이모지 · 저장 이름, 자주 묻는 질문 30개가 누르면 바로 답
        for W, H in ((390, 780), (320, 640)) if "function lQA(" in HTML else ():
            pg = b.new_page(locale="ko-KR",viewport={"width": W, "height": H}); er = []; pg.on("pageerror", lambda x: er.append(str(x)[:120]))
            pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){}")
            pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
            for x in pg.evaluate(r"""async()=>{const bad=new Set(),z=t=>new Promise(r=>setTimeout(r,t||0)),d=document,X=/\p{Extended_Pictographic}|[①-⑳]/u,on=()=>d.querySelector(".screen.on").id;S.name="하늘";S.track="A";S.asrNo=today();S.onboarded=true;S.nw={w:"nw",n:9,d:"",al:"no",h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};
              const look=n=>{const R=d.querySelector("#dp")||d.querySelector(".screen.on");if(d.documentElement.scrollWidth>innerWidth+1)bad.add(n+" · 가로 넘침");if(/undefined|NaN|null|님 님/.test(R.innerText))bad.add(n+" · 이상한 글");for(const b of R.querySelectorAll("button,h3,.cc-b,.cc-sec"))if(b.offsetParent&&X.test(b.textContent.replace(/✓/g,"")))bad.add(n+" · 이모지 "+b.textContent.slice(0,20));for(const m of R.querySelectorAll("img"))if(m.complete&&!m.naturalWidth&&m.offsetParent)bad.add(n+" · 그림 없음 "+m.getAttribute("src"))};
              openCoach();await z(150);if(on()!=="s-dir")bad.add("디렉터 화면이 안 열려요 "+on());if(d.querySelectorAll("#cc-home [data-g]").length!==4)bad.add("디렉터 첫 화면 칸이 넷이 아니에요");look("디렉터 홈");
              for(const g of ["list","core","card","cur"]){d.querySelector(`#cc-home [data-g="${g}"]`).click();await z(250);look("디렉터 "+g);if(d.querySelector("#cc-home").offsetParent)bad.add("디렉터 "+g+" · 첫 화면이 안 비켜요");if(g==="cur"){$("cc-nm").value="하늘님";$("cc-nx").click();for(const i of [0,4])d.querySelectorAll("#cc [data-m=prob] .cc-chip")[i].click();look("디렉터 고민");$("cc-nx").click();look("디렉터 메모");$("cc-nx").click();await z(200);look("디렉터 결과");if(!/맞춤 커리큘럼/.test($("s-dir").innerText))bad.add("디렉터 · 커리큘럼이 안 나와요");const c=$("s-dir").querySelector("[data-pr],[data-prac]");d.querySelectorAll("#cc-st button")[4].click();look("디렉터 기록")}appBack();await z(60);if(!d.querySelector("#cc-home").offsetParent)bad.add("디렉터 "+g+" · 뒤로 가기가 안 돼요")}
              appBack();await z(60);if(on()!=="s-growth")bad.add("디렉터 → 설정으로 못 돌아가요 "+on());
              for(const f of FAQ)for(const i of f[1]){d.querySelector('#tabs [data-tab="s-lib"]').click();{const q=d.querySelector('#s-lib [data-g="#faq0"]');if(q)q.click()}d.querySelector(`#s-lib [data-c="#faq${FAQ.indexOf(f)}"]`).click();const b=d.querySelector(`#lib-body [data-u="${i}"]`);if(!b){bad.add("질문이 없어요 "+i);continue}b.click();await z(90);const e=d.querySelector("#dp .lb-e");if(!e||!e.offsetParent){bad.add("답이 바로 안 나와요 "+i);continue}const t=e.innerText;if(!/답/.test(t)||!/까닭/.test(t)||!/방법/.test(t))bad.add("답 "+i+" · 빠진 칸");look("답 "+i);const m=d.querySelector("#dp .dp-m"),o=m.scrollHeight-m.clientHeight;if(o>8)bad.add("답 "+i+" · 세로 넘침 "+o);if(i===f[1][0]){const h=e.querySelector("h2").textContent;$("lb-n").click();await z(60);if(d.querySelector("#dp .lb-e h2").textContent===h)bad.add("다음 질문이 안 넘어가요");$("lb-m").click();await z(60);if(d.querySelectorAll("#dp .lb-k").length<4)bad.add("자세히 읽기가 안 열려요 "+i)}DP.fb=null;dpClose()}
              /* 57.0 · 주제별 질문, 찾기, 연습의 '까닭은 도서관에서'도 바로 답 · 본 질문 표시 · 하루 세 개만 떠올리기로 */
              const now=n=>{const e=d.querySelector("#dp .lb-e");if(!e||!e.offsetParent||d.querySelector("#dp .lb-q"))bad.add("답이 바로 안 나와요 "+n);else look(n);const h=e&&e.querySelector("h2").textContent;return h},home=()=>{DP.fb=null;if(DP.el)dpClose();d.querySelector('#tabs [data-tab="s-lib"]').click()};
              S.libRead=[];S.libMem={};S.libNew=null;let q=0;for(const g of [...LGR,HMG]){home();if(g===HMG)d.querySelector('#s-lib [data-g="hb"]').click();else{d.querySelector('#s-lib [data-g="#sub"]').click();d.querySelector(`#lib-body [data-g="${g[0]}"]`).click()}const C=[...d.querySelectorAll("#lib-body [data-c]")].map(x=>x.dataset.c);for(const c of C){const t=d.querySelector(`#lib-body [data-c="${c}"]`);if(t)t.click();const R=[...d.querySelectorAll("#lib-body [data-u]")],w=R[0],nx=R[1];if(!w){bad.add("질문이 없어요 "+c);continue}const u=w.dataset.u,n2=nx&&lAsk(+nx.dataset.u);w.click();q++;await z(60);now("주제 "+c);if(n2){$("lb-n").click();await z(60);if(now("주제 다음 "+c)!==n2)bad.add("다음 질문이 목록 순서와 달라요 "+c)}appBack();await z(60);if(DP.el)bad.add("뒤로 가기로 안 닫혀요 "+c);const b=d.querySelector(`#lib-body [data-u="${u}"]`);if(!b||!/봤어요/.test(b.textContent))bad.add("본 질문 표시가 없어요 "+c)}}
              if(Object.keys(S.libMem).length!==3)bad.add("하루에 떠올리기로 넘어가는 수가 셋이 아니에요 "+Object.keys(S.libMem).length);S.offset=(S.offset||0)+1;if(lDue().length!==3)bad.add("본 질문을 다음 날 다시 안 물어봐요 "+lDue().length);S.offset--;
              for(const w of ["긴장","면접","발음"]){home();const p=$("lib-q");p.focus();p.value=w;p.dispatchEvent(new Event("input"));const r=d.querySelector("#lib-body [data-u]");if(!r){bad.add("찾기 결과가 없어요 "+w);continue}r.click();await z(60);now("찾기 "+w)}
              {DP.fb=null;if(DP.el)dpClose();show("s-practice");const o=PRAC.map(p=>uPrac(p.k)).find(x=>uHasLv(x)&&LREV[x.k]!==undefined);uGo(o);await z(100);$("u-kn").click();await z(80);now("연습에서 까닭");appBack();await z(60);if(on()!=="s-practice")bad.add("까닭을 보고 연습실로 못 돌아와요 "+on())}
              home();const T0=d.querySelector("#u-lib .u-go");if(!T0)bad.add("오늘의 질문이 없어요");else{T0.click();await z(120);if(!d.querySelector("#dp .lb-q"))bad.add("오늘의 질문은 놀이로 시작해야 해요")}DP.fb=null;if(DP.el)dpClose();if(q<12)bad.add("주제 갈래를 다 못 봤어요 "+q);
              return [...bad]}"""): err(f"디렉터·바로 답 {W}", x)
            for x in er[:3]: err(f"디렉터·바로 답 {W}", "자바스크립트 오류 " + x)
            print(f"  디렉터 모드와 바로 답 {W}폭 점검 끝"); pg.close()
        # 앱을 열자마자 탭을 바꿔도 그림이 비지 않아요(v57.0)
        if "function lNext(" in HTML:
            pg = b.new_page(locale="ko-KR",viewport={"width": 390, "height": 780}); pg.goto("file://" + os.path.join(ROOT, PAGE))
            pg.evaluate("()=>{S.name='하늘';S.track='A';S.onboarded=true;S.asrNo=today();S.nw={w:'nw',n:9,d:'',al:'no',h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};save()}")
            for t in ("s-lib", "s-practice", "s-growth", "s-home"):
                for w in (0, 300):
                    pg.reload(); pg.wait_for_timeout(w); pg.evaluate("t=>document.querySelector(`#tabs [data-tab=\"${t}\"]`).click()", t); pg.wait_for_timeout(1800)
                    if pg.evaluate("B3.ok&&!document.querySelector('.screen.on .g3 canvas')"): err("그림", f"{t} · 빨리 누르면 그림이 비어요 ({w}ms)")
            pg.close(); print("  빨리 탭 바꾸기 점검 끝")
        # 옛 모양이 남지 않았는지(v55.0): 모든 단추를 눌러 옛 화면 · 이모지 단추 · 옛 말투가 나오면 멈춰요
        pg = b.new_page(locale="ko-KR",viewport={"width": 390, "height": 780}); er = []; pg.on("pageerror", lambda x: er.append(str(x)[:120]))
        pg.add_init_script("try{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{}}catch(_){};window.open=()=>({});")
        pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(600)
        r = pg.evaluate(r"""async()=>{const bad=new Set(),z=t=>new Promise(r=>setTimeout(r,t)),d=document,e=/[요다까죠][.!?”’"']*$/,ok=t=>e.test(t)||/요\.? ?(\(|예\)|·|“|"|')|[요다]\. /.test(t),X=/\p{Extended_Pictographic}/u;
          const O=[...PRAC.map(p=>uPrac(p.k)),...EMO,...GRD,...UWK,...PL.map(p=>uPlay(p.id)),...[0,1,2,3].map(uTr)];for(const o of O){const T=[o.w&&o.w[0],o.w&&o.w[2],...(o.L||[]).map(x=>x.x)];for(const t of T)if(t&&!ok(t))bad.add("옛 말투 · "+(o.n||o.t)+" · "+t)}
          for(const K in LCH){const L=LCH[K];for(const t of [lAns(+K),...L[0],...L[1],L[2]])if(!ok(t)&&!/ · /.test(t))bad.add("옛 말투 · 도서관 "+K+" · "+t)}
          dpOpen(null);for(const K in LCH){lDeep(+K,"s-lib");const D=d.querySelector("#dp .lb-d"),t=D.innerText,m=t.match(/undefined|NaN|null|서원|연구(?!개)|실험|SAY|[①-⑳■▶●◆#]|\(\d+(분|초)\)|장면/);if(m)bad.add("자세히 읽기 "+K+" · 옛 글 "+m[0]);if(D.querySelectorAll(".lb-k").length<4)bad.add("자세히 읽기 "+K+" · 칸이 적어요");const q=[...D.querySelectorAll(".lb-k p")].map(p=>p.lastChild.textContent).find(t=>!ok(t));if(q)bad.add("자세히 읽기 "+K+" · 옛 말투 "+q)}
          for(const c in UORD)for(const k of UORD[c].split(" ")){const p=PRAC.find(x=>x.k===k);if(!p)bad.add("없는 고민 "+k);else if(uCt(p)!==c)bad.add("고민 갈래가 어긋나요 "+k+" "+uCt(p)+"≠"+c)}
          const reset=()=>{try{DP.fb=null;dpClose()}catch(_){}try{closeSheet()}catch(_){}S.name="하늘";S.track="A";S.asrNo=today();S.onboarded=true;S.nw={w:"nw",n:9,d:"",al:"no",sy:0,h:[[],[],[],[]],rl:[],pl:{c:{},b:{},star:9}};S.sessions=[1,2].map(i=>({date:addDays(today(),-i)}));S.lvP={decline:3};S.pTry={};S.gvl=[];S.libMem={}};
          const root=()=>d.querySelector("#dp")||d.querySelector("#ov.on")||d.querySelector(".screen.on"),SK=/지워|지우기|상담 신청|후기|디렉터|목소리 남기|내려받|추가|^\+|다음 →|← 이전|수강 코드|아침|점심|밤 9시/,B=()=>{const R=root(),s={};return [...R.querySelectorAll("button")].filter(b=>b.offsetParent&&!b.disabled&&!SK.test(b.textContent)&&!b.closest(".gp-m")&&getComputedStyle(b).visibility!=="hidden").filter(b=>{const k=b.dataset.u!==undefined?"u":b.dataset.i!==undefined?"i":b.dataset.em!==undefined?"em":b.dataset.pl!==undefined?"pl":b.dataset.k!==undefined?"k":0;if(!k)return 1;s[k]=(s[k]||0)+1;return s[k]<3})};
          /* 연습하는 화면마다 위에 무엇으로 하는지 표시가 하나씩 있는지 */
          const pill=async(nm,f)=>{reset();try{f()}catch(x){bad.add(nm+" 열리지 않아요 "+x.message);return}await z(420);const D=d.querySelector("#dp");if(!D)return bad.add(nm+" 화면이 없어요");const k=D.querySelectorAll(".u-ty").length,t=D.querySelector(".dp-tag");if(k!==1)bad.add("표시가 "+k+"개예요 · "+nm);if(!t||!t.offsetParent||/^\d번째$/.test(t.textContent))bad.add("연습 이름이 안 보여요 · "+nm);const m=D.querySelector(".dp-m");if(m.scrollHeight-m.clientHeight>8)bad.add("세로 넘침 · "+nm)};
          const st=o=>()=>{const t=dpOpen(null),P=uPlan(o);void P[0].run(t).catch(()=>0)};for(const p of PL)await pill("놀이 "+p.n,st(uPlay(p.id)));for(const k of [0,1,2,3])await pill("훈련 "+(k+1),()=>{dpOpen(null);const L=nwTrain(k);void (Array.isArray(L)?L[1]:L).run(DP.k).catch(()=>0)});for(const k of ["relax","angry","decline","mono1","tag"])await pill("연습 "+k,st(uPrac(k)));await pill("감정",st(EMO[0]));await pill("지키기",st(GRD[0]));if(UWK.length)await pill("새 연습",st(UWK[0]));
          /* 수강 코드로 들어와도 새 첫 화면 */
          reset();S.name="";S.track="";show("s-welcome");$("b-code").click();$("in-name").value="하늘";$("in-code").value=ACCESS_CODES[0];$("b-login").click();await z(300);if(!d.querySelector("#s-home.on"))bad.add("수강 코드로 들어오면 옛 화면이 나와요 "+d.querySelector(".screen.on").id);S.code="";
          const seen=new Set();let n=0;const look=P=>{const on=d.querySelector(".screen.on"),R=root(),at=P.join(" → ");if(on.id==="s-run"||LIBV.open>=0)bad.add("옛 화면 · "+at);if(d.querySelector("#ov.on")&&[...d.querySelectorAll("#ov-body h2,#ov-body button")].some(b=>X.test(b.textContent)&&!/^▶/.test(b.textContent)))bad.add("이모지 단추 · "+at);if([...d.querySelectorAll("#dp .nw-gd button:not(.pl-ch button)")].some(b=>X.test(b.textContent)))bad.add("이모지 고르기 · "+at);for(const m of R.querySelectorAll("img"))if(m.complete&&!m.naturalWidth&&m.offsetParent)bad.add("그림이 없어요 · "+at+" "+m.getAttribute("src"));if(/무엇이 좋아질까요|왜 할까요/.test(R.innerText))bad.add("옛 시작 화면 · "+at);if(d.documentElement.scrollWidth>innerWidth+1)bad.add("가로 넘침 · "+at)};
          const walk=async(t,P,D)=>{reset();d.querySelector(`#tabs [data-tab="${t}"]`).click();if(t==="s-home")renderHome();await z(20);for(const i of P.map(x=>x[0])){const b=B()[i];if(!b)return;b.click();await z(P.length>1?130:60)}await z(120);look([t,...P.map(x=>x[1])]);n++;if(P.length>=D||n>420)return;const L=B(),key=(root().querySelector("h2,h3")||{}).textContent+"|"+L.map(b=>b.textContent.slice(0,8)).join();if(seen.has(key))return;seen.add(key);for(let i=0;i<L.length;i++)await walk(t,[...P,[i,L[i]&&L[i].textContent.trim().slice(0,14)]],D)};
          for(const t of ["s-home","s-lib","s-practice","s-growth"])await walk(t,[],t==="s-practice"||t==="s-lib"?4:3);reset();return [n,[...bad]]}""")
        for x in r[1][:30]: err("옛 모양", x)
        for x in er[:3]: err("옛 모양", "자바스크립트 오류 " + x)
        print(f"  화면 {r[0]}곳을 눌러 옛 모양 점검 끝"); pg.close()
    # 움직임이 끊기지 않는지(v51.0): 모든 동작을 18초씩 돌려 손 · 팔꿈치 · 발 · 머리가 갑자기 튀면 멈춰요
    if LEARN and "SDV(" in HTML and (not only or SH[1] > 1):
        g = p.chromium.launch(**kw, args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); pg = g.new_page(viewport={"width": 390, "height": 780})
        pg.goto("file://" + os.path.join(ROOT, PAGE)); pg.wait_for_timeout(3000)
        r = pg.evaluate(r'''async([sh,of])=>{const w=WebGL2RenderingContext.prototype;w.drawElements=w.drawArrays=()=>{};B3.fix=1;const bad=[];let n=0;const h=document.createElement("div");h.style.cssText="width:350px;height:300px;position:fixed;top:0;left:0;z-index:99999";document.body.append(h);window.requestAnimationFrame=()=>1;const D=/^s(iv|pt|ph|so|mt|cl|gd|line|out|help|wk|fol|arm|qua|cf|ct|ho|el|dn|cs)$/;
          const A=[...B3.acts().map(a=>"a:"+a+(D.test(a)?"!":"")),"talk","why","end","cheer","hello"];for(let q=0;q<A.length;q++){if(q%of!==sh)continue;const k=A[q];B3.mount(h,{sc:k,j:0,w:3,cast:[3,7,11,8,5],n:5});let t=performance.now(),Q=[],mx=0,who="";
            for(let i=0;i<1080;i++){t+=1000/60;B3.redraw(t);const G=B3.dbg();if(!G||!G.length){if(!i)who="빈 화면";continue}G.slice(0,2).forEach((p,m)=>{const L=p.L,P=[[6,7,8],[18,19,20],[3,4,5],[15,16,17],[30,31,32],[42,43,44]].map(x=>x.map(y=>L[y]));P.push(p.hea?[p.hea[12],p.hea[13],p.hea[14]]:[0,0,0]);const z=Q[m]||(Q[m]={});if(P.flat().some(v=>!isFinite(v)))who="숫자 오류";if(z.p&&i>10){const V=P.map((a,j)=>a.map((x,c)=>(x-z.p[j][c])*60));if(z.v)V.forEach((a,j)=>{const d=Math.hypot(...a.map((x,c)=>x-z.v[j][c]))*60;if(d>mx){mx=d}});z.v=V}z.p=P})}
            n++;if(mx>230)bad.push(k+" 움직임이 튀어요 "+mx.toFixed(0));if(who)bad.push(k+" "+who);if(mx<.002)bad.push(k+" 움직이지 않아요")}
          return [n,bad]}''', SH) if pg.evaluate("typeof B3!=='undefined'&&!!B3.acts&&!!B3.redraw&&!!B3.dbg") else [0, ["3D가 켜지지 않았어요"]]
        for x in r[1][:20]: err("움직임", x)
        print(f"  움직임 {r[0]}가지 부드러움 점검 끝"); g.close()
    if os.environ.get('LIBONLY'): FLOWS.clear()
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

# 고객이 쓰는 길(61.0), 고민 풀기와 실전 대화(62.0) · 따로 만든 검사도 함께 돌려요
if (PAGE == "new.html" or os.path.exists(os.path.join(ROOT, "new.html")) and _rd("new.html") == _rd("index.html")) and not [a for a in sys.argv[1:] if not a.startswith("--")] and "--static" not in sys.argv:
    import subprocess
    SI, SN = next(([int(x) for x in a[8:].split("/")] for a in sys.argv[1:] if a.startswith("--shard=")), [0, 1])
    J = [["tools/solve_check.py", f"{SI}/{SN}", *(["360", "640"] if SI % 2 else ["320", "568"])], ["tools/focus_check.py", f"{SI}/{SN}"], ["tools/act_check.py", f"{SI}/{SN}"]] + ([["tools/op_check.py"], ["tools/go_check.py"]] if SI == 2 % SN else []) + ([["tools/home_check.py"], ["tools/share_check.py"]] if SI == 4 % SN else []) + ([["tools/step_check.py"]] if SI == 5 % SN else []) + ([["tools/time_check.py"]] if SI == 6 % SN else []) + ([["tools/mic_check.py"]] if SI == 3 % SN else []) + ([["tools/cust_check.py"]] if SI == SN - 1 else []) + ([["tools/dx_check.py"]] if SI == 1 % SN else []) + ([["tools/loop_check.py"]] if SI == SN - 1 else []) + ([["tools/why_check.py"]] if SI == 3 % SN else []) + ([["tools/text_check.py", f"{SI}/5"]] if SI < 5 else []) + ([["tools/ear_check.py"]] if SI == 6 % SN else []) + ([["tools/core_check.py"], ["tools/fit_check.py"], ["tools/code_check.py"], ["tools/old_check.py"]] if SI == 0 else [])
    if os.environ.get("NOEXTRA"): J = []  # 손으로 나눠 돌릴 때
    for c in J:  # 모든 검사가 같은 앱을 봐요 · 시험 주소가 다르면 시험 주소를 (76.0)
        r = subprocess.run([sys.executable, *c], cwd=ROOT, capture_output=True, text=True, env={**os.environ, "PAGE": PAGE}); print(r.stdout[-6000:])
        if r.returncode:
            L = [x for x in r.stdout.split("\n") if x.startswith("✗")] or [r.stderr[-400:]]
            for x in L[:6]: err(c[0].split("/")[-1], x[:300])
print("\n===== 검수 결과 =====")
if ERR:
    for e in ERR: print("✗", e)
    print(f"\n오류 {len(ERR)}건 — 배포를 멈춰요. 고친 뒤 다시 검수하세요.")
    sys.exit(1)
print("✓ 오류 0건 — 배포해도 좋아요.")
