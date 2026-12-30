"""홈페이지 검색 노출(SEO) 정보를 만들어 넣는 도구.

build_home.py가 끝에 apply()를 부릅니다. 직접 실행도 됩니다.
  python3 tools/seo.py          # home/index.html 에 SEO 정보 다시 넣기 + sitemap 갱신

바꾸는 곳은 tools/seo_config.json 한 군데입니다.
  site_url            : 홈페이지 주소 (나중에 내 도메인을 연결하면 여기만 바꾸세요)
  naver_verification  : 네이버 서치어드바이저 소유확인 코드(content 값)
  google_verification : 구글 서치콘솔 소유확인 코드(content 값)
  naver_analytics_id  : 네이버 애널리틱스 사이트 ID
"""
import json, re, html, datetime, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, 'tools', 'seo_config.json'), encoding='utf-8'))

TITLE = '제주 스피치 학원 배우다스피치 | 면접 스피치·발표 불안·말하기 1:1 수업'
DESC = ('제주시 연삼로 배우다 스피치 스튜디오. 면접 스피치·발표 불안·말하기를 몸·마음·말 3단계로 코칭합니다. '
        '1:1 개인 레슨과 5주 단체 클래스, 기업·공공기관 출강. 첫 수업 후 불만족 시 100% 환불, 매달 3명 무료 체험 상담.')
KEYWORDS = ('제주 스피치 학원, 제주도 스피치 학원, 제주 면접 스피치, 제주 면접 컨설팅, 제주 발표 불안, '
            '제주 말하기 수업, 제주 1:1 스피치, 제주 스피치 단체 클래스, 제주 스피치 커리큘럼, 제주 소통 강의, 제주 웅변학원, '
            '제주 스피치 강의, 제주도 스피치 강의, 제주 면접 강의, 제주 기업 강의, 제주 공공기관 강의, 제주 스피치 강사, '
            '배우다스피치, 배우다 스피치 스튜디오')
OG_TITLE = '제주 스피치 학원 배우다스피치 — 말하기 전에, 몸부터'
OG_DESC = '몸·마음·말 3단계로 떨림을 줄이고 원하는 삶에 가까워지는 제주 스피치 코칭. 매달 3명 무료 체험 상담.'
PLACE = 'https://m.place.naver.com/place/2004998477'


def esc(t):
    return html.escape(t, quote=True)


def faq_from_body(h):
    out = []
    for m in re.finditer(r'<details class="qa"><summary>(.*?)</summary><p>(.*?)</p></details>', h, re.S):
        q = re.sub(r'<[^>]+>', '', m.group(1)).strip()
        q = re.sub(r'^Q', '', q).strip()
        a = re.sub(r'<br\s*/?>', ' ', m.group(2))
        a = re.sub(r'<[^>]+>', '', a)
        a = html.unescape(re.sub(r'\s+', ' ', a)).strip()
        out.append({'@type': 'Question', 'name': html.unescape(q),
                    'acceptedAnswer': {'@type': 'Answer', 'text': a}})
    return out


def offers():
    def o(name, price, desc):
        return {'@type': 'Offer', 'priceCurrency': 'KRW', 'price': str(price), 'description': desc,
                'itemOffered': {'@type': 'Service', 'name': name}}
    return [
        o('1:1 맞춤 개인 레슨 1시간', 100000, '부가세 10% 별도'),
        o('1:1 원데이 클래스 3시간', 300000, '하루 3시간 · 1달 온라인 훈련 프로그램 이용권 제공 · 부가세 10% 별도'),
        o('1:1 맞춤 개인 레슨 4시간', 380000, '1달 온라인 훈련 프로그램 이용권 제공 · 부가세 10% 별도'),
        o('1:1 맞춤 개인 레슨 10시간', 900000, '3단계 완주 과정 · 3개월 온라인 훈련 프로그램 이용권 제공 · 부가세 10% 별도'),
        o('1:1 맞춤 개인 레슨 30시간', 2600000, '1년 온라인 훈련 프로그램 이용권 제공 · 부가세 10% 별도'),
        o('단체 클래스 5주 과정', 500000, '개강 2주 전 신청 시 5% 할인(47.5만 원) · 2개월 온라인 훈련 프로그램 이용권 제공 · 부가세 10% 별도'),
    ]


