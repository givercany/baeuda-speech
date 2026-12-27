# 핵심 훈련 26 자료 점검 · python3 tools/core_check.py
import json, os, re, sys
FIELDS = "p g w line tr obs ok do nx life ez stop src from".split()
KINDS = {"real", "db", "sum", "new", "ok"}
# 근거 없이 약속하는 말, 누구인지 알 수 있는 말, 내부 자료 이름
BAN = [r"도파민", r"30일이면", r"불안이 (모두 |완전히 )?사라", r"반드시 (변|좋아|합격)", r"무조건", r"합격(해요|합니다|보장)", r"배에서 (나|소리)", r"치료(돼|됩|해 드)", r"발바닥[^.]{0,20}(실력|잘하게)", r"목[이은] 쉬[^.]{0,20}호흡 때문"]
PRIV = [r"SRC-", r"CASE-", r"01\d[- ]?\d{3,4}[- ]?\d{4}", r"@", r"[가-힣]{2,4}(씨|님)\b", r"수강생 발췌", r"발화자"]
def check(path, html=""):
    D = json.load(open(path, encoding="utf8")); T = D["trainings"]; E = []
    want = [f"TRAINING-{i:03d}" for i in range(1, 27)]; ids = [x["id"] for x in T]
    E += [f"{i} 없음" for i in want if i not in ids] + [f"{i} 겹침" for i in set(ids) if ids.count(i) > 1] + [f"{i} 모르는 번호" for i in ids if i not in want]
    for f, n in (("t", "이름"), ("p", "고민"), ("life", "해 볼 일")):
        v = [x[f] for x in T]; E += [f"{n} 겹침 · {a}" for a in set(v) if v.count(a) > 1]
    for x in T:
        for f in FIELDS:
            if not x.get(f): E.append(f"{x['id']} · {f} 비었음")
        if x["line"][1] not in KINDS or x["from"]["line"] != x["line"][1]: E.append(f"{x['id']} · 강사 말의 출처가 틀려요")
        if len(x["obs"]) != 2: E.append(f"{x['id']} · 잘못과 고치기가 두 벌이 아니에요")
        if not x["pr"]: E.append(f"{x['id']} · 이어진 고민이 없어요")
        t = json.dumps({k: v for k, v in x.items() if k not in ("src", "from", "map", "pr", "id")}, ensure_ascii=False)
        E += [f"{x['id']} · 쓰면 안 되는 말 {m.group(0)}" for b in BAN for m in re.finditer(b, t)] + [f"{x['id']} · 숨겨야 할 말 {m.group(0)}" for b in PRIV for m in re.finditer(b, t) if m.group(0) not in ("선생님", "부모님")]
        if html and json.dumps(x["p"], ensure_ascii=False) not in html: E.append(f"{x['id']} · 화면에 없어요. 다시 만들어요")
    P = {p for x in T for p in x["pr"]}; E += [f"PROBLEM-{i:03d} 이어진 훈련 없음" for i in range(1, 25) if f"PROBLEM-{i:03d}" not in P]
    G = [n for g in D["groups"] for n in g[2]]
    if sorted(map(int, G)) != list(range(1, 27)): E.append("네 갈래에 빠지거나 겹친 것이 있어요")
    return E
if __name__ == "__main__":
    e = check(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "core", "core26.json"))
    print("\n".join(e) or "✓ 26개 모두 있고, 겹친 것과 빈칸이 없어요"); sys.exit(bool(e))
