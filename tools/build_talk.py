"""상황별 말하기 글(home/talk/)을 만드는 도구. build_home.py 끝에서 자동으로 불립니다.
글은 source/home-canvas/topics.js 하나에서 고칩니다. 체험, 콘텐츠 공방, 이 글이 모두 같은 파일을 씁니다."""
import json, os, subprocess
import seo
from build_lecture import FORM
ROOT = seo.ROOT
IMG = {'w': 'talk', 't': 'talk', 'k': 'talk', 'i': 'desk'}
CROWD = {'w2', 'w4', 'w10', 'k1', 'k2', 'k7', 'k8', 'k10'}
NAME = {'w': '직장인', 't': '대화', 'k': '아이', 'i': '면접'}
MIND = {'w': '"잘하고 싶어서 떨리는 거야"라고 속으로 한 번 말합니다.', 't': '상대를 이기려는 말이 아니라 알게 하는 말이라고 생각합니다.', 'k': '아이에게 "천천히 말해도 돼"라고 먼저 말해 줍니다.', 'i': '정해진 답이 아니라 내가 해 본 일을 말한다고 생각합니다.'}
CSS = '''
.tk{max-width:760px}.tk .crumb{font-size:15px;font-weight:700;margin:0 0 14px}.tk .crumb a{color:var(--point);text-decoration:none}
.pg h1.tk1{font-size:clamp(30px,4.6vw,44px);line-height:1.4;margin:0 0 24px}
.tkask{background:#FFFFFF;border:2px solid var(--ink);border-radius:18px;padding:24px}.tkask p{margin:0}.tkask .q{font-size:clamp(22px,3vw,27px);font-weight:800;line-height:1.5;margin:4px 0 20px}.tkask .btn{width:100%;box-sizing:border-box}
.tk h2{font-size:clamp(24px,3vw,30px);font-weight:800;line-height:1.45;margin:56px 0 16px}
.two2{display:grid;grid-template-columns:1fr 1fr;gap:16px}.two2>div{border-radius:18px;overflow:hidden;background:#EFE5D8}.two2>div+div{background:#FBEDE3;border:2px solid var(--point)}.two2 img{width:100%;height:auto;aspect-ratio:4/3;display:block;object-fit:cover}.two2 p{margin:0;padding:16px 20px 20px}.two2 span{display:block;font-size:15px;font-weight:700;color:var(--point)}.two2 b{font-size:19px;font-weight:800;line-height:1.55}
.ord{list-style:none;margin:0;padding:0}.ord li{background:#FFFFFF;border:1.5px solid #E0D2C0;border-radius:16px;padding:16px 20px}.ord li+li{margin-top:40px;position:relative}.ord li+li::before{content:"↓";position:absolute;top:-36px;left:0;right:0;text-align:center;color:var(--point);font-weight:800}.ord li:last-child{border:2px solid var(--point);background:#FBEDE3}.ord span{display:block;font-size:15px;font-weight:700;color:var(--point)}.ord b{font-size:20px;font-weight:800;line-height:1.55}
.tkl{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}.tkl li{display:grid;grid-template-columns:56px 1fr;gap:10px;padding:14px 0;border-bottom:1px solid var(--line)}.tkl b{color:var(--point);font-weight:800}
.tkday{background:var(--ink);color:#FFFFFF;border-radius:18px;padding:24px;font-size:19px;font-weight:700;line-height:1.7}
.rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}.rel a{display:flex;flex-direction:column;justify-content:center;min-height:84px;box-sizing:border-box;background:#FFFFFF;border:1.5px solid #E0D2C0;border-radius:16px;padding:16px 18px;color:var(--ink);text-decoration:none;font-weight:700;line-height:1.5}.rel a:hover{border-color:var(--point);color:var(--ink)}.rel a small{display:block;font-size:15px;color:#5F534A;font-weight:500}
.rel a[hidden],.grp[hidden]{display:none}.fnd{margin-top:28px}.fnd label{display:block;font-weight:800;font-size:19px;margin-bottom:8px}.fnd input{width:100%;box-sizing:border-box;min-height:60px;padding:0 20px;border:2px solid var(--ink);border-radius:14px;background:#FFFFFF;color:var(--ink);font:inherit;font-size:18px}.fnd input:focus{outline:3px solid var(--point);outline-offset:2px}.fnd #fn{margin:10px 0 0;font-weight:700;color:var(--point);min-height:1.7em}.fmy{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center;justify-content:space-between;background:#F3ECE1;border-radius:18px;padding:22px 24px;margin-top:8px}.fmy p{margin:0}.fmy .btn{flex:none}@media(max-width:700px){.fmy .btn{width:100%;box-sizing:border-box}}
.dway{list-style:none;margin:0;padding:0;display:grid;gap:12px}.dway li{background:#FFFFFF;border:1.5px solid #E0D2C0;border-radius:16px;padding:16px 20px}.dway span{display:block;font-size:15px;font-weight:700;color:var(--point);margin-bottom:4px}.dway b{font-size:19px;font-weight:700;line-height:1.6}.dno{background:#EFE5D8;border-radius:16px;padding:18px 20px}.dno b{font-size:19px;font-weight:800}.dno p{margin:8px 0 0}.dday{font-size:15px;color:#5F534A;margin:20px 0 0}
.tkend{margin-top:56px;border-top:1px solid var(--line);padding-top:28px}.tkend .btn{margin:6px 10px 0 0}
@media(max-width:700px){.tophd{top:0!important}section[id]{scroll-margin-top:72px!important}.two2{grid-template-columns:1fr}.tkend .btn{width:100%;box-sizing:border-box;margin:8px 0 0}}
'''