def jsonld(h):
    url = CFG['site_url']
    img = url + 'img/og.jpg'
    graph = [
        {
            '@type': ['LocalBusiness', 'EducationalOrganization'],
            '@id': url + '#org',
            'name': '배우다스피치',
            'alternateName': ['배우다 스피치 스튜디오', '제주 배우다스피치'],
            'description': '제주 스피치 학원. 면접 스피치·발표 불안·말하기·소통을 몸·마음·말 3단계로 코칭하고, 제주 기업·공공기관·학교로 스피치·소통·면접 강의를 나갑니다.',
            'url': url,
            'image': img,
            'address': {'@type': 'PostalAddress', 'streetAddress': '연삼로 379 지하 1층',
                        'addressLocality': '제주시', 'addressRegion': '제주특별자치도', 'addressCountry': 'KR'},
            'areaServed': [{'@type': 'AdministrativeArea', 'name': '제주특별자치도'}],
            'founder': {'@type': 'Person', 'name': '서원', 'alternateName': '현모양처', 'jobTitle': '스피치 디렉터'},
            'knowsAbout': ['면접 스피치', '발표 불안', '말하기', '소통', '몸·마음·말 코칭', '기업 스피치 강의', '공공기관 소통 강의', '면접 강의'],
            'sameAs': [PLACE],
            'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': '수업 과정과 수강료', 'itemListElement': offers()},
        },
        {'@type': 'WebSite', '@id': url + '#website', 'url': url, 'name': '제주 스피치 학원 배우다스피치',
         'inLanguage': 'ko-KR', 'publisher': {'@id': url + '#org'}},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': TITLE, 'description': DESC,
         'inLanguage': 'ko-KR', 'isPartOf': {'@id': url + '#website'}, 'about': {'@id': url + '#org'},
         'primaryImageOfPage': {'@type': 'ImageObject', 'url': img}},
    ]
    weeks = re.findall(r'<div class="cur-n">(.*?)<b>(.*?)</b></div><div><p class="cur-q">(.*?)</p><p class="cur-d">(.*?)</p>', h, re.S)
    if weeks:
        clean = lambda x: html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<br\s*/?>', ', ', x))).strip()
        graph.append({
            '@type': 'Course', '@id': url + '#group-class', 'name': '배우다스피치 단체 클래스 5주 과정',
            'description': '사람 앞에서 말하는 연습을 실제로 해 보는 5주 과정. 몸·마음·말 순서로 주 1회 진행합니다.',
            'provider': {'@id': url + '#org'}, 'inLanguage': 'ko',
            'hasCourseInstance': {'@type': 'CourseInstance', 'courseMode': 'Onsite', 'courseWorkload': 'PT2H',
                                  'location': {'@type': 'Place', 'name': '배우다 스피치 스튜디오', 'address': '제주시 연삼로 379 지하 1층'}},
            'offers': {'@type': 'Offer', 'category': 'Paid', 'priceCurrency': 'KRW', 'price': '500000'},
            'syllabusSections': [{'@type': 'Syllabus', 'name': clean(n) + ' · ' + clean(b), 'description': clean(q).strip('"') + ' → ' + clean(d)} for n, b, q, d in weeks],
        })
    faq = faq_from_body(h)
    if faq:
        graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': faq})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))


