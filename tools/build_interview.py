"""면접 준비 안내 페이지(home/interview/)를 만드는 도구. build_home.py 끝에서 자동으로 불립니다.
질문과 대답 문장은 source/home-canvas/topics.js(i1~i10)에서, 나머지 글은 이 파일에서 고칩니다."""
import os
import seo
import inquiry
from build_lecture import FORM
from build_talk import page, topics
ROOT = seo.ROOT
TITLE = '제주 면접 스피치 | 취업·공무원·입시·승진 면접 준비 (배우다스피치)'
DESC = ('면접에서 준비한 말이 안 나오나요? 자기소개, 압박 질문, 모르는 질문까지 자주 나오는 상황 10가지에 직접 대답해 보세요. '
        '남은 날짜별 준비 순서도 있습니다. 취업·공무원·입시·승진·이직 면접 1:1 수업, 제주시 배우다스피치.')
CSS = '''
.ihero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:56px;align-items:center;padding-top:56px;padding-bottom:72px}
.ihero video{width:100%;max-width:400px;margin:0 auto;aspect-ratio:4/5;border-radius:20px;object-fit:cover;display:block;background:#33241D}
.pg h1.ih1{font-size:clamp(33px,4.6vw,50px);line-height:1.38}
.ipk{margin:0}.ipk .pk-a{padding:4px 0 28px 30px}.ipk .two2{margin:16px 0}.ipk .two2 p{padding:18px 20px}
.ipk .ord li{padding:14px 20px}.ipk .ord b{font-size:18px}.ipk .tkl{margin:0 0 20px;border-top:1px solid var(--line)}
.ipk .ires{margin:22px 0 20px;font-weight:700}.irev,.ipr{margin-top:28px!important}
.irev{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.irev .card b{display:block;font-size:22px;font-weight:800;line-height:1.45;margin:0 0 10px}.irev .card p{margin:0 0 14px}.irev small{font-size:15px;color:var(--sub)}
.ipr{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}.ipr li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 20px;align-items:center;padding:20px 0;border-bottom:1px solid #D9CBB9}.ipr b{font-size:19px;font-weight:800}.ipr span{display:block;color:var(--sub)}.ipr strong{font-size:26px;font-weight:800;white-space:nowrap}
.iteach{display:grid;grid-template-columns:260px minmax(0,1fr);gap:48px;align-items:center}.iteach img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;object-position:center 25%;border-radius:20px;display:block}
@media(max-width:700px){.ihero,.iteach{grid-template-columns:1fr;gap:32px}.ihero{padding-top:36px;padding-bottom:56px}.ihero video{max-width:none}.irev{grid-template-columns:1fr}.ipk .pk-a{padding-left:0}.ihero .btn,.ipk .btn,.isec .btn,.isec .tofind{width:100%;box-sizing:border-box}.iteach img{max-width:220px}}
'''
# 막히는 곳: (누를 글, 상황 번호, 까닭과 전 문장을 따로 쓸 때만 넣기)
STUCK = [('외운 답이 첫 질문에서 사라져요', 'i2', '통째로 외우면 한 낱말만 놓쳐도 뒤가 다 막힙니다. 첫 문장과 순서만 기억하면 다시 이어 갈 수 있습니다.', '어… 저는… 그게…'), ('말하다 막히면 수습이 안 돼요', 'i6'), ('모르는 질문이 나오면 멈춰요', 'i5'), ('압박하는 질문에 작아져요', 'i8')]
# 남은 날짜: (누를 글, 한 줄, [(이름, 할 일)], 체험 번호, 체험 버튼 글, 수업 안내)
DAYS = [
    ('오늘이나 내일이에요', '새 답을 외우지 않습니다. 아는 말을 꺼내는 연습만 합니다.',
     [('몸', '4초 들이쉬고 6초 내쉬기를 세 번 합니다. 대기실에서도 똑같이 합니다.'), ('마음', '"잘하고 싶어서 떨리는 거야"라고 속으로 한 번 말합니다.'), ('말', '첫 문장과 "잠시 생각을 정리하겠습니다", 두 문장만 소리 내어 세 번씩 말합니다.')],
     'i6', '막혔을 때 쓸 말 연습하기', '상담 신청에는 1~2일 안에 답을 드립니다. 급하시면 이 세 가지부터 해 보세요.'),
    ('1~2주 남았어요', '질문을 늘리지 않습니다. 꼭 나오는 질문부터 내 말로 만듭니다.',
     [('처음 3일', '자기소개를 세 문장으로 만듭니다. 나는 누구, 해 본 일, 여기서 할 일 순서입니다.'), ('그다음', '장점, 단점, 지원한 까닭을 하루에 하나씩 소리 내어 답합니다.'), ('마지막 3일', '문을 열고 들어와 인사하고 앉는 것부터 마지막 말까지 이어서 해 봅니다.')],
     'i2', '자기소개부터 해 보기', '1:1 레슨 4시간부터 추천합니다. 남은 날짜에 맞춰 순서를 정합니다.'),
    ('한 달 넘게 남았어요', '떨림부터 풀고, 답은 그다음에 만듭니다.',
     [('1주', '숨, 자세, 목소리를 매일 5분씩 연습합니다.'), ('2주', '내가 해 본 일 다섯 가지를 적습니다. 어떤 질문에도 쓸 수 있는 재료가 됩니다.'), ('3주', '자주 나오는 상황 10가지에 하나씩 답합니다.'), ('4주', '압박 질문과 모르는 질문까지 넣어 진짜 면접처럼 해 봅니다.')],
     'i1', '장점 질문부터 해 보기', '1:1 레슨 10시간을 추천합니다. 몸, 마음, 말, 실전까지 차례로 연습합니다.'),
]
QA = [
    ('면접이 며칠 안 남았는데 수업할 수 있나요?', '남은 날짜에 맞춰 짧게 집중하는 과정이 있습니다.<br>신청서에 면접 날짜를 함께 적어 주세요. 1~2일 안에 연락드립니다.'),
    ('답변을 다 외워야 하나요?', '통째로 외우지 않는 것을 권합니다. 한 낱말이 막히면 뒤의 말까지 함께 막히기 쉽습니다.<br>첫 문장과 말하는 순서만 기억하고, 나머지는 내 말로 합니다.'),
    ('떨면 안 좋게 보이지 않을까요?', '떨림은 남에게 보이는 것보다 나에게 더 크게 느껴지는 경우가 많습니다.<br>떨림을 숨기는 연습보다, 떨려도 첫 문장을 끝까지 말하는 연습을 합니다.'),
    ('수업을 들으면 합격하나요?', '합격은 누구도 약속할 수 없습니다.<br>대신 준비한 것을 떨려도 말하고 나올 수 있게 함께 연습합니다.'),
    ('어떤 면접을 도와주나요?', '취업, 공무원, 입시, 승진·이직 면접을 도와드립니다.<br>다른 면접을 준비하신다면 상담 때 말씀해 주세요. 도울 수 있는지 솔직하게 말씀드립니다.'),
    ('수업이 마음에 들지 않으면요?', '첫 수업을 받아 보고 불만족스러우시면 이유를 묻지 않고 전부 환불해 드립니다.'),
]