GUIDE = {'w': ('presentation', '발표 불안 안내 보기'), 't': ('conversation', '대화와 관계 안내 보기'), 'k': ('kids', '아이 발표 안내 보기'), 'i': ('interview', '면접 준비 안내 보기')}


def deep(i):
    """상황마다 따로 깊게 쓴 내용(source/home-canvas/deep.json). 매일 하나씩 늘리고 고친다"""
    d = json.load(open(os.path.join(ROOT, 'source', 'home-canvas', 'deep.json'), encoding='utf-8')).get(i)
    if not d: return '', None
    e = seo.esc
    h = '<h2>상대에 따라 이렇게 바꿉니다</h2>\n<ul class="dway">' + ''.join(f'<li><span>{e(a)}</span><b>"{e(b)}"</b></li>' for a, b in d['ways']) + '</ul>\n'
    h += f'<h2>이 말은 피하세요</h2>\n<div class="dno"><b>"{e(d["no"][0])}"</b><p>{e(d["no"][1])}</p></div>\n'
    h += '<h2>자주 묻는 질문</h2>\n<div class="qas">' + ''.join(f'<details class="qa"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in d['qa']) + '</div>\n'
    y, m, dd = d['d'].split('-'); h += f'<p class="dday">배우다스피치 · {int(y)}년 {int(m)}월 {int(dd)}일에 고침</p>\n'
    return h, d


def topics():
    js = open(os.path.join(ROOT, 'source', 'home-canvas', 'topics.js'), encoding='utf-8').read()
    return json.loads(subprocess.run(['node', '-e', js + ';process.stdout.write(JSON.stringify(TALK))'], capture_output=True, text=True, check=True).stdout)


def page(title, desc, url, up, body, graph, img, ver, css=None, kind='article', apply=None):
    site = seo.CFG['site_url']; e = seo.esc
    home = open(os.path.join(ROOT, 'home', 'index.html'), encoding='utf-8').read()
    fonts = home[home.index('<link rel="preconnect"'):home.index('<style')]; style = home[home.index('<style>') + 7:home.index('</style>')]
    naid = seo.CFG.get('naver_analytics_id')
    ana = ('<script src="//wcs.naver.net/wcslog.js"></script>\n<script>if(!wcs_add)var wcs_add={};wcs_add["wa"]="%s";if(window.wcs){wcs_do();}</script>\n' % naid) if naid else ''
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{url}">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="배우다스피치">
<meta property="og:type" content="{kind}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}{img}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))}</script>
{ana}{fonts}<style>{style}{css or CSS}</style>
</head>
<body>
<div class="pg" style="font-family:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif;-webkit-font-smoothing:antialiased">
<header class="tophd" style="position:sticky;top:0;z-index:20;background:#FAF6F0;border-bottom:1px solid #E2D3C0"><div style="max-width:1080px;margin:0 auto;padding:14px 24px;display:flex;gap:16px;align-items:center;justify-content:space-between"><a href="{up}" style="font-weight:900;font-size:24px;color:#241E1A;text-decoration:none">배우다스피치</a><a href="{apply or up + '#apply'}" class="btn btn-main" style="font-size:16px;min-height:46px;padding:0 20px">상담 신청하기</a></div></header>
<main id="main" style="background:#FBF8F3">
{body}</main>
<footer style="max-width:1080px;margin:0 auto;padding:32px 24px;font-size:15px;color:#5F534A"><b style="color:#241E1A">배우다스피치</b><br>대표 서원<br>제주시 연삼로 379 지하 1층</footer>
</div>
<script src="{up}practice.js?v={ver}"></script>
<script>document.addEventListener('click',function(e){{var b=e.target.closest('[data-try]');if(b)openPractice(b.dataset.try)}});</script>
</body>
</html>
'''


def build(ver):
    T = topics(); site = seo.CFG['site_url']; e = seo.esc; out = os.path.join(ROOT, 'home', 'talk'); os.makedirs(out, exist_ok=True)
    by = {g[0]: [t for t in T['T'] if t[0][0] == g[0]] for g in T['G']}
    link = lambda t, up: f'<a href="{up}{t[0]}/">{e(t[2])}<small>"{e(t[4])}"</small></a>'
    crumb = lambda *x: {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': a, 'item': b} for n, (a, b) in enumerate(x)]}
    urls = []
    for t in T['T']:
        i, g, P = t[0], t[0][0], T['P'][t[1]]; who = NAME[g]; url = f'{site}talk/{i}/'; urls.append(url)
        k = 'crowd' if i in CROWD else IMG[g]; bad, good = f'img/talk/{g}-{k}-bad.jpg', f'img/talk/{g}-{k}-good.jpg'
        title = f'{t[2]} 뭐라고 말할까? 대답 예시와 말하는 순서'
        desc = f'"{t[4]}" 이 질문에 바로 쓸 수 있는 대답 예시입니다. {" → ".join(P)} 순서로 말하면 됩니다. 2분 동안 직접 말해 볼 수 있습니다. 제주 배우다스피치.'
        dh, dd = deep(i); L = by[g]; n = L.index(t); rel = [L[(n + d) % len(L)] for d in (1, 2, 3, 4)]
        body = f'''<div class="sec tk">
<p class="crumb"><a href="../">상황별 말하기</a> · {who}</p>
<h1 class="tk1">{e(t[2])},<br>뭐라고 말할까요?</h1>
<div class="tkask"><p>{e(t[3])}</p><p class="q">"{e(t[4])}"</p><button type="button" class="btn btn-try" data-try="{i}">이 질문에 직접 대답해 보기</button><p class="cta-note" style="text-align:center;margin-top:10px">2분 · 신청 없이 무료 · 녹음은 이 기기에만</p></div>
<h2>첫마디가 달라집니다</h2>
<div class="two2"><div><img src="../../{bad}" alt="{e(t[2])} 말이 막힌 모습" width="800" height="600"><p><span>전</span><b>"{e(t[5])}"</b></p></div><div><img src="../../{good}" alt="{e(t[2])} 편하게 말하는 모습" width="800" height="600"><p><span>후</span><b>"{e(t[7])}"</b></p></div></div>
<h2>왜 말이 막힐까요</h2>
<p>{e(t[6])}</p>
<p>이때 몸도 함께 굳습니다. 숨이 얕아지고 어깨가 올라가서 말이 더 안 나옵니다. 그래서 순서를 정해 두고, 몸부터 풉니다.</p>
<h2>이 순서로 말해 보세요</h2>
<ol class="ord">{''.join(f'<li><span>{e(P[m])}</span><b>{e(t[7 + m])}</b></li>' for m in range(3))}</ol>
<h2>2분 연습 방법</h2>
<ul class="tkl"><li><b>몸</b><span>{e(t[10])} 그리고 4초 들이쉬고 6초 내쉬기를 세 번 합니다.</span></li><li><b>마음</b><span>{e(MIND[g])}</span></li><li><b>말</b><span>세 문장을 소리 내어 세 번 말합니다. 마지막 한 번은 보지 않고 말합니다.</span></li></ul>
{dh}<h2>오늘 해 볼 것</h2>
<div class="tkday">{e(t[11])}</div>
<div class="tkend"><p style="margin:0 0 8px"><b>혼자 하다 막히면 같이 풀어 드립니다.</b><br>첫 수업이 마음에 들지 않으면 전부 돌려드립니다.</p><button type="button" class="btn btn-try" data-try="c:{i[0]}">내가 막히는 곳 찾기</button><a href="../../#apply" class="btn btn-main">상담 신청하기</a></div>
<h2>비슷한 상황</h2>
<div class="rel">{''.join(link(r, '../') for r in rel)}</div>
<p style="margin:20px 0 0;display:flex;flex-wrap:wrap;gap:10px"><a href="../../{GUIDE[g][0]}/" class="tofind">{GUIDE[g][1]}</a><a href="../" class="tofind">상황 40가지 모두 보기</a></p>
</div>
'''
        graph = [{'@type': 'Article', '@id': url + '#article', 'headline': title, 'description': desc, 'url': url, 'inLanguage': 'ko-KR', 'image': site + good, 'about': t[2],
                  'author': {'@type': 'Person', 'name': '서원', 'jobTitle': '스피치 디렉터'}, 'publisher': {'@id': site + '#org'}, 'isPartOf': {'@id': site + '#website'}, 'isAccessibleForFree': True, **({'dateModified': dd['d']} if dd else {})}, *([{'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': seo.faq_from_body(dh)}] if dd else []),
                 {'@type': ['LocalBusiness', 'EducationalOrganization'], '@id': site + '#org', 'name': '배우다스피치', 'url': site, 'image': site + 'img/og.jpg', 'address': {'@type': 'PostalAddress', 'streetAddress': '연삼로 379 지하 1층', 'addressLocality': '제주시', 'addressRegion': '제주특별자치도', 'addressCountry': 'KR'}},
                 crumb(('배우다스피치', site), ('상황별 말하기', site + 'talk/'), (t[2], url))]
        os.makedirs(os.path.join(out, i), exist_ok=True)
        open(os.path.join(out, i, 'index.html'), 'w', encoding='utf-8').write(page(title + ' | 배우다스피치', desc, url, '../../', body, graph, good, ver))
    url = site + 'talk/'; title = '상황별 말하기 40가지 | 발표·대화·면접·아이 발표 대답 예시 (제주 배우다스피치)'
    desc = '회의에서 의견을 물을 때, 거절할 때, 면접에서 단점을 물을 때, 아이가 발표할 때. 상황 40가지의 대답 예시와 말하는 순서를 보고 2분 동안 직접 말해 보세요.'
    body = '''<div class="sec tk" style="max-width:1000px">
<p class="crumb"><a href="../">배우다스피치</a></p>
<h1 class="tk1">이럴 때 뭐라고 말할까요?<br>상황 40가지</h1>
<p class="lead" style="margin-bottom:0">상황을 누르면 대답 예시와 순서가 나옵니다.<br>그 자리에서 2분 동안 직접 말해 볼 수 있습니다.</p>
<div class="fnd"><label for="fq">내 상황 찾기</label><input id="fq" type="search" placeholder="예: 거절, 회의, 단점" autocomplete="off" enterkeyhint="search"><p id="fn" role="status"></p>
<div class="fmy"><p><b>내 상황이 여기에 없나요?</b><br>듣는 말을 직접 적으면 그 말로 연습할 수 있습니다.</p><button type="button" class="btn btn-try" data-try="my">내 상황 직접 쓰기</button></div></div>
''' + ''.join(f'<section class="grp"><h2 id="{g[0]}">{e(g[1])}</h2><div class="rel">{"".join(link(t, "").replace("<a ", f'<a data-k="{e(" ".join([g[1], g[2], t[3], t[5]] + t[7:10]))}" ', 1) for t in by[g[0]])}</div></section>' for g in T['G']) + '''
<div class="tkend"><p style="margin:0 0 8px"><b>혼자 하다 막히면 같이 풀어 드립니다.</b><br>상담 때 내 상황을 말씀해 주시면 그 상황으로 연습합니다.</p><a href="../#apply" class="btn btn-main">상담 신청하기</a></div>
</div>
<script>/* 상황 찾기: 적은 낱말이 들어 있는 상황만 보여 준다 */(function(){var q=document.getElementById('fq'),n=document.getElementById('fn'),g=[].slice.call(document.querySelectorAll('.grp')),N=function(s){return s.toLowerCase().replace(/\\s+/g,'')};q.addEventListener('input',function(){var w=q.value.trim().split(/\\s+/).map(N).filter(Boolean),c=0;g.forEach(function(x){var m=0;[].forEach.call(x.querySelectorAll('a'),function(a){var t=N(a.textContent+a.dataset.k),ok=w.every(function(z){return t.indexOf(z)>=0});a.hidden=!ok;if(ok)m++});x.hidden=!m;c+=m});n.textContent=!w.length?'':c?c+'가지를 찾았습니다.':'찾는 상황이 없습니다. 아래 버튼으로 직접 써 보세요.'});q.addEventListener('keydown',function(e){if(e.key==='Enter')q.blur()})})();</script>
'''
    graph = [{'@type': 'CollectionPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'inLanguage': 'ko-KR', 'isPartOf': {'@id': site + '#website'}},
             {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'name': t[2], 'url': f'{site}talk/{t[0]}/'} for n, t in enumerate(T['T'])]},
             crumb(('배우다스피치', site), ('상황별 말하기', url))]
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page(title, desc, url, '../', body, graph, 'img/og.jpg', ver))
    # 검색 로봇용 주소 목록과 AI 안내문에 더하기
    p = os.path.join(ROOT, 'home', 'sitemap.xml'); s = open(p, encoding='utf-8').read(); day = s[s.index('<lastmod>') + 9:s.index('</lastmod>')]
    s = s.replace('</urlset>', ''.join(f'  <url>\n    <loc>{u}</loc><lastmod>{day}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority>\n  </url>\n' for u in [url] + urls) + '</urlset>')
    open(p, 'w', encoding='utf-8').write(s)
    p = os.path.join(ROOT, 'home', 'llms.txt'); s = open(p, encoding='utf-8').read().rstrip()
    s += '\n\n## 상황별 말하기 40가지\n대답 예시, 말하는 순서, 2분 연습 방법이 있습니다.\n' + '\n'.join(f'- [{t[2]}]({site}talk/{t[0]}/): {" → ".join(T["P"][t[1]])}' for t in T['T']) + '\n'
    open(p, 'w', encoding='utf-8').write(s)
