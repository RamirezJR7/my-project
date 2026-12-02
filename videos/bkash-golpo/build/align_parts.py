"""Per-part pause-snapped alignment for Bangla voice parts -> joined voice.wav + timing.json (engine format)."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
from engine.timing import sentences, syllables, norm, load_audio, speech_mask
P = os.path.abspath(sys.argv[1]); parts = sys.argv[2:]; GAP = 0.6; sr = 16000
paras = [l.strip() for l in open(f"{P}/script.txt", encoding="utf-8") if l.strip()]
groups = [4, 3, 3, 3, 3]  # paragraphs per part
assert sum(groups) == len(paras) and len(groups) == len(parts)
allS = sentences("\n".join(paras)); out = []; offset = 0.0; gi = 0; si = 0; report = []
wavs = []
for pk, (g, wav) in enumerate(zip(groups, parts)):
    ss = sentences("\n".join(paras[gi:gi + g])); gi += g
    x = load_audio(wav); L = len(x) / sr; on, hop = speech_mask(x, sr)
    d0 = np.diff(np.r_[0, on.astype(int), 0]); a0 = np.where(d0 == 1)[0]; b0 = np.where(d0 == -1)[0]
    for a_, b_ in zip(a0, b0):
        if (b_ - a_) * hop < 0.25: on[a_:b_] = False   # drop clicks/breaths
    # speech runs
    d = np.diff(np.r_[0, on.astype(int), 0]); st = np.where(d == 1)[0] * hop; en = np.where(d == -1)[0] * hop
    pauses = [(en[k], st[k + 1]) for k in range(len(st) - 1) if st[k + 1] - en[k] >= 0.22]
    t0, t1 = st[0], en[-1]
    syl = [sum(syllables(w) for w in s.split()) for s in ss]; cum = np.cumsum(syl) / sum(syl)
    # expected boundary k (between sentence k and k+1) at speech-time fraction cum[k]
    speech_t = np.where(on)[0] * hop
    exp = [float(speech_t[min(len(speech_t) - 1, int(c * len(speech_t)))]) for c in cum[:-1]]
    n, m = len(exp), len(pauses)
    # boundary candidates: 0 = part start, 1..m = pauses, m+1 = part end; sentence spans candidate i -> j
    cs = np.cumsum(np.r_[0, on.astype(float)]) * hop
    def sp(t): return cs[min(len(cs) - 1, max(0, int(t / hop)))]
    bs = [t0] + [pp[1] for pp in pauses]; be = [pp[0] for pp in pauses] + [t1]
    rate = (sp(t1) - sp(t0)) / sum(syl)
    dur = [b_ - a_ for a_, b_ in pauses]
    INF = 1e18; N = n + 1; D = np.full((N + 1, m + 2), INF); B = np.zeros((N + 1, m + 2), int); D[0, 0] = 0
    for k in range(1, N + 1):
        for j in range(1, m + 2):
            if k < N and j == m + 1: continue
            if k == N and j != m + 1: continue
            bonus = 0 if j == m + 1 else -0.6 * min(dur[j - 1], 1.2)
            for i in range(0, j):
                if D[k - 1, i] >= INF: continue
                spd = sp(be[j - 1]) - sp(bs[i]); e = syl[k - 1] * rate
                c = D[k - 1, i] + (np.log(max(spd, .05) / e)) ** 2 * 3 + bonus
                if c < D[k, j]: D[k, j] = c; B[k, j] = i
    j = m + 1; idx = []
    for k in range(N, 0, -1): i = B[k, j]; idx.append(i); j = i
    idx = idx[::-1]   # start candidate of each sentence
    chosen = [i - 1 for i in idx[1:]]
    bounds = [(t0, None)]
    starts = [t0] + [pauses[c][1] for c in chosen]; ends = [pauses[c][0] for c in chosen] + [t1]
    for k, s in enumerate(ss):
        a, b = starts[k], ends[k]; ws = [w for w in s.split() if norm(w)]
        sy = np.cumsum([0] + [syllables(w) for w in ws]); tot = sy[-1]
        words = [dict(w=w, n=norm(w), t=round(offset + a + (b - a) * sy[q] / tot, 3)) for q, w in enumerate(ws)]
        out.append(dict(i=si, text=s, start=round(offset + max(0, a - .06), 3), end=round(offset + b + .05, 3), words=words))
        report.append((si, round(offset + a, 2), round(b - a, 2), round(exp[k - 1] - starts[k], 2) if k else 0)); si += 1
    wavs.append(wav); offset += L + GAP
assert si == len(allS)
# join
lst = f"{P}/parts.txt"; gap = f"{P}/gap.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", str(GAP), gap], check=True)
norm_ = []
for i, p in enumerate(wavs):
    q = f"{P}/p{i}.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ac", "1", "-ar", "48000", q], check=True); norm_.append(q)
open(lst, "w").write("".join(("" if i == 0 else f"file '{gap}'\n") + f"file '{q}'\n" for i, q in enumerate(norm_)))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, f"{P}/voice.wav"], check=True)
for q in norm_ + [gap, lst]: os.remove(q)
json.dump(dict(duration=round(offset - GAP, 3), method="pause-dp", matched=1.0, sentences=out), open(f"{P}/timing.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for r in report: print(*r)
print("total", round(offset - GAP, 2))
