#!/usr/bin/env python3
"""서원 목소리 파일(seowon-voice.zip)을 앱에 넣기: 앞뒤를 자르고 소리 크기를 맞춰 voice/ 에 mp3로 저장해요.
사용: python3 tools/voice.py 파일.zip [저장할 폴더]"""
import sys, json, zipfile, subprocess, tempfile, os, hashlib
z = zipfile.ZipFile(sys.argv[1]); out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "voice")
os.makedirs(out, exist_ok=True); lp = os.path.join(out, "list.json"); M = json.load(open(lp, encoding="utf8")) if os.path.exists(lp) else {}
names = set(z.namelist()); n = 0
with tempfile.TemporaryDirectory() as t:
    for x in json.loads(z.read("list.json")):
        f = os.path.basename(x["f"])
        if x["f"] not in names or f != x["f"]: continue
        src = os.path.join(t, f); open(src, "wb").write(z.read(x["f"])); a, b = x["a"] / 1000, x["b"] / 1000
        name = "v" + hashlib.sha1((x["q"] + str(z.getinfo(x["f"]).CRC)).encode()).hexdigest()[:10] + ".mp3"
        af = f"atrim={a:.3f}:{b:.3f},asetpts=N/SR/TB,highpass=f=70,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,afftdn=nr=8:nf=-45,loudnorm=I=-17:TP=-1.5:LRA=7,afade=t=in:d=0.02"
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-ac", "1", "-ar", "44100", "-b:a", "96k", os.path.join(out, name)], capture_output=True, text=True)
        if r.returncode: print("건너뜀", x["q"], r.stderr[:120]); continue
        old = M.get(x["q"]); M[x["q"]] = name; n += 1
        if old and old != name and os.path.exists(os.path.join(out, old)): os.remove(os.path.join(out, old))
json.dump(M, open(lp, "w", encoding="utf8"), ensure_ascii=False, indent=0); print(f"{n}개 넣음 · 모두 {len(M)}개")