def head_block(h):
    url = CFG['site_url']
    img = url + 'img/og.jpg'
    L = [
        f'<title>{esc(TITLE)}</title>',
        f'<meta name="description" content="{esc(DESC)}">',
        f'<meta name="keywords" content="{esc(KEYWORDS)}">',
        '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
        f'<link rel="canonical" href="{url}">',
        '<meta name="geo.region" content="KR-49">',
        '<meta name="geo.placename" content="제주시">',
        '<meta property="og:locale" content="ko_KR">',
        '<meta property="og:site_name" content="배우다스피치">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:title" content="{esc(OG_TITLE)}">',
        f'<meta property="og:description" content="{esc(OG_DESC)}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="제주 스피치 학원 배우다스피치 수업 모습">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(OG_TITLE)}">',
        f'<meta name="twitter:description" content="{esc(OG_DESC)}">',
        f'<meta name="twitter:image" content="{img}">',
    ]
    if CFG.get('naver_verification'):
        L.append(f'<meta name="naver-site-verification" content="{esc(CFG["naver_verification"])}">')
    if CFG.get('google_verification'):
        L.append(f'<meta name="google-site-verification" content="{esc(CFG["google_verification"])}">')
    if CFG.get('bing_verification'):
        L.append(f'<meta name="msvalidate.01" content="{esc(CFG["bing_verification"])}">')
    L.append('<link rel="alternate" type="text/plain" href="%sllms.txt" title="AI 검색용 요약">' % url)
    L.append('<script type="application/ld+json">' + jsonld(h) + '</script>')
    if CFG.get('naver_analytics_id'):
        L.append('<script src="//wcs.naver.net/wcslog.js"></script>')
        L.append('<script>if(!wcs_add)var wcs_add={};wcs_add["wa"]="%s";if(window.wcs){wcs_do();}</script>' % CFG['naver_analytics_id'])
    return '\n'.join(L) + '\n'


def apply(h):
    # 1) head 안의 검색 정보 구간을 새로 만든다 (viewport 다음 ~ 첫 preconnect 앞)
    a = h.index('<meta name="viewport"')
    a = h.index('>', a) + 1
    b = h.index('<link rel="preconnect"')
    h = h[:a] + '\n' + head_block(h) + h[b:]
    # 2) 폰트 서버 미리 연결 (속도)
    if 'fonts.gstatic.com' not in h:
        h = h.replace('<link rel="preconnect" href="https://fonts.googleapis.com">',
                      '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>', 1)
    # 3) 본문을 <main>으로 감싼다 (검색엔진이 본문 영역을 알 수 있게)
    if '<main' not in h:
        h = h.replace('</header>\n', '</header>\n<main id="main">\n', 1)
        h = h.replace('<footer', '</main>\n<footer', 1)
    # 4) 부드럽게 나타나는 효과 (JS 없으면 그냥 보임)
    h = re.sub(r'<script>/\*RVJS\*/.*?</script>\n?', '', h, flags=re.S)
    h = h.replace('</body>', RVJS + '\n</body>', 1)
    return h


