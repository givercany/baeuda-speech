"""고민별 안내 페이지(발표 불안, 대화와 관계, 아이 발표)를 만드는 도구. build_home.py 끝에서 자동으로 불립니다.
면접 안내(build_interview.py)와 같은 틀을 씁니다. 질문과 대답 문장은 source/home-canvas/topics.js 에서 가져옵니다.
후기는 홈페이지에 있는 실제 후기 원문만 씁니다. 새 후기나 숫자를 지어내지 않습니다."""
import os
import seo
import inquiry
from build_lecture import FORM
from build_talk import page, topics, CSS as TCSS
from build_interview import CSS as ICSS
ROOT = seo.ROOT
STAR = '★★★★★'
G = {
 'w': dict(slug='presentation', nav='발표 불안', video='guide-w', kick='제주 발표 불안 · 스피치 수업', h1='떨려도,<br><span style="color:#A94B27">첫 문장은 나오게</span>',
  hook='"준비는 다 했는데,<br>앞에만 서면 머리가 하얘져요."', lead='떨리는 것은 잘못이 아닙니다.<br>몸이 "중요한 순간"이라고 알리는 신호입니다.', first=('w2', '발표 첫 10초 해 보기'),
  title='제주 발표 불안 극복 | 발표 떨림·보고·회의 스피치 1:1 수업 (배우다스피치)',
  desc='발표만 하면 목소리가 떨리고 머리가 하얘지나요? 막히는 순간별 첫마디와 떨릴 때 바로 하는 2분 방법을 보고 직접 말해 보세요. 제주시 1:1 발표 수업, 배우다스피치.',
  stuckh='어떤 순간에<br>떨리나요?', stuck=[('첫 문장이 안 나와요', 'w2'), ('말하다가 머리가 하얘져요', 'w4'), ('갑자기 의견을 물으면 멈춰요', 'w1'), ('보고가 자꾸 길어져요', 'w3')], hear='직접 말해 보기',
  dayh='발표까지<br>얼마나 남았나요?', dayk='남은 날짜별 연습 순서', days=[
   ('오늘이에요', '새로 외우지 않습니다. 첫 문장 하나만 챙깁니다.', [('몸', '발바닥으로 바닥을 누르고, 4초 들이쉬고 6초 내쉬기를 세 번 합니다.'), ('마음', '맨 뒷사람 한 명에게만 말한다고 생각합니다.'), ('말', '첫 문장을 소리 내어 세 번 말합니다. 막히면 "잠시 정리하고 말씀드리겠습니다"를 씁니다.')], 'w4', '막혔을 때 쓸 말 연습하기', '발표 직전에 이 세 가지만 다시 보세요.'),
   ('1~2주 남았어요', '대본을 외우지 않고, 큰 덩어리 세 개로 나눕니다.', [('처음 3일', '하고 싶은 말을 한 문장으로 줄입니다. 그 문장이 결론입니다.'), ('그다음', '이유와 예시를 하나씩 붙여 서서 소리 내어 말합니다.'), ('마지막 3일', '일어나서 걸어 나가 인사하는 것부터 끝인사까지 이어서 합니다.')], 'w1', '결론부터 말해 보기', '1:1 레슨 4시간부터 추천합니다. 실제 발표 내용으로 연습합니다.'),
   ('늘 떨려서 바꾸고 싶어요', '작은 자리부터 하나씩 올라갑니다.', [('안정화', '숨과 자세로 떨리는 몸을 가라앉힙니다.'), ('강화', '결론, 이유, 예시 순서로 말하는 힘을 기릅니다.'), ('해방', '사람들 앞에서 실제처럼 발표해 봅니다.')], 'w10', '짧은 자기소개부터 하기', '1:1 레슨 10시간이나 단체 클래스 5주를 추천합니다.')],
  tenh='직장과 발표에서 만나는<br>10가지 상황', lessonh='대본을 외우게 하지 않습니다.<br>떨리는 몸부터 풉니다', cards=[('안정화', '떨리는 몸을 가라앉히는 단계', ['호흡과 자세로 긴장 낮추기', '떨려도 첫 문장 끝까지 말하기']), ('강화', '짧고 또렷하게 말하는 단계', ['결론 → 이유 → 예시 순서로 말하기', '또렷한 목소리와 말끝']), ('해방', '실전에서 나답게 말하는 단계', ['발표를 실제처럼 미리 해 보기', '갑작스러운 질문에 답하기'])],
  revs=[('머리가 하얘지던 제가', '즉석으로 말할 때 실수할까 봐 긴장되고 머리가 하얘졌는데 이제는 두려움이 많이 사라졌어요. 호흡, 몸의 움직임까지 코칭해 주셔서 자연스럽게 말할 여유가 생깁니다.', '단체 클래스 5주 · 최** 님 · 2026.11'), ('첫 시간부터 달라졌어요', '제가 변화된 3가지는 더 명확한 발음, 힘찬 자신감 목소리, 내면의 힘입니다.', '20년 차 직장인 · 숨고 리뷰')],
  qa=[('발표할 때 떨림을 없앨 수 있나요?', '떨림을 완전히 없애는 것을 목표로 하지 않습니다.<br>떨려도 첫 문장을 끝까지 말하고, 다시 숨을 고르는 방법을 연습합니다.'), ('목소리가 떨리는 건 어떻게 하나요?', '말하기 전에 숨을 길게 내쉬고, 첫 문장을 짧게 말합니다.<br>짧은 문장은 숨이 모자라지 않아서 목소리가 덜 흔들립니다.'), ('대본을 보고 읽으면 안 되나요?', '괜찮습니다. 다만 문장 전체보다 핵심 낱말만 적어 두는 것을 권합니다.<br>그래야 듣는 사람의 얼굴을 볼 수 있습니다.'), ('제 발표 자료로 연습할 수 있나요?', '네. 실제로 하실 발표를 가져오시면 그 내용으로 연습합니다.'), ('불안이 아주 심한데 괜찮을까요?', '일상생활이 힘들 만큼 불안하다면 먼저 병원이나 상담 기관의 도움을 받으시길 권합니다.<br>이 수업은 치료가 아니라 말하기 연습입니다.')],
  ask=[('언제 하는 발표인가요?', 'one', ['이번 주', '1~2주 안', '한 달 안', '늘 떨려서']), ('어떤 자리인가요?', 'one', ['회사 발표', '보고·회의', '모임·행사', '학교 발표', '그 밖의 자리']), ('가장 힘든 것', 'many', ['첫 문장', '목소리 떨림', '머리가 하얘짐', '질문 받기', '말이 길어짐'])]),
 't': dict(slug='conversation', nav='대화와 관계', video='guide-t', kick='제주 소통 · 대화 수업', h1='어색한 대화도,<br><span style="color:#A94B27">편하게 이어지게</span>',
  hook='"할 말이 떠오르지 않고,<br>싫은 소리는 더 못하겠어요."', lead='말재주가 없어서가 아닙니다.<br>무엇부터 말할지 순서를 배운 적이 없을 뿐입니다.', first=('t1', '친구에게 직접 대답해 보기'),
  title='제주 대화·소통 스피치 | 어색한 대화, 거절, 사과 말하기 수업 (배우다스피치)',
  desc='처음 만난 사람과 할 말이 없거나, 거절과 서운한 말을 못 하겠나요? 대화 10가지 상황의 대답 예시와 말하는 순서를 보고 직접 연습해 보세요. 제주시 소통 수업, 배우다스피치.',
  stuckh='어떤 대화가<br>어려운가요?', stuck=[('처음 만난 사람과 할 말이 없어요', 't2'), ('싫다는 말을 못 하겠어요', 't4'), ('서운한 말을 꺼내기 어려워요', 't3'), ('화가 나면 말이 세게 나가요', 't10')], hear='상대에게 직접 말해 보기',
  dayh='누구와의 대화가<br>어려운가요?', dayk='관계별 연습 순서', days=[
   ('가족이에요', '가까울수록 설명보다 마음을 먼저 말합니다.', [('몸', '말하기 전에 어깨를 내리고 숨을 한 번 길게 내쉽니다.'), ('마음', '이기려는 말이 아니라, 알게 하려는 말이라고 생각합니다.'), ('말', '"답답했구나"처럼 상대 마음을 한 문장으로 먼저 말합니다.')], 't6', '가족에게 하는 말 연습하기', '오늘 저녁, 첫 문장 하나만 먼저 써 보세요.'),
   ('친구나 동료예요', '고마움, 내 사정, 다른 방법 순서로 말합니다.', [('첫 문장', '"불러 줘서 고마워"처럼 고마운 것부터 말합니다.'), ('가운데', '못 하는 까닭을 한 문장으로 짧게 말합니다.'), ('마지막', '할 수 있는 다른 방법이나 다음 약속을 말합니다.')], 't4', '거절하는 말 연습하기', '변명이 길어지면 상대가 더 묻게 됩니다. 한 문장이면 충분합니다.'),
   ('처음 만난 사람이에요', '재미있는 말보다, 눈앞에 보이는 것을 말합니다.', [('보이는 것', '"여기 자리가 참 좋네요"처럼 함께 보고 있는 것을 말합니다.'), ('내 이야기', '짧게 내 이야기 하나를 합니다.'), ('물어보기', '"어떻게 알고 오셨어요?"처럼 길게 답할 수 있는 질문을 합니다.')], 't2', '첫인사 연습하기', '먼저 물어보면 말할 거리를 혼자 찾지 않아도 됩니다.')],
  tenh='관계에서 만나는<br>10가지 상황', lessonh='말재주를 가르치지 않습니다.<br>주고받는 순서를 연습합니다', cards=[('안정화', '긴장을 풀고 듣는 단계', ['눈을 맞추고 편하게 숨 쉬기', '상대 말을 끝까지 듣기']), ('강화', '마음을 말로 전하는 단계', ['공감하고 부탁하고 거절하기', '짧고 부드럽게 말하기']), ('해방', '실제 관계에서 써 보는 단계', ['대화·관계 역할 연습', '내 상황 그대로 말해 보기'])],
  revs=[('가장 큰 변화는 제가 행복해진 것', '사람들과 대화하는 게 어려워서 문의했는데, 수업을 마치고 제게 가장 큰 변화는 제가 행복해졌다는 거예요.', '김** 님 · 2026.03')],
  qa=[('성격이 내성적인데 배울 수 있나요?', '네. 성격을 바꾸는 수업이 아닙니다.<br>말수가 적어도 쓸 수 있는 짧은 첫마디와 질문을 연습합니다.'), ('대화가 끊기면 어떻게 하나요?', '앞에서 나온 이야기로 돌아가 질문 하나를 합니다.<br>"아까 여행 이야기가 재미있었어요. 어디가 제일 좋았어요?"처럼 말하면 됩니다.'), ('거절하면 사이가 나빠지지 않을까요?', '고마움을 먼저 말하고, 까닭을 짧게, 다른 방법을 붙이면 거절도 부드러워집니다.<br>상대가 어떻게 받아들일지까지 정할 수는 없지만, 내 말은 준비할 수 있습니다.'), ('부부나 가족이 같이 배울 수 있나요?', '상담 때 말씀해 주세요. 상황을 듣고 가능한 방법을 안내해 드립니다.'), ('위협이나 폭력이 있는 관계인데요.', '그럴 때는 말하기 연습보다 안전이 먼저입니다.<br>혼자 풀려고 하지 말고 112나 가까운 상담 기관에 먼저 도움을 청하세요.')],
  ask=[('누구와의 대화인가요?', 'one', ['가족', '부부·연인', '친구', '직장 동료', '처음 만난 사람']), ('가장 어려운 것', 'many', ['할 말이 없음', '거절', '서운한 말', '사과', '화를 다스리기']), ('원하는 수업', 'one', ['1:1 레슨', '단체 클래스', '아직 몰라요'])]),
 'k': dict(slug='kids', nav='아이 발표', video='guide-k', kick='제주 청소년 스피치 · 아이 발표', h1='작아지던 아이가,<br><span style="color:#A94B27">끝까지 말하게</span>',
  hook='"집에서는 말 잘하는데,<br>학교에서는 손을 못 들어요."', lead='아이가 못해서가 아닙니다.<br>모두가 쳐다보면 몸이 먼저 작아집니다.', first=('k2', '아이와 자기소개 해 보기'),
  title='제주 청소년 스피치 | 아이 발표·자기소개·반장 선거 말하기 수업 (배우다스피치)',
  desc='학교에서 발표만 하면 작아지는 아이. 자기소개, 수업 발표, 반장 선거 등 10가지 상황의 말하기 예시를 보고 집에서 아이와 함께 연습해 보세요. 제주시 청소년 스피치, 배우다스피치.',
  stuckh='아이가 어떤 순간에<br>작아지나요?', stuck=[('앞에 나가면 말을 못 해요', 'k2'), ('목소리가 작아져요', 'k8'), ('모르는 것을 못 물어봐요', 'k4'), ('싫다는 말을 못 해요', 'k5')], hear='아이와 함께 해 보기',
  dayh='집에서 이렇게<br>도와주세요', dayk='부모님이 하는 순서', days=[
   ('발표가 내일이에요', '고쳐 주지 않고, 들어 줍니다.', [('몸', '아이와 함께 두 팔을 크게 벌리고 숨을 세 번 내쉽니다.'), ('마음', '"틀려도 괜찮아. 다시 말하면 돼"라고 먼저 말해 줍니다.'), ('말', '첫 문장만 세 번 말해 봅니다. 끝까지 들은 다음 좋았던 점을 하나 말해 줍니다.')], 'k2', '첫 문장 연습하기', '오늘은 새로운 말을 더하지 않습니다.'),
   ('발표를 자꾸 피해요', '듣는 사람을 한 명부터 늘립니다.', [('첫째 주', '부모님 한 명 앞에서 좋아하는 것을 한 문장 말합니다.'), ('둘째 주', '가족 모두 앞에서 까닭까지 두 문장 말합니다.'), ('셋째 주', '방 끝과 끝에 서서, 멀리 있는 가족에게 들리게 말합니다.')], 'k1', '좋아하는 것 말해 보기', '하루 3분이면 충분합니다. 하기 싫은 날은 쉬어도 됩니다.'),
   ('반장 선거에 나가요', '멋진 말보다, 할 일 하나를 분명하게 말합니다.', [('할 일', '"쉬는 시간 다툼을 줄이겠습니다"처럼 하나만 고릅니다.'), ('방법', '어떻게 할지 한 문장으로 말합니다.'), ('해 본 일', '비슷하게 해 본 일을 하나 말합니다.')], 'k10', '선거 말하기 해 보기', '친구들이 바로 떠올릴 수 있는 일이 좋습니다.')],
  tenh='학교와 집에서 만나는<br>10가지 상황', lessonh='발표를 시키지 않습니다.<br>몸으로 놀며 시작합니다', cards=[('안정화', '몸을 움직이며 편해지는 단계', ['몸을 움직이며 긴장 풀기', '또렷한 목소리로 자기소개하기']), ('강화', '내 생각을 말하는 단계', ['좋아하는 것과 까닭 말하기', '수업 발표를 끝까지 말하기']), ('해방', '친구들 앞에서 말하는 단계', ['사람들 앞에서 말해 보기', '실수해도 다시 시작하기'])],
  revs=[('말보다 몸으로 이야기하는 아이였어요', '몸을 사용하여 발성하는 커리큘럼으로 진행해 주셨고, 아이가 몸으로 그걸 느끼고 배우더라고요. 차로 1시간 거리를 오가며 훈련받았어요.', '학부모 · 숨고 리뷰')],
  qa=[('몇 살부터 배울 수 있나요?', '아이마다 다릅니다. 상담 때 나이와 지금 모습을 알려 주시면 맞는지 솔직하게 말씀드립니다.'), ('아이가 가기 싫어하면 어떻게 하나요?', '억지로 시키지 않습니다. 몸을 움직이는 것부터 시작합니다.<br>첫 수업이 마음에 들지 않으면 전부 환불해 드립니다.'), ('집에서 부모가 할 수 있는 것은요?', '고쳐 주기보다 끝까지 들어 주는 것이 먼저입니다.<br>다 들은 다음 좋았던 점을 하나 말해 주고, 다음에 해 볼 것도 하나만 말해 주세요.'), ('틀린 말을 바로 고쳐 줘도 되나요?', '말하는 중간에 고치면 아이가 다음 말을 겁내기 쉽습니다.<br>끝난 뒤에 "이렇게 말하면 더 잘 들려"라고 한 가지만 알려 주세요.'), ('말을 더듬는 것이 걱정돼요.', '말더듬이 오래가거나 아이가 많이 힘들어하면 언어재활사나 병원에 먼저 상담하시길 권합니다.<br>이 수업은 치료가 아니라 말하기 연습입니다.')],
  ask=[('아이 나이', 'one', ['초등 저학년', '초등 고학년', '중학생', '고등학생']), ('가장 걱정되는 것', 'many', ['작은 목소리', '발표를 피함', '친구 관계', '반장 선거', '면접·입시']), ('원하는 때', 'one', ['평일 오후', '저녁', '주말', '아직 몰라요'])]),
}


