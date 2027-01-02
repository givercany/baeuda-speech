#!/usr/bin/env python3
"""떠올릴 말과 매일 하는 세 가지 점검. 쓰는 법: python3 tools/cue_check.py  (오류가 있으면 종료코드 1)"""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = json.load(open(os.path.join(R, "learn/cue.json"), encoding="utf8")); E = []
I, L = D["items"], D["r"]
BAD = r"장면|시제품|성공이란|포기하지|노력하면|연구|교수|박사|논문|%|퍼센트|100퍼|완치|치료|참아|참기|undefined|:"
if list(I) != [str(n) for n in range(1, 31)] + ["r1", "r2", "r3"]: E.append("1장부터 30장과 매일 셋이 차례대로 있어야 해요")
for n, x in I.items():
    if len(x["c"]) != 3 or len(set(x["c"])) != 3: E.append(f"{n} 떠올릴 말은 몸, 마음, 말 셋이어야 해요")
    if len(x["w"]) != 3 or len(set(x["w"])) != 3: E.append(f"{n} 언제 할지는 셋이어야 해요")
    for t in x["c"]:
        if not 2 <= len(t) <= 12: E.append(f"{n} 떠올릴 말 길이 {t}")
    for t in x["w"]:
        if len(t) > 14: E.append(f"{n} 언제 할지가 길어요 {t}")
    if x["m"] not in ("br", "mv"): E.append(f"{n} 몸 종류")
    if re.search(BAD, json.dumps([x["c"], x["w"]], ensure_ascii=False).replace('": ', "")): E.append(f"{n} 쓰지 않는 말")
if [(x["st"], x["ad"]) for x in L] != [("안정화", "편안하게"), ("강화", "튼튼하게"), ("해방", "자유롭게")]: E.append("안정화, 강화, 해방 순서가 달라요")
MAX = dict(me=30, why=42, how=42, body=62, mind=62, talk=62, say=60, act=62, key=34)
for x in L:
    for k, m in MAX.items():
        if not x[k].strip() or len(x[k]) > m: E.append(f"{x['no']} {k} 길이 {x[k]}")
        if re.search(BAD, x[k]): E.append(f"{x['no']} {k} 쓰지 않는 말 {x[k]}")
    if not re.search("말해|인사", x["talk"]) or not re.search("말해|말을", x["act"]): E.append(f"{x['no']} 소리 내는 일이 없어요")
print("\n".join("✗ " + e for e in E) or f"✓ 30장과 매일 셋 · 떠올릴 말과 때 · 오류 0건"); sys.exit(1 if E else 0)