RVJS = '''<script>/*RVJS*/(function(){try{var d=document,r=d.documentElement;if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
function split(el){var w=d.createTreeWalker(el,NodeFilter.SHOW_TEXT),ns=[],n,k=0;while(n=w.nextNode())ns.push(n);ns.forEach(function(t){if(!t.nodeValue.trim()||t.parentNode.closest('.kicker'))return;var f=d.createDocumentFragment();t.nodeValue.split(/(\\s+)/).forEach(function(p){if(!p)return;if(/^\\s+$/.test(p)){f.appendChild(d.createTextNode(p));return}var s=d.createElement('span');s.className='rw';s.textContent=p;s.style.transitionDelay=Math.min(k++*70,700)+'ms';f.appendChild(s)});t.parentNode.replaceChild(f,t)});el.classList.add('hd')}
var hs=[].slice.call(d.querySelectorAll('h1,h2')).filter(function(h){return !h.closest('#try')});hs.forEach(split);
var els=[].slice.call(d.querySelectorAll('.sec>*,.card,.qa,.quiz,main>section>div>div>*')).filter(function(e){return !e.matches('h1,h2')});els.forEach(function(e){e.classList.add('rv');var i=Array.prototype.indexOf.call(e.parentNode.children,e);e.style.transitionDelay=Math.min(i,4)*70+'ms'});r.classList.add('rvjs');
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:0.05});
els.concat(hs).forEach(function(e){io.observe(e)});setTimeout(function(){els.concat(hs).forEach(function(e){e.classList.add('in')})},6000)}catch(e){}})();
(function(){try{var d=document,b=d.createElement('div');b.id='pbar';d.body.appendChild(b);var ls=[].slice.call(d.querySelectorAll('.hnav,.mnav a')),secs=['find','program','class','review','price','interview','lecture','qa','apply'].map(function(i){return d.getElementById(i)}).filter(Boolean),cur=null,tk=0;
function up(){tk=0;var m=d.documentElement.scrollHeight-innerHeight;b.style.transform='scaleX('+(m>0?Math.min(1,scrollY/m):0)+')';var y=innerHeight*.4,c='';secs.forEach(function(s){if(s.getBoundingClientRect().top<=y)c=s.id});if(c!==cur){cur=c;ls.forEach(function(a){var on=a.getAttribute('href')==='#'+c;a.classList.toggle('on',on);var p=a.parentNode;if(on&&p.classList.contains('mnav'))p.scrollLeft=a.offsetLeft-(p.clientWidth-a.offsetWidth)/2})}}
addEventListener('scroll',function(){if(!tk){tk=1;requestAnimationFrame(up)}},{passive:true});addEventListener('resize',up);up()}catch(e){}})();
(function(){try{var d=document,ns=[].slice.call(d.querySelectorAll('[data-count]'));if(!ns.length||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion:reduce)').matches)return;var io=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;io.unobserve(x.target);var el=x.target,v=el.getAttribute('data-count'),to=parseFloat(v),dec=(v.split('.')[1]||'').length,t0=0;function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1300),e=1-Math.pow(1-p,3);el.textContent=(to*e).toFixed(dec);if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)})},{threshold:.4});ns.forEach(function(n){io.observe(n)})}catch(e){}})();</script>'''


def write_sitemap():
    today = datetime.date.today().isoformat()
    url = CFG['site_url']
    imgs = ''
    try:
        h = open(os.path.join(ROOT, 'home', 'index.html'), encoding='utf-8').read()
        seen = []
        for m in re.finditer(r'<img[^>]*>', h):
            src = re.search(r'src="(img/[^"]+)"', m.group(0)); alt = re.search(r'alt="([^"]*)"', m.group(0))
            if src and src.group(1) not in seen:
                seen.append(src.group(1))
                imgs += f'    <image:image><image:loc>{url}{src.group(1)}</image:loc>' + (f'<image:title>{esc(alt.group(1))}</image:title>' if alt and alt.group(1) else '') + '</image:image>\n'
    except Exception:
        pass
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
           f'  <url>\n    <loc>{url}</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority>\n{imgs}  </url>\n'
           f'  <url>\n    <loc>{url}lecture/</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq><priority>0.9</priority>\n  </url>\n'
           '</urlset>\n')
    open(os.path.join(ROOT, 'home', 'sitemap.xml'), 'w', encoding='utf-8').write(xml)


AI_BOTS = ['Googlebot', 'Bingbot', 'Yeti', 'Daumoa', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User',
           'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Google-Extended', 'Applebot']


