"""사이트맵의 고친 날짜를 정직하게 적는 도구. 글이 실제로 바뀐 쪽만 날짜가 바뀐다.
글의 지문은 tools/seo_dates.json 에 남긴다. 체험 파일 번호(?v=)처럼 고객이 읽는 글이 아닌 것은 빼고 견준다."""
import datetime, hashlib, json, os, re
import seo
ROOT = seo.ROOT
F = os.path.join(ROOT, 'tools', 'seo_dates.json')


def today():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date().isoformat()


def finger(path):
    s = open(path, encoding='utf-8').read(); m = s[s.index('<main'):s.index('</main>')] if '<main' in s else s
    keep = re.sub(r'<(style|script)[^>]*>.*?</\1>', '', m, flags=re.S)
    head = ''.join(re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>', s))
    return hashlib.md5((head + re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', keep))).encode()).hexdigest()[:12]


def apply():
    old = json.load(open(F, encoding='utf-8')) if os.path.exists(F) else {}
    p = os.path.join(ROOT, 'home', 'sitemap.xml'); s = open(p, encoding='utf-8').read(); site = seo.CFG['site_url']; new = {}

    def one(m):
        u = m.group(1); k = u[len(site):]; h = finger(os.path.join(ROOT, 'home', k, 'index.html')); o = old.get(k)
        new[k] = o if o and o[0] == h else [h, today()]
        return f'<loc>{u}</loc><lastmod>{new[k][1]}</lastmod>'
    s = re.sub(r'<loc>([^<]+)</loc><lastmod>[^<]*</lastmod>', one, s); open(p, 'w', encoding='utf-8').write(s)
    json.dump(new, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