def build(ver):
    T = topics(); by = {t[0]: t for t in T['T']}; P = T['P']; e = seo.esc; site = seo.CFG['site_url']; url = site + 'interview/'
    I = [t for t in T['T'] if t[0][0] == 'i']
    btn = lambda i, w: f'<button type="button" class="btn btn-try" data-try="{i}">{w}</button>'

    def stuck(n, w, i, why='', bad=''):
        t = by[i]
        return (f'<details name="stuck"{" open" if n == 0 else ""}><summary>{w}</summary><div class="pk-a"><p>{e(why or t[6])}</p>'
                f'<div class="two2"><div><p><span>전</span><b>"{e(bad or t[5])}"</b></p></div><div><p><span>후</span><b>"{e(t[7])}"</b></p></div></div>'
                f'<p style="margin:0 0 20px"><b style="font-size:inherit">몸으로 하나</b> · {e(t[10])}</p>{btn(i, "면접관에게 직접 대답해 보기")}</div></details>')

    def day(n, d):
        w, one, steps, i, b, les = d
        return (f'<details name="day"{" open" if n == 1 else ""}><summary>{w}</summary><div class="pk-a"><p style="margin:0 0 16px">{one}</p><ol class="ord">'
                + ''.join(f'<li><span>{a}</span><b>{c}</b></li>' for a, c in steps) + f'</ol><p class="ires">{les}</p>{btn(i, b)}</div></details>')
    body = f'''<section style="background:radial-gradient(ellipse at 70% 20%,#FBF7F1 0%,#F3EADF 70%)"><div class="sec ihero">
<div>
<h1 class="ih1"><span class="kicker">제주 면접 스피치<br>취업 · 공무원 · 입시 · 승진 · 이직</span>준비한 말,<br><span style="color:#A94B27">면접장에서도 나오게</span></h1>
<p class="hook">"분명히 외웠는데,<br>첫 질문에서 다 날아갔어요."</p>
<p class="lead" style="margin-bottom:28px">외운 양이 모자란 것이 아닙니다.<br>긴장하면 몸이 먼저 굳고, 말이 막힙니다.</p>
{btn('i2', '면접 질문에 대답해 보기')}
<p class="cta-note">2분 · 신청 없이 무료 · 녹음은 이 기기에만</p>
</div>
<video src="../img/interview-guide.mp4" poster="../img/interview-guide-poster.jpg" data-auto muted loop playsinline preload="none" aria-label="면접 질문에 말이 막혔다가, 숨을 내쉬고 순서대로 대답하는 모습을 보여 주는 소리 없는 3D 영상"></video>
</div></section>

<section id="stuck" style="background:#FBF8F3"><div class="sec isec" style="max-width:820px">
<p class="kicker">면접에서 막히는 순간</p>
<h2 class="h2">어디에서 막히나요?</h2>
<p class="lead" style="margin-bottom:28px">가장 가까운 것을 누르세요. 첫마디가 나옵니다.</p>
<div class="pk ipk">{''.join(stuck(n, *x) for n, x in enumerate(STUCK))}</div>
<div style="background:#FFFFFF;border:2px solid #241E1A;border-radius:18px;padding:24px 22px;margin:32px 0 0"><p style="margin:0 0 16px"><b style="font-size:20px">같은 곳에서 자꾸 막히나요?</b><br>먼저 막히는 곳을 찾고, 7일 계획을 짜 드립니다.</p><button type="button" class="btn btn-try" data-try="c:i">내가 막히는 곳 찾기</button></div>
</div></section>

<section id="days" style="background:#F3ECE1"><div class="sec isec" style="max-width:820px">
<p class="kicker">남은 날짜별 준비 순서</p>
<h2 class="h2">면접까지<br>얼마나 남았나요?</h2>
<p class="lead" style="margin-bottom:28px">남은 날에 따라 할 일이 다릅니다.</p>
<div class="pk ipk">{''.join(day(n, d) for n, d in enumerate(DAYS))}</div>
</div></section>

<section id="ten" style="background:#FBF8F3"><div class="sec">
<p class="kicker">면접에서 자주 만나는 상황</p>
<h2 class="h2">10가지 상황,<br>대답 예시와 순서</h2>
<p class="lead" style="margin-bottom:28px">누르면 대답 예시를 보고 직접 말해 볼 수 있습니다.</p>
<div class="rel">{''.join(f'<a href="../talk/{t[0]}/">{e(t[2])}<small>"{e(t[4])}"</small></a>' for t in I)}</div>
</div></section>

<section id="lesson" style="background:#F3ECE1"><div class="sec">
<p class="kicker">제주 면접 수업</p>
<h2 class="h2">답을 외우게 하지 않습니다.<br>떨리는 몸부터 풉니다</h2>
<p class="lead" style="margin-bottom:32px">대표 서원이 한 분씩 직접 가르칩니다.</p>
<div class="stgs">
<div class="card"><div class="stg-k">1단계</div><div class="stg-t">안정화</div><p class="stg-s">떨리는 몸을 가라앉히는 단계</p><ul class="dots"><li>호흡과 자세로 긴장 낮추기</li><li>떨려도 첫 문장 끝까지 말하기</li></ul></div>
<div class="card"><div class="stg-k">2단계</div><div class="stg-t">강화</div><p class="stg-s">내 말로 대답을 만드는 단계</p><ul class="dots"><li>30초 자기소개를 결론부터 말하기</li><li>외우지 않고 핵심어로 답하기</li></ul></div>
<div class="card"><div class="stg-k">3단계</div><div class="stg-t">해방</div><p class="stg-s">실전에서 나답게 말하는 단계</p><ul class="dots"><li>면접을 실제처럼 미리 해 보기</li><li>갑작스러운 질문에 답하기</li></ul></div>
</div>
</div></section>

<section id="review" style="background:#FBF8F3"><div class="sec">
<p class="kicker">면접 수업 후기</p>
<h2 class="h2">먼저 면접을 보고 온<br>분들의 이야기</h2>
<div class="irev">
<div class="card"><b>최종 합격했습니다</b><p>"면접에 두려움이 가득했던 지난 과거에서 지금은 면접이 두근대고 설레게 만들어 주셔서 너무 감사드립니다."</p><small>★★★★★ · 기업 면접 · 숨고 리뷰</small></div>
<div class="card"><b>원하는 대학 최초합</b><p>"수업이 끝날 때마다 리얼 모의면접을 봐 주시는데, 덕분에 실전 당일에도 "어? 이 분위기 익숙한데?" 싶어서 떨림이 확 줄었어요."</p><small>★★★★★ · 미용 입시 · 숨고 리뷰</small></div>
</div>
</div></section>

<section id="teacher" style="background:#F3ECE1"><div class="sec iteach">
<img loading="lazy" src="../img/profile.jpg" alt="제주 면접 스피치 강사 서원 프로필 사진" width="600" height="600">
<div>
<p class="kicker">제주 면접 스피치 강사</p>
<h2 class="h2">떨리는 마음을<br>아는 사람이 가르칩니다</h2>
<p class="lead" style="margin-bottom:20px">저도 한때 말하기가 너무 두려웠습니다.<br>3만 명이 넘는 관객 앞에 서며 방법을 익혔습니다.</p>
<ul class="cred"><li>배우다스피치 대표 서원</li><li>프로 배우 · 현직 MC</li><li>춤 20년 · 연기 16년 · 강의 12년</li></ul>
</div>
</div></section>

<section id="price" style="background:#FBF8F3"><div class="sec" style="max-width:820px">
<p class="kicker">면접 수업 수강료</p>
<h2 class="h2">남은 날짜에 맞춰<br>고르세요</h2>
<ul class="ipr">
<li><div><b>1:1 레슨 1시간</b><span>나에게 맞는지 먼저 보고 싶을 때</span></div><strong>10만 원</strong></li>
<li><div><b>1:1 레슨 4시간</b><span>면접 날짜가 정해졌을 때</span></div><strong>38만 원</strong></li>
<li><div><b>1:1 레슨 10시간</b><span>오래된 떨림까지 제대로 바꾸고 싶을 때</span></div><strong>90만 원</strong></li>
</ul>
<p style="margin:16px 0 0">모든 수강료에는 부가세 10%가 따로 붙습니다.<br><b>첫 수업 후 불만족 시 100% 환불해 드립니다.</b></p>
</div></section>

<section id="qa" style="background:#F3ECE1"><div class="sec" style="max-width:820px">
<p class="kicker">면접 준비 Q&amp;A</p>
<h2 class="h2">자주 묻는 질문</h2>
<div class="qas">{''.join(f'<details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in QA)}</div>
</div></section>

<section id="apply" style="background:#2B2420;color:#F6F0E7"><div class="sec isec" style="max-width:720px">
<p class="kicker" style="color:#F0B48F">면접 상담 신청</p>
<h2 class="h2" style="color:#F6F0E7">세 가지만 알려 주세요</h2>
<ul class="dots" style="margin:0 0 28px" data-inq-list><li>면접 날짜</li><li>어떤 면접인지 (취업 · 공무원 · 입시 · 승진 · 이직)</li><li>가장 막히는 질문 하나</li></ul>
<p style="margin:0 0 28px;color:#E6D9C8">신청은 1분이면 됩니다. 1~2일 안에 연락드립니다.</p>
{inquiry.build("[면접 상담 신청]", [("면접 날짜", "one", ["이번 주", "1~2주 안", "한 달 안", "아직 몰라요"]), ("면접 종류", "one", ["취업", "공무원", "입시", "승진·이직", "다른 면접"]), ("가장 막히는 것", "many", ["자기소개", "모르는 질문", "압박 질문", "떨림", "말이 막힘"])], FORM, "상담 신청하기")}
</div></section>
<script>/* 짧은 영상은 화면에 보일 때만 틉니다 */(function(){{var v=document.querySelector('video[data-auto]');if(!v||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;new IntersectionObserver(function(e){{if(e[e.length-1].isIntersecting){{var p=v.play();if(p)p.catch(function(){{}})}}else v.pause()}}).observe(v)}})();</script>
'''
    org = {'@type': ['LocalBusiness', 'EducationalOrganization'], '@id': site + '#org', 'name': '배우다스피치', 'url': site, 'image': site + 'img/og.jpg', 'address': {'@type': 'PostalAddress', 'streetAddress': '연삼로 379 지하 1층', 'addressLocality': '제주시', 'addressRegion': '제주특별자치도', 'addressCountry': 'KR'}}
    offer = lambda n, p: {'@type': 'Offer', 'name': '1:1 레슨 ' + n, 'price': p, 'priceCurrency': 'KRW', 'description': '부가세 10% 별도', 'url': url + '#price'}
    graph = [{'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': TITLE, 'description': DESC, 'inLanguage': 'ko-KR', 'isPartOf': {'@id': site + '#website'}, 'about': {'@id': site + '#org'}},
             {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': '배우다스피치', 'item': site}, {'@type': 'ListItem', 'position': 2, 'name': '면접 준비', 'item': url}]}, org,
             {'@type': 'Service', 'name': '제주 면접 스피치 1:1 수업', 'serviceType': '면접 스피치', 'description': DESC, 'provider': {'@id': site + '#org'}, 'areaServed': {'@type': 'AdministrativeArea', 'name': '제주특별자치도'}, 'audience': {'@type': 'Audience', 'audienceType': '취업, 공무원, 입시, 승진, 이직 면접 준비생'}, 'offers': [offer('1시간', 100000), offer('4시간', 380000), offer('10시간', 900000)]},
             {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': seo.faq_from_body(body)}]
    from build_talk import CSS as TCSS
    h = page(TITLE, DESC, url, '../', body, graph, 'img/og.jpg', ver, css=TCSS + CSS + inquiry.CSS, kind='website', apply='#apply')
    os.makedirs(os.path.join(ROOT, 'home', 'interview'), exist_ok=True)
    open(os.path.join(ROOT, 'home', 'interview', 'index.html'), 'w', encoding='utf-8').write(h)
    p = os.path.join(ROOT, 'home', 'sitemap.xml'); s = open(p, encoding='utf-8').read(); day_ = s[s.index('<lastmod>') + 9:s.index('</lastmod>')]
    s = s.replace('</urlset>', f'  <url>\n    <loc>{url}</loc><lastmod>{day_}</lastmod><changefreq>weekly</changefreq><priority>0.9</priority>\n  </url>\n</urlset>')
    open(p, 'w', encoding='utf-8').write(s)
    p = os.path.join(ROOT, 'home', 'llms.txt'); s = open(p, encoding='utf-8').read()
    a = '\n\n## 상황별 말하기 40가지'; assert a in s
    s = s.replace(a, f'\n\n## 면접 준비\n- [제주 면접 스피치 안내]({url}): 취업·공무원·입시·승진·이직 면접 준비. 막히는 순간별 첫마디, 남은 날짜별 준비 순서, 자주 만나는 상황 10가지, 1:1 수업과 수강료, 자주 묻는 질문' + a)
    open(p, 'w', encoding='utf-8').write(s)