def write_robots_llms():
    url = CFG['site_url']
    r = ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in AI_BOTS)
    r += f'User-agent: *\nAllow: /\n\nSitemap: {url}sitemap.xml\n'
    if CFG.get('daum_pin'):
        r += f"#DaumWebMasterTool:{CFG['daum_pin']}:{url}\n"
    open(os.path.join(ROOT, 'home', 'robots.txt'), 'w', encoding='utf-8').write(r)
    l = f'''# 배우다스피치 (제주 스피치 학원)

> 제주시 연삼로에 있는 스피치 학원입니다. 면접 스피치, 발표 불안, 소통 코칭을 몸·마음·말 3요소로 가르칩니다. 대표 서원은 프로 배우 출신이며 현직 행사 MC입니다.

## 만든 이유와 믿음
누구나 자신의 생각과 감정을 편안하게 표현하고, 서로를 이해하며, 자신의 인생을 주도적으로 살아갈 수 있도록 돕기 위해 존재합니다.
- 사람은 변화할 수 있습니다.
- 모든 사람에게는 자기만의 이야기가 있습니다.
- 실수할 수 있는 환경에서 새로운 시도가 가능해집니다.
- 좋은 소통은 자신과 상대방을 함께 존중하는 데서 시작합니다.
- 말하기를 배우는 과정에서 자신을 더 깊이 이해할 수 있습니다.
- 배운 것은 실제 삶에서 사용할 수 있어야 합니다.

## 핵심 정보
- 위치: 제주시 연삼로 379 지하 1층 배우다스피치 스튜디오 (주차: 근처 갓길 또는 공영주차장)
- 수업: 개인 레슨(1시간 10만 원, 4시간 38만 원, 10시간 90만 원, 30시간 260만 원), 단체 클래스(5주 과정, 50만 원), 1:1 원데이 클래스(하루 3시간, 30만 원)
- 단체 클래스 5주 흐름: 1주 몸(긴장 낮추기) → 2주 마음(첫 문장 끝까지) → 3주 말(결론·이유·예시) → 4주 대화·관계(공감·부탁·거절) → 5주 실전 무대
- 수강료는 부가세 10% 별도입니다.
- 첫 수업 후 불만족 시 100% 환불합니다.
- 출강: 제주도 기업·공공기관·학교 대상 스피치 강의, 소통 강의, 면접 강의, 청소년 말하기 강의
- 출강 이력: 2026 제주청 성과관리 소통 워크숍, 2026 제주 소통협력주간(제주소통협력센터), 미래엔 CS본부 워크숍, 부산 수영구 '최고의 강연' 강사
- 내 고민 풀기: 말하기 고민 16가지에서 하나를 고르면 몸·마음·말 중 먼저 막히는 곳을 찾고, 1분 훈련을 한 뒤 다시 잽니다. 그대로면 다른 훈련으로 바꾸고, 7일 계획으로 이어 갑니다. 신청 없이 무료입니다.
- 2분 말하기 체험: 홈페이지에서 신청 없이 무료로 할 수 있습니다. 상황 40가지에서 고르거나 내 상황을 직접 적고, 내 이야기로 대답을 만듭니다. 숨 고르기와 말하는 순서를 연습한 뒤 처음 목소리와 나중 목소리를 비교해 듣습니다. 녹음은 이용자 기기 안에만 있습니다.
- 상담 신청: 홈페이지의 '상담 신청하기' 버튼(네이버 폼)

## 주요 페이지
- [홈페이지 전체 안내]({url}): 수업 소개, 수강료, 후기, 자주 묻는 질문, 상담 신청
- [기업·공공기관 출강 안내]({url}lecture/): 강의 주제, 강의한 곳, 진행 방식, 문의
- [사이트맵]({url}sitemap.xml)

## 자주 받는 질문
- 어떤 사람에게 맞나요? 발표·면접에서 떨리거나 말이 안 나오는 분, 대화가 어색한 분
- 어떻게 가르치나요? 몸(긴장·자세) → 마음(감정) → 말(표현) 순서로 안정화, 강화, 해방 3단계로 진행합니다.
- 자세한 가격과 답변은 홈페이지의 수강료·자주 묻는 질문 섹션을 확인하세요.
'''
    open(os.path.join(ROOT, 'home', 'llms.txt'), 'w', encoding='utf-8').write(l)


if __name__ == '__main__':
    p = os.path.join(ROOT, 'home', 'index.html')
    h = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(apply(h))
    write_sitemap()
    write_robots_llms()
    print('seo applied')
