"""all/ = every film frame: rendered ones linked, in-between ones made from neighbours (interp.py); key frames in the still holds get the same blend, so nothing pulses"""
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from interp import *
k,n=int(sys.argv[1]),int(sys.argv[2]); sk=set(json.load(open('skip.json'))); os.makedirs('all',exist_ok=True); NF=P['nf']
for f in range(NF):
    if f%n!=k: continue
    o=f'all/{f:04d}.png'; r=f'fr2/{f:04d}.png'
    if os.path.lexists(o): os.remove(o)
    if f in sk and not os.path.exists(r): Image.fromarray(make(f,f//4*4,f//4*4+4).astype('uint8')).save(o,compress_level=1)
    elif f in sk or (f%4==0 and f-1 in sk and f+1 in sk): Image.fromarray(((np.asarray(Image.open(r).convert("RGB"),np.float32)*.7+make(f,(f-1)//4*4,f//4*4+4)*.3)).astype('uint8')).save(o,compress_level=1)
    else: os.symlink('../'+r,o)
