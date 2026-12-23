#!/usr/bin/env python3
"""Pause-based alignment per paragraph: voice.wav + voice.lines.json (paragraph spans) + voice_script.txt -> words.json."""
import re, json, subprocess
TOTAL = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voice.wav"]).decode())
txt = open("sil.txt").read()
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", txt)]
se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", txt)]
sil = list(zip(ss, se))
chunks, t = [], 0.0
for a, b in sil:
    if a - t > 0.05: chunks.append([t, a])
    t = b
if TOTAL - t > 0.05: chunks.append([t, TOTAL])
paras = [[l.strip() for l in p.split("\n") if l.strip()] for p in open("voice_script.txt", encoding="utf-8").read().split("\n\n") if p.strip()]
spans = json.load(open("voice.lines.json"))
assert len(paras) == len(spans)
clen = lambda s: len(re.sub(r"[\s,!?।.]", "", s))
out_lines, words, li0 = [], [], 0
for P, sp in zip(paras, spans):
    cs_all = [c for c in chunks if c[0] >= sp["start"] - 0.05 and c[1] <= sp["end"] + 0.05]
    L = [clen(l) for l in P]; n, m = len(P), len(cs_all)
    rate = sum(b - a for a, b in cs_all) / sum(L)
    INF = 1e18; dp = [[INF]*(m+1) for _ in range(n+1)]; bk = [[0]*(m+1) for _ in range(n+1)]; dp[0][0] = 0
    for i in range(1, n+1):
        for j in range(i, m+1):
            for k in range(i-1, j):
                if dp[i-1][k] >= INF: continue
                dur = sum(b-a for a, b in cs_all[k:j]); exp = L[i-1]*rate
                gap = cs_all[j][0]-cs_all[j-1][1] if j < m else 1.0
                c = ((dur-exp)/max(exp,0.6))**2 - 1.0*min(gap,1.2)
                if dp[i-1][k] + c < dp[i][j]: dp[i][j] = dp[i-1][k]+c; bk[i][j] = k
    groups, j = [], m
    for i in range(n, 0, -1):
        k = bk[i][j]; groups.append((k, j)); j = k
    groups.reverse()
    for pi, (k, j) in enumerate(groups):
        cs = cs_all[k:j]; li = li0 + pi; toks = P[pi].split()
        tot = sum(b-a for a, b in cs); wl = [max(clen(x), 1) for x in toks]; W = sum(wl)
        def at(p):
            for a, b in cs:
                if p <= b-a: return a+p
                p -= b-a
            return cs[-1][1]
        acc = 0
        for t_, w in zip(toks, wl):
            s0 = at(acc*tot/W); acc += w; e0 = at(acc*tot/W - 1e-6)
            words.append({"text": t_, "start": round(s0,3), "end": round(e0,3), "line": li})
        out_lines.append({"line": li, "start": round(cs[0][0],3), "end": round(cs[-1][1],3), "text": P[pi], "exp": round(L[pi]*rate,2)})
    li0 += n
json.dump({"total": TOTAL, "lines": out_lines, "words": words}, open("words.json","w"), ensure_ascii=False, indent=1)
for l in out_lines: print(f'{l["line"]+1:2d} {l["start"]:6.2f}-{l["end"]:6.2f} ({l["end"]-l["start"]:4.1f}s, exp {l["exp"]:4.1f}) {l["text"][:40]}')
