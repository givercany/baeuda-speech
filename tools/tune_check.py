#!/usr/bin/env python3
"""고객 의견으로 배운 것(learn/tune.json) 점검 · 오류가 있으면 종료코드 1.
이 파일은 매주 저절로 바뀌어요. 그래서 바꿀 수 있는 것을 네 가지로 좁혀요.
 say  고객이 쓰는 말 → 고민 찾기가 알아듣게 (연습 이름마다 문장)
 up   도움이 됐다는 연습 → 이어 하기에서 먼저
 down 많이 어려워한 연습 → 이어 하기에서 나중에
 news 의견 덕분에 바뀐 것 한 줄 → 의견을 보낸 뒤 보여요"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "learn", "tune.json")
D = json.load(open(F, encoding="utf8")); H = open(os.path.join(ROOT, "new.html"), encoding="utf8").read(); E = []
KEYS = set(re.findall(r'[{,]"?k"?:"([a-zA-Z0-9_]+)"', H))
BAD = r"장면|시제품|성공이란|포기하지|노력하면|연구|교수|박사|논문|%|undefined|완치|치료|100퍼|10배|죽|자살|자해"
PII = r"\d{3,}|@|http|www|씨(?=[가-힣 ]|$)|님(?=[가-힣 ]|$)|대학교|고등학교|주식회사"
if set(D) != {"v", "on", "say", "up", "down", "news"}: E.append("칸 이름이 달라요 " + str(sorted(D)))
if D.get("v") != 1 or not re.fullmatch(r"\d{4}-\d\d-\d\d", D.get("on", "")): E.append("v 나 날짜가 틀려요")
if os.path.getsize(F) > 40000: E.append("파일이 너무 커요")
n = 0
for k, L in D["say"].items():
    if k not in KEYS: E.append("없는 연습 " + k)
    for t in L:
        n += 1
        if not isinstance(t, str) or not 5 <= len(t) <= 40 or not re.fullmatch(r"[가-힣a-zA-Z0-9 ,.!?‘’“”]+", t): E.append(f"{k} 글이 이상해요: {t}")
        elif re.search(PII, t) or re.search(r"죽|자살|자해", t): E.append(f"{k} 넣지 않는 글: {t}")
    if len(set(L)) != len(L): E.append(k + " 같은 글이 두 번")
if n > 400: E.append("찾는 말은 400개까지")
for f in ("up", "down"):
    if len(D[f]) > 20 or len(set(D[f])) != len(D[f]): E.append(f + " 는 겹치지 않게 20개까지")
    E += [f"{f} 없는 연습 {k}" for k in D[f] if k not in KEYS]
if set(D["up"]) & set(D["down"]): E.append("up 과 down 에 같은 연습")
if len(D["news"]) > 5: E.append("news 는 5개까지")
for x in D["news"]:
    if set(x) != {"d", "t"} or not re.fullmatch(r"\d{4}-\d\d-\d\d", x["d"]) or not 6 <= len(x["t"]) <= 40: E.append("news 모양 " + str(x))
    elif re.search(BAD, x["t"]) or re.search(PII, x["t"]) or not x["t"].endswith("요"): E.append("news 말 " + x["t"])
print("\n".join("✗ " + e for e in E) or f"✓ 배운 것 · 찾는 말 {n}개, 먼저 {len(D['up'])}, 나중 {len(D['down'])}, 바뀐 것 {len(D['news'])} · 오류 0건")
sys.exit(1 if E else 0)
