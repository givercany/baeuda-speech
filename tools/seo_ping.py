#!/usr/bin/env python3
"""배포된 홈페이지가 잘 열리는지 보고, 오늘 바뀐 쪽을 네이버와 빙에 알린다(IndexNow). GitHub에서 배포가 끝날 때와 매일 한 번 돈다.
알림은 '바뀌었으니 다시 봐 달라'는 뜻이고, 검색에 꼭 나온다는 약속은 아니다. 구글과 다음은 이 방법을 쓰지 않는다."""
import datetime, json, re, sys, time, urllib.error, urllib.request
SITE = 'https://givercany.github.io/baeuda-speech/home/'
KEY = 'b7e41c0d95f24a6e8c3a1f60d2795be8'
UA = {'User-Agent': 'baeuda-seo-check/1.0'}
TO = ['https://searchadvisor.naver.com/indexnow', 'https://www.bing.com/indexnow']


def get(u):
    for n in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r: return r.status, r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e: code = e.code
        except Exception as e: code = str(e)
        time.sleep(5)
    return code, ''


st, xml = get(f'{SITE}sitemap.xml?t={int(time.time())}'); bad = []
L = re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>', xml)
if not L: print('사이트맵을 읽지 못했습니다', st); sys.exit(1)
for u, _ in L:
    c, h = get(u)
    if c != 200 or f'<link rel="canonical" href="{u}">' not in h or 'noindex' in h: bad.append((u, c))
print(f'열어 본 쪽 {len(L)}개, 이상 {len(bad)}개', *bad, sep='\n')
if get(f'{SITE}{KEY}.txt')[1].strip() != KEY: print('열쇠 파일이 아직 없습니다'); sys.exit(1)
day = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date(); near = {day.isoformat(), (day - datetime.timedelta(days=1)).isoformat()}
new = [u for u, d in L if d in near] if '--all' not in sys.argv else [u for u, _ in L]
print(f'오늘과 어제 바뀐 쪽 {len(new)}개')
if new:
    b = json.dumps({'host': 'givercany.github.io', 'key': KEY, 'keyLocation': f'{SITE}{KEY}.txt', 'urlList': new}).encode()
    for t in TO:
        try:
            with urllib.request.urlopen(urllib.request.Request(t, data=b, headers={**UA, 'Content-Type': 'application/json; charset=utf-8'}), timeout=60) as r: print(t, r.status, '받음')
        except urllib.error.HTTPError as e: print(t, e.code, e.read()[:300].decode('utf-8', 'replace'))
        except Exception as e: print(t, e)
sys.exit(1 if bad else 0)
