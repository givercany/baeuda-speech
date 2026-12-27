"""새 수업 녹취에서 고른 문장을 핵심 훈련 자료에 더해요.
  python3 tools/core_add.py 고른문장.json 비공개폴더            → 확인만 하고, 더할 문장을 보여 줘요
  python3 tools/core_add.py 고른문장.json 비공개폴더 --save     → 비공개 자료(core26-lines.json)에 쌓아요
  python3 tools/core_add.py 고른문장.json 비공개폴더 --use 번호  → 그 훈련의 화면 멘트를 바꿔요 (강사가 확인한 문장만)
처음 자료는 지우거나 고치지 않아요. 화면 멘트를 바꾸면 앞의 말이 이력에 남아요. 저절로 공개되지 않아요."""
import json, os, re, sys, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core_check import check, PRIV, BAN
CORE = os.path.join(ROOT, "core", "core26.json")
def main(a):
    if len(a) < 2: print(__doc__); return 1
    new = json.load(open(a[0], encoding="utf8"))["items"]; box = os.path.join(a[1], "core26-lines.json")
    if os.path.realpath(box).startswith(os.path.realpath(ROOT) + os.sep): print("비공개 폴더는 공개 저장소 밖이어야 해요"); return 1
    old = json.load(open(box, encoding="utf8")) if os.path.exists(box) else {"lines": [], "history": []}
    D = json.load(open(CORE, encoding="utf8")); by = {x["id"]: x for x in D["trainings"]}; seen = {(x["id"], re.sub(r"\s", "", x["x"])) for x in old["lines"]}; ok = []
    for x in new:
        why = "모르는 훈련" if x["id"] not in by else "이미 있어요" if (x["id"], re.sub(r"\s", "", x["x"])) in seen else next(("누구인지 알 수 있는 말" for b in PRIV if re.search(b, x["x"])), None) or next(("근거 없이 약속하는 말" for b in BAN if re.search(b, x["x"])), None)
        print(("  빼요 · " + why if why else "  더해요") + f" · {x['id']} · {x.get('sp', '')} · {x['x']}")
        if not why: ok.append(x); seen.add((x["id"], re.sub(r"\s", "", x["x"])))
    now = datetime.date.today().isoformat()
    if "--save" in a: old["lines"] += [dict({"kind": "real"}, **x, saved=now) for x in ok]
    if "--use" in a:
        i = "TRAINING-%03d" % int(a[a.index("--use") + 1]); c = [x for x in ok + old["lines"] if x["id"] == i and x.get("sp") == "강사"]
        if not c: print("강사가 확인한 문장이 없어요 ·", i); return 1
        old["history"].append({"id": i, "d": now, "before": by[i]["line"], "after": [c[-1]["x"], c[-1].get("kind", "real")]}); by[i]["line"] = [c[-1]["x"], c[-1].get("kind", "real")]; by[i]["from"]["line"] = c[-1].get("kind", "real")
        json.dump(D, open(CORE, "w", encoding="utf8"), ensure_ascii=False, indent=1); print("화면 멘트를 바꿨어요. 앱을 다시 만들어야 보여요 ·", i)
    if "--save" in a or "--use" in a: json.dump(old, open(box, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    e = check(CORE); print("\n".join(e) or "✓ 26개 모두 있고, 겹친 것과 빈칸이 없어요"); return 1 if e else 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