def links(up, skip=''):
    """고민별 안내끼리 서로 잇는 줄"""
    L = [(g['slug'], g['nav'], g['title'].split(' | ')[0]) for g in G.values()] + [('interview', '면접 준비', '제주 면접 스피치'), ('lecture', '기업 출강', '제주 기업·공공기관 강의')]
    return ''.join(f'<a href="{up}{s}/">{n}<small>{t}</small></a>' for s, n, t in L if s != skip)


def build(ver):
    T = topics(); by = {t[0]: t for t in T['T']}; e = seo.esc; site = seo.CFG['site_url']; urls = []
    for k, g in G.items():
        url = f"{site}{g['slug']}/"; urls.append((url, g))
        btn = lambda i, w: f'<button type="button" class="btn btn-try" data-try="{i}">{w}</button>'
        box = lambda t: f'<div class="two2"><div><p><span>전</span><b>"{e(t[5])}"</b></p></div><div><p><span>후</span><b>"{e(t[7])}"</b></p></div></div>'
        stuck = ''.join(f'<details name="stuck"{" open" if n == 0 else ""}><summary>{w}</summary><div class="pk-a"><p>{e(by[i][6])}</p>{box(by[i])}<p style="margin:0 0 20px"><b style="font-size:inherit">몸으로 하나</b> · {e(by[i][10])}</p>{btn(i, g["hear"])}</div></details>' for n, (w, i) in enumerate(g['stuck']))
        days = ''.join(f'<details name="day"{" open" if n == 0 else ""}><summary>{w}</summary><div class="pk-a"><p style="margin:0 0 16px">{one}</p><ol class="ord">{"".join(f"<li><span>{a}</span><b>{c}</b></li>" for a, c in st)}</ol><p class="ires">{les}</p>{btn(i, b)}</div></details>' for n, (w, one, st, i, b, les) in enumerate(g['days']))
        cards = ''.join(f'<div class="card"><div class="stg-k">{n + 1}단계</div><div class="stg-t">{a}</div><p class="stg-s">{b}</p><ul class="dots">{"".join(f"<li>{x}</li>" for x in c)}</ul></div>' for n, (a, b, c) in enumerate(g['cards']))
        revs = ''.join(f'<div class="card"><b>{a}</b><p>"{b}"</p><small>{STAR} · {c}</small></div>' for a, b, c in g['revs'])
        ten = ''.join(f'<a href="../talk/{t[0]}/">{e(t[2])}<small>"{e(t[4])}"</small></a>' for t in T['T'] if t[0][0] == k)
        body = f'''<section style="background:radial-gradient(ellipse at 70% 20%,#FBF7F1 0%,#F3EADF 70%)"><div class="sec ihero">
<div>
<h1 class="ih1"><span class="kicker">{g['kick']}</span>{g['h1']}</h1>
<p class="hook">{g['hook']}</p>
<p class="lead" style="margin-bottom:28px">{g['lead']}</p>
{btn(*g['first'])}
<p class="cta-note">2분 · 신청 없이 무료 · 녹음은 이 기기에만</p>
</div>
<video src="../img/{g['video']}.mp4" poster="../img/{g['video']}-poster.jpg" data-auto muted loop playsinline preload="none" aria-label="말이 막혔다가 숨을 내쉬고 순서대로 말하는 모습을 보여 주는 소리 없는 3D 영상"></video>
</div></section>

<section id="stuck" style="background:#FBF8F3"><div class="sec isec" style="max-width:820px">
<p class="kicker">막히는 순간별 첫마디</p>
<h2 class="h2">{g['stuckh']}</h2>
<p class="lead" style="margin-bottom:28px">가장 가까운 것을 누르세요. 첫마디가 나옵니다.</p>
<div class="pk ipk">{stuck}</div>
<div style="background:#FFFFFF;border:2px solid #241E1A;border-radius:18px;padding:24px 22px;margin:32px 0 0"><p style="margin:0 0 16px"><b style="font-size:20px">같은 곳에서 자꾸 막히나요?</b><br>먼저 막히는 곳을 찾고, 7일 계획을 짜 드립니다.</p><button type="button" class="btn btn-try" data-try="c:{k}">내가 막히는 곳 찾기</button></div>
</div></section>

<section id="days" style="background:#F3ECE1"><div class="sec isec" style="max-width:820px">
<p class="kicker">{g['dayk']}</p>
<h2 class="h2">{g['dayh']}</h2>
<div class="pk ipk" style="margin-top:28px">{days}</div>
</div></section>

<section id="ten" style="background:#FBF8F3"><div class="sec">
<p class="kicker">상황별 대답 예시</p>
<h2 class="h2">{g['tenh']}</h2>
<p class="lead" style="margin-bottom:28px">누르면 대답 예시를 보고 직접 말해 볼 수 있습니다.</p>
<div class="rel">{ten}</div>
</div></section>

<section id="lesson" style="background:#F3ECE1"><div class="sec">
<p class="kicker">배우다스피치 수업</p>
<h2 class="h2">{g['lessonh']}</h2>
<p class="lead" style="margin-bottom:32px">대표 서원이 직접 가르칩니다.</p>
<div class="stgs">{cards}</div>
</div></section>

<section id="review" style="background:#FBF8F3"><div class="sec"{' style="max-width:820px"' if len(g['revs']) == 1 else ''}>
<p class="kicker">실제 수강 후기</p>
<h2 class="h2">먼저 배운 분의<br>이야기</h2>
<div class="irev"{' style="grid-template-columns:1fr"' if len(g['revs']) == 1 else ''}>{revs}</div>
</div></section>

<section id="teacher" style="background:#F3ECE1"><div class="sec iteach">
<img loading="lazy" src="../img/profile.jpg" alt="제주 스피치 강사 서원 프로필 사진" width="600" height="600">
<div>
<p class="kicker">제주 스피치 강사</p>
<h2 class="h2">떨리는 마음을<br>아는 사람이 가르칩니다</h2>
<p class="lead" style="margin-bottom:20px">저도 한때 말하기가 너무 두려웠습니다.<br>3만 명이 넘는 관객 앞에 서며 방법을 익혔습니다.</p>
<ul class="cred"><li>배우다스피치 대표 서원</li><li>프로 배우 · 현직 MC</li><li>춤 20년 · 연기 16년 · 강의 12년</li></ul>
</div>
</div></section>

<section id="price" style="background:#FBF8F3"><div class="sec" style="max-width:820px">
<p class="kicker">수강료</p>
<h2 class="h2">나에게 맞게<br>고르세요</h2>
<ul class="ipr">
<li><div><b>1:1 레슨 1시간</b><span>나에게 맞는지 먼저 보고 싶을 때</span></div><strong>10만 원</strong></li>
<li><div><b>1:1 레슨 10시간</b><span>오래된 어려움을 차례로 바꾸고 싶을 때</span></div><strong>90만 원</strong></li>
<li><div><b>단체 클래스 5주</b><span>여럿이 서로 듣고 응원하며 연습하고 싶을 때</span></div><strong>50만 원</strong></li>
</ul>
<p style="margin:16px 0 20px">모든 수강료에는 부가세 10%가 따로 붙습니다.<br><b>첫 수업 후 불만족 시 100% 환불해 드립니다.</b></p>
<a href="../#price" class="tofind">다른 수업도 보기</a>
</div></section>

<section id="qa" style="background:#F3ECE1"><div class="sec" style="max-width:820px">
<p class="kicker">자주 묻는 질문</p>
<h2 class="h2">궁금한 점을<br>모았습니다</h2>
<div class="qas">{''.join(f'<details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in g['qa'])}</div>
<p style="font-weight:800;margin:48px 0 14px">다른 고민도 보기</p>
<div class="rel">{links('../', g['slug'])}</div>
</div></section>

<section id="apply" style="background:#2B2420;color:#F6F0E7"><div class="sec isec" style="max-width:720px">
<p class="kicker" style="color:#F0B48F">상담 신청</p>
<h2 class="h2" style="color:#F6F0E7">세 가지만 알려 주세요</h2>
<ul class="dots" style="margin:0 0 28px" data-inq-list>{''.join(f'<li>{a[0]}</li>' for a in g['ask'])}</ul>
<p style="margin:0 0 28px;color:#E6D9C8">신청은 1분이면 됩니다. 1~2일 안에 연락드립니다.</p>
{inquiry.build(f"[{g['nav']} 상담 신청]", g['ask'], FORM, '상담 신청하기')}
</div></section>
<script>/* 짧은 영상은 화면에 보일 때만 틉니다 */(function(){{var v=document.querySelector('video[data-auto]');if(!v||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;new IntersectionObserver(function(e){{if(e[e.length-1].isIntersecting){{var p=v.play();if(p)p.catch(function(){{}})}}else v.pause()}}).observe(v)}})();</script>
'''
        graph = [{'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': g['title'], 'description': g['desc'], 'inLanguage': 'ko-KR', 'isPartOf': {'@id': site + '#website'}, 'about': {'@id': site + '#org'}},
                 {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': '배우다스피치', 'item': site}, {'@type': 'ListItem', 'position': 2, 'name': g['nav'], 'item': url}]},
                 {'@type': ['LocalBusiness', 'EducationalOrganization'], '@id': site + '#org', 'name': '배우다스피치', 'url': site, 'image': site + 'img/og.jpg', 'address': {'@type': 'PostalAddress', 'streetAddress': '연삼로 379 지하 1층', 'addressLocality': '제주시', 'addressRegion': '제주특별자치도', 'addressCountry': 'KR'}},
                 {'@type': 'Service', 'name': g['title'].split(' | ')[0], 'description': g['desc'], 'provider': {'@id': site + '#org'}, 'areaServed': {'@type': 'AdministrativeArea', 'name': '제주특별자치도'}},
                 {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': seo.faq_from_body(body)}]
        os.makedirs(os.path.join(ROOT, 'home', g['slug']), exist_ok=True)
        open(os.path.join(ROOT, 'home', g['slug'], 'index.html'), 'w', encoding='utf-8').write(page(g['title'], g['desc'], url, '../', body, graph, f"img/{g['video']}-poster.jpg", ver, css=TCSS + ICSS + inquiry.CSS, kind='website', apply='#apply'))
    p = os.path.join(ROOT, 'home', 'sitemap.xml'); s = open(p, encoding='utf-8').read()
    s = s.replace('</urlset>', ''.join(f'  <url>\n    <loc>{u}</loc><lastmod></lastmod><changefreq>weekly</changefreq><priority>0.9</priority>\n  </url>\n' for u, _ in urls) + '</urlset>'); open(p, 'w', encoding='utf-8').write(s)
    p = os.path.join(ROOT, 'home', 'llms.txt'); s = open(p, encoding='utf-8').read(); a = '\n\n## 면접 준비'; assert a in s
    s = s.replace(a, '\n\n## 고민별 안내\n' + '\n'.join(f"- [{g['title'].split(' | ')[0]}]({u}): {g['desc']}" for u, g in urls) + a); open(p, 'w', encoding='utf-8').write(s)
