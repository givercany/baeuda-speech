#!/usr/bin/env python3
"""매주 새 연습(learn/weekly.json) 점검 · 오류가 있으면 종료코드 1.
한 묶음은 최대 12개. 화면에 나오는 글은 짧고 쉬워야 하고, 모든 항목에 출처와 근거 메모가 있어야 해요."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "learn", "weekly.json"), encoding="utf8")); E = []
CATS = "tense body mind talk rel stage logic voice pron interview work love persuade happy money rest".split()
BAD = r"장면|시제품|성공이란|포기하지|노력하면|연구에 따르면|교수|박사|논문|%|undefined|100퍼|완치|치료돼"
if len(D["items"]) > 12: E.append("12개가 넘어요")
seen = set()
for x in D["items"]:
    i = x.get("id", "?")
    if i in seen: E.append(f"{i} 같은 번호가 또 있어요")
    seen.add(i)
    for k in ("id", "ok", "c", "n", "t", "w", "L", "say", "key", "src", "why"):
        if k not in x: E.append(f"{i} {k} 없음")
    if x.get("c") not in CATS: E.append(f"{i} 분류가 달라요")
    if len(x.get("w", [])) != 3: E.append(f"{i} 왜·효과·행동 세 줄이 아니에요")
    if not 2 <= len(x.get("L", [])) <= 5: E.append(f"{i} 단계는 2~5개")
    if not any(re.search("말해|읽|물어", s) for s in x.get("L", [])): E.append(f"{i} 소리 내어 말하는 단계가 없어요")
    for t, n in [(x["n"], 14), (x["t"], 30), (x["say"], 60), (x["key"], 34)] + [(w, 42) for w in x["w"]] + [(s, 62) for s in x["L"]]:
        if len(t) > n: E.append(f"{i} 너무 길어요({len(t)}/{n}): {t}")
        if re.search(BAD, t): E.append(f"{i} 쓰지 않는 말: {t}")
    if not x.get("src") or not all(s.startswith("https://") for s in x["src"]): E.append(f"{i} 출처 주소가 없어요")
    if len(x.get("why", "")) < 20: E.append(f"{i} 근거 메모가 없어요")
print("\n".join("✗ " + e for e in E) or f"✓ 새 연습 {len(D['items'])}개 · 오류 0건 · 고객에게 보이는 것 {sum(1 for x in D['items'] if x['ok'])}개")
sys.exit(1 if E else 0)
