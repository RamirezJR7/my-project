#!/usr/bin/env python3
"""Pause-based alignment: voice_orig.wav + voice_script.txt -> words.json (line & word times)."""
import re, json, subprocess, sys
TOTAL = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","voice_orig.wav"]).decode())
txt = open("sil.txt").read()
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", txt)]
se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", txt)]
sil = list(zip(ss, se))
# speech chunks
chunks, t = [], 0.0
for a, b in sil:
    if a - t > 0.05: chunks.append([t, a])
    t = b
if TOTAL - t > 0.05: chunks.append([t, TOTAL])
lines = [l.strip() for l in open("voice_script.txt", encoding="utf-8") if l.strip()]
clen = lambda s: len(re.sub(r"[\s,!?।.]", "", s))
L = [clen(l) for l in lines]
speech = sum(b - a for a, b in chunks)
rate = speech / sum(L)
n, m = len(lines), len(chunks)
INF = 1e18
# dp[i][j]: first i lines use first j chunks
dp = [[INF]*(m+1) for _ in range(n+1)]; bk = [[0]*(m+1) for _ in range(n+1)]
dp[0][0] = 0
for i in range(1, n+1):
    for j in range(i, m+1):
        for k in range(i-1, j):
            if dp[i-1][k] >= INF: continue
            dur = sum(b-a for a, b in chunks[k:j])
            exp = L[i-1]*rate
            gap = chunks[j][0]-chunks[j-1][1] if j < m else 1.0
            c = ((dur-exp)/max(exp,0.6))**2 - 0.6*min(gap,1.2)
            if dp[i-1][k] + c < dp[i][j]: dp[i][j] = dp[i-1][k]+c; bk[i][j] = k
groups, j = [], m
for i in range(n, 0, -1):
    k = bk[i][j]; groups.append((k, j)); j = k
groups.reverse()
out_lines, words = [], []
for li, (k, j) in enumerate(groups):
    cs = chunks[k:j]
    toks = lines[li].split()
    # distribute tokens over the chunk speech time proportional to chars
    tot = sum(b-a for a,b in cs); wl = [max(clen(t),1) for t in toks]; W = sum(wl)
    # map cumulative speech-time position to absolute time
    def at(p):
        for a, b in cs:
            if p <= b-a: return a+p
            p -= b-a
        return cs[-1][1]
    acc = 0
    for t_, w in zip(toks, wl):
        s0 = at(acc*tot/W); acc += w; e0 = at(acc*tot/W - 1e-6)
        words.append({"text": t_, "start": round(s0,3), "end": round(e0,3), "line": li})
    out_lines.append({"line": li, "start": round(cs[0][0],3), "end": round(cs[-1][1],3), "text": lines[li]})
json.dump({"total": TOTAL, "lines": out_lines, "words": words}, open("words.json","w"), ensure_ascii=False, indent=1)
for l in out_lines: print(f'{l["line"]+1:2d} {l["start"]:6.2f}-{l["end"]:6.2f} ({l["end"]-l["start"]:4.1f}s, exp {L[l["line"]]*rate:4.1f}) {l["text"][:40]}')
