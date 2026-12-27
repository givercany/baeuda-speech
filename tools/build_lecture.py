"""출강 안내 페이지(home/lecture/index.html)를 만드는 도구. build_home.py 끝에서 자동으로 불립니다.
글은 source/lecture/body.html 에서 고칩니다. 글꼴·색·크기는 홈페이지 스타일을 그대로 씁니다."""
import re, json, os, html
import seo
import inquiry
ROOT = seo.ROOT
FORM = 'https://naver.me/Gxr9Xw2q'
TITLE = '제주 기업·공공기관 강의 | 스피치·소통·면접 강사 서원 (배우다스피치)'
DESC = ('제주도 기업, 공공기관, 학교로 찾아가는 스피치 강의·소통 강의·면접 강의. '
        '제주청 소통 워크숍, 제주 소통협력주간, 미래엔 CS본부 워크숍을 진행한 서원 강사가 직접 강의합니다.')
KW = '제주 스피치 강의, 제주도 스피치 강의, 제주 소통 강의, 제주 면접 강의, 제주 기업 강의, 제주 공공기관 강의, 제주 스피치 강사, 제주 소통 강사, 제주 기업 출강, 제주 직원 교육'
CSS = '''
.lhero{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:48px;align-items:center;padding-top:56px;padding-bottom:72px}
.lhero img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:20px;display:block}
.pg h1.lh1{font-size:clamp(35px,5vw,54px)}
.stgs.two{grid-template-columns:repeat(2,minmax(0,1fr))}
h3.ttl{margin:0 0 4px}
.lph{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 20px;margin-top:32px}.lph figure{margin:0}
.lph img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:16px;display:block}.lph figcaption{margin-top:8px;font-weight:700}
.lflow{list-style:none;margin:0;padding:0;border-top:2px solid var(--ink)}.lflow li{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:16px 0;border-bottom:1px solid var(--line)}.lflow b{color:var(--point);font-weight:800}
.lteach{display:grid;grid-template-columns:300px minmax(0,1fr);gap:48px;align-items:center}.lteach img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;object-position:center 25%;border-radius:20px;display:block}
@media(max-width:900px){.stgs.two{grid-template-columns:1fr}}
@media(max-width:700px){.lhero,.lteach{grid-template-columns:1fr;gap:32px}.lhero{padding-top:36px}.lph{grid-template-columns:1fr}.tophd{top:0!important}}#ask{scroll-margin-top:72px!important}
'''


def build():
    site = seo.CFG['site_url']; url = site + 'lecture/'
    home = open(os.path.join(ROOT, 'home', 'index.html'), encoding='utf-8').read()
    fonts = home[home.index('<link rel="preconnect"'):home.index('<style')]
    style = home[home.index('<style>') + 7:home.index('</style>')]
    body = open(os.path.join(ROOT, 'source', 'lecture', 'body.html'), encoding='utf-8').read().replace('{{inquiry}}', inquiry.build('[출장 강의 문의]', [('필요한 강의', 'many', ['스피치 강의', '소통 강의', '면접 강의', '청소년 강의', '아직 몰라요']), ('참여 인원', 'one', ['20명까지', '21~50명', '51~100명', '100명 넘게']), ('기관·회사 이름', 'text', '예: 제주○○센터'), ('원하는 날짜와 장소', 'text', '예: 3월 둘째 주, 제주시')], FORM, '출장 강의 문의')).replace('{{form}}', FORM)
    services = [re.sub(r'<[^>]+>', '', x) for x in re.findall(r'<h3 class="ttl">(.*?)</h3>', body)]
    subs = re.findall(r'<p class="stg-s">(.*?)</p>', body)
    graph = [
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': TITLE, 'description': DESC, 'inLanguage': 'ko-KR',
         'isPartOf': {'@id': site + '#website'}, 'about': {'@id': site + '#org'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '배우다스피치', 'item': site},
            {'@type': 'ListItem', 'position': 2, 'name': '기업·공공기관 출강', 'item': url}]},
        {'@type': ['LocalBusiness', 'EducationalOrganization'], '@id': site + '#org', 'name': '배우다스피치', 'url': site, 'image': site + 'img/og.jpg',
         'address': {'@type': 'PostalAddress', 'streetAddress': '연삼로 379 지하 1층', 'addressLocality': '제주시',
                     'addressRegion': '제주특별자치도', 'addressCountry': 'KR'}},
    ] + [{'@type': 'Service', 'name': '제주 ' + n + ' 출강', 'serviceType': n, 'description': d, 'provider': {'@id': site + '#org'},
          'areaServed': {'@type': 'AdministrativeArea', 'name': '제주특별자치도'},
          'audience': {'@type': 'Audience', 'audienceType': '기업, 공공기관, 학교'}} for n, d in zip(services, subs)]
    graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': seo.faq_from_body(body)})
    img = site + 'img/kindness-lecture.jpg'; e = seo.esc
    ver = ''.join(f'<meta name="{n}" content="{e(seo.CFG[k])}">\n' for n, k in
                  [('naver-site-verification', 'naver_verification'), ('google-site-verification', 'google_verification'), ('msvalidate.01', 'bing_verification')] if seo.CFG.get(k))
    naid = seo.CFG.get('naver_analytics_id')
    ana = ('<script src="//wcs.naver.net/wcslog.js"></script>\n<script>if(!wcs_add)var wcs_add={};wcs_add["wa"]="%s";if(window.wcs){wcs_do();}</script>\n' % naid) if naid else ''
    out = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="keywords" content="{e(KW)}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{url}">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="배우다스피치">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
{ver}<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))}</script>
{ana}{fonts}<style>{style}{CSS}{inquiry.CSS}</style>
</head>
<body>
<div class="pg" style="font-family:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Noto Sans KR','Malgun Gothic',sans-serif;-webkit-font-smoothing:antialiased">
<header class="tophd" style="position:sticky;top:0;z-index:20;background:#FAF6F0;border-bottom:1px solid #E2D3C0"><div style="max-width:1080px;margin:0 auto;padding:14px 24px;display:flex;gap:16px;align-items:center;justify-content:space-between"><a href="../" style="font-weight:900;font-size:24px;color:#241E1A;text-decoration:none">배우다스피치</a><a href="#ask" class="btn btn-main" style="min-height:46px;padding:0 20px;white-space:nowrap">출장 강의 문의</a></div></header>
<main id="main">
{body}</main>
<footer style="max-width:1080px;margin:0 auto;padding:32px 24px;font-size:15px;color:#5F534A"><b style="color:#241E1A">배우다스피치</b><br>대표 서원<br>제주시 연삼로 379 지하 1층<br><a href="../" class="tofind" style="margin-top:14px">개인 수업과 단체 클래스 보기</a></footer>
</div>
</body>
</html>
'''
    os.makedirs(os.path.join(ROOT, 'home', 'lecture'), exist_ok=True)
    open(os.path.join(ROOT, 'home', 'lecture', 'index.html'), 'w', encoding='utf-8').write(out)
