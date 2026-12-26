"""skip.json: frames of the still holds that need no render (3 of every 4). Run inside WORK after render.py proj, before film.
  python3 holds.py 6.5-9.2 12.95-14.2 30.35-30.95 ...   (seconds; only holds on flat things, never while something types, falls or is drawn)"""
import json,sys
P=json.load(open('proj2.json')); S=P['speed']; W=[tuple(map(float,a.split('-'))) for a in sys.argv[1:]]
ok=lambda f:any(a<=f/24<=b for a,b in W) and max(S[max(0,f-2):f+3])<2.6
sk=[f for f in range(P['nf']) if f%4 and f//4*4+4<P['nf'] and ok(f) and ok(f//4*4) and ok(f//4*4+4)]
json.dump(sk,open('skip.json','w')); print('to render',P['nf']-len(sk),'of',P['nf'])
