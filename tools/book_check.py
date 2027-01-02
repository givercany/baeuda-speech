#!/usr/bin/env python3
"""책과 앱의 통일 기준 점검. 쓰는 법: python3 tools/book_check.py learn/book.json  (오류가 있으면 종료코드 1)"""
import json, re, sys
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "learn/book.json", encoding="utf8")); E = []
KEYS = ["no", "part", "name", "me", "why", "how", "body", "mind", "talk", "say", "act", "key", "app"]
MAX = dict(name=14, me=30, why=42, how=42, body=62, mind=62, talk=62, say=60, act=62, key=34)
PARTS = ["몸이 굳을 때", "머리가 하얘질 때", "말이 밋밋할 때", "회사에서 말할 때", "앞에 나설 때", "사람과 마주할 때"]
STEPS = [["나만 그래?", "빨간불", ["me", "why"]], ["너도 돼", "노란불", ["how", "body", "mind", "talk"]], ["나도 돼!", "초록불", ["say", "act", "key"]]]
BAD = r"장면|시제품|성공이란|포기하지|노력하면|연구에 따르면|교수|박사|논문|%|100퍼|완치|치료돼|안정화|강화|해방|3초 보기|3줄 켜기|3분 연습|셋 다 초록불|undefined"
if D.get("steps") != STEPS: E.append("세 걸음의 이름, 신호, 칸 순서가 기준과 달라요")
if D.get("parts") != PARTS: E.append("여섯 부의 이름이나 순서가 달라요")
L = D.get("items", [])
if [x.get("no") for x in L] != list(range(1, 31)): E.append("1장부터 30장까지 차례대로 있어야 해요")
for x in L:
    n = f"{x.get('no')}장"
    if list(x) != KEYS: E.append(f"{n} 칸이 빠졌거나 순서가 달라요"); continue
    if x["part"] != (x["no"] - 1) // 5 + 1: E.append(f"{n} 부가 달라요")
    for k, m in MAX.items():
        v = x[k]
        if not v.strip(): E.append(f"{n} {k} 비어 있음")
        if len(v) > m: E.append(f"{n} {k} 너무 길어요({len(v)}/{m}): {v}")
        if re.search(BAD, v): E.append(f"{n} {k} 쓰지 않는 말: {v}")
    if not re.search("말해|물어|읽어|덜어", x["talk"]): E.append(f"{n} 말 칸에 소리 내는 일이 없어요")
    if not re.search("말해|읽어|말하|말을|물어", x["act"]): E.append(f"{n} 행동 칸에 소리 내는 일이 없어요")
    if re.search("말해요|말해 봐", x["body"]): E.append(f"{n} 몸 칸에 말하기가 들어 있어요")
for k in ("body", "mind", "say", "key"):
    v = [x.get(k) for x in L]
    if len(set(v)) != len(v): E.append(f"{k} 칸에 똑같은 글이 두 번 나와요")
print("\n".join("✗ " + e for e in E) or f"✓ {len(L)}장 · 세 걸음 · 오류 0건"); sys.exit(1 if E else 0)
