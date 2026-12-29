#!/usr/bin/env python3
"""홈페이지(home/) 검색 점검. 하나라도 틀리면 종료 코드 1. 올리기 전에 꼭 돌립니다.
  python3 tools/build_home.py && python3 tools/seo_check.py"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seo
from build_talk import topics
ROOT = seo.ROOT; H = os.path.join(ROOT, 'home'); E = []; site = seo.CFG['site_url']
bad = lambda w, m: E.append(f'{w} · {m}')
rd = lambda p: open(p, encoding='utf-8').read()
pages = sorted(glob.glob(H + '/**/index.html', recursive=True)); T, D = {}, {}
for p in pages:
    k = os.path.relpath(os.path.dirname(p), H).replace('.', '', 1) if os.path.dirname(p) == H else os.path.relpath(os.path.dirname(p), H) + '/'
    s = rd(p); n = k or '홈'
    one = lambda rx: re.findall(rx, s, re.S)
    t, d, c = one(r'<title>(.*?)</title>'), one(r'<meta name="description" content="(.*?)"'), one(r'<link rel="canonical" href="(.*?)"')
    if len(t) != 1 or not 15 <= len(html.unescape(t[0])) <= 70: bad(n, f'제목 길이 {[len(x) for x in t]}')
    if len(d) != 1 or not 50 <= len(html.unescape(d[0])) <= 180: bad(n, f'설명 길이 {[len(x) for x in d]}')
    if c != [site + k]: bad(n, f'대표 주소 {c}')
    if len(one(r'<h1[ >]')) != 1: bad(n, 'h1은 하나여야 함')
    if 'noindex' in s: bad(n, '검색 막음이 들어 있음')
    if '배우다스피치' not in s or 'naver.me/' not in s and '#apply' not in s: bad(n, '이름이나 상담 연결이 없음')
    for x, m in ((t, T), (d, D)):
        if x: m.setdefault(x[0], []).append(n)
    for j in one(r'<script type="application/ld\+json">(.*?)</script>'):
        try: json.loads(j)
        except ValueError as e: bad(n, f'검색 정보 글자 오류 {e}')
    for i in one(r'<img [^>]*>'):
        if ' alt=' not in i: bad(n, '사진 설명 없음 ' + i[:60])
    ids = set(one(r' id="([^"]+)"'))
    for h in one(r'(?:href|src|poster)="([^"]+)"'):
        if re.match(r'https?:|//|data:|mailto:|\{\{', h): continue
        a, _, f = h.partition('#'); a = a.split('?')[0]
        q = os.path.normpath(os.path.join(os.path.dirname(p), a)) if a else p
        if os.path.isdir(q): q = os.path.join(q, 'index.html')
        if not os.path.exists(q): bad(n, '없는 주소 ' + h)
        elif f and f' id="{f}"' not in rd(q): bad(n, '없는 자리 ' + h)
    v = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', '', s, flags=re.S)))
    for w in ('undefined', 'NaN', '{{', '합격률', '합격 보장', '부가세 포함', '1위', '최고의 학원', '제주 최초', '제주 유일'):
        if w in v: bad(n, f'쓰면 안 되는 말 "{w}"')
for m, w in ((T, '제목'), (D, '설명')):
    for x, L in m.items():
        if len(L) > 1: bad(', '.join(L), f'{w}이 서로 같음')
loc = set(re.findall(r'<loc>(.*?)</loc>', rd(H + '/sitemap.xml'))); want = {site + (os.path.relpath(os.path.dirname(p), H) + '/' if os.path.dirname(p) != H else '') for p in pages}
if loc != want: bad('사이트맵', f'빠짐 {sorted(want - loc)} 남음 {sorted(loc - want)}')
if re.search(r'<lastmod></lastmod>', rd(H + '/sitemap.xml')): bad('사이트맵', '빈 날짜')
# 상황별 깊은 내용
dp = json.loads(rd(os.path.join(ROOT, 'source', 'home-canvas', 'deep.json'))); ids = {t[0] for t in topics()['T']}; seen = {}
for i, d in dp.items():
    n = 'deep ' + i
    if i not in ids or set(d) != {'d', 'ways', 'no', 'qa'}: bad(n, '번호나 칸 이름'); continue
    if not re.match(r'^20\d\d-\d\d-\d\d$', d['d']) or not 2 <= len(d['ways']) <= 3 or len(d['no']) != 2 or not 2 <= len(d['qa']) <= 4: bad(n, '칸 수'); continue
    for x in [y for w in d['ways'] for y in w] + d['no'] + [y for q in d['qa'] for y in q]:
        if not x.strip() or len(x) > 130: bad(n, f'길이 {len(x)} · {x[:30]}')
        if len(x) > 24 and x in seen: bad(n, f'{seen[x]}와 같은 글 · {x[:30]}')
        if re.search(r'연구|논문|교수|[0-9]%|<|>', x): bad(n, f'연구 이름, 비율, 기호는 쓰지 않음 · {x[:30]}')
        seen[x] = i
    if any(not q[0].rstrip().endswith(('?', '.')) for q in d['qa']): bad(n, '질문 끝')
print(f'쪽 {len(pages)}개, 깊은 내용 {len(dp)}/40')
print('\n'.join(E) if E else '통과'); sys.exit(1 if E else 0)
