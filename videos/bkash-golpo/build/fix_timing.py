import json, sys
sys.path.insert(0, "/home/user/my-project/account-skills/2d-animation")
from engine.timing import syllables, norm
P = sys.argv[1]; T = json.load(open(f"{P}/timing.json", encoding="utf-8"))
O2, O5 = 83.13, 325.18
man = {42: (52.65, 55.25), 43: (56.03, 59.41), 44: (60.51, 62.45), 45: (62.45, 63.26), 46: (63.97, 66.16), 47: (66.39, 73.83), 48: (74.91, 77.76), 49: (78.49, 79.18)}
man = {k: (a + O2, b + O2) for k, (a, b) in man.items()}
m5 = {91: (0.0, 6.0), 92: (6.76, 11.82), 93: (12.78, 16.39), 94: (17.16, 18.97), 95: (19.69, 21.83), 96: (22.6, 25.2), 97: (26.28, 31.37),
      98: (32.12, 34.06), 99: (34.83, 37.74), 100: (39.13, 43.21), 101: (43.21, 45.8), 102: (46.88, 48.33), 103: (49.17, 53.41), 104: (54.46, 55.25),
      105: (55.98, 58.01), 106: (58.53, 60.3)}
man.update({k: (a + O5, b + O5) for k, (a, b) in m5.items()})
for s in T["sentences"]:
    if s["i"] in man:
        a, b = man[s["i"]]; ws = s["words"]; sy = [0]
        for w in ws: sy.append(sy[-1] + syllables(w["w"]))
        for q, w in enumerate(ws): w["t"] = round(a + (b - a) * sy[q] / sy[-1], 3)
        s["start"] = round(max(0, a - .06), 3); s["end"] = round(b + .05, 3)
T["method"] = "pause-dp+manual"
json.dump(T, open(f"{P}/timing.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
prev = None
for s in T["sentences"]:
    if prev and s["start"] < prev - .01: print("OVERLAP", s["i"])
    prev = s["end"]
print("ok")
