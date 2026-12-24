"""Merge the bus line (wrongly split by silence) into one phrase and respread its words over the real speech segments."""
import json
from timing import syll
p=json.load(open('work/phrases.json')); w=json.load(open('work/words.json')); P=p['phrases']; S=p['segments']
i=next(k for k,x in enumerate(P) if x['text'].startswith('চলন্ত বাস'))
if P[i+1]['text'].startswith('ঠিক'):
    a,b=P[i],P[i+1]; n0=sum(len(x['text'].split()) for x in P[:i]); m={'text':a['text']+' '+b['text'],'s':a['s'],'e':b['e']}; P[i:i+2]=[m]
    ws=m['text'].split(); seg=[(max(s,m['s']),min(e,m['e'])) for s,e in S if e>m['s'] and s<m['e']]; tot=sum(e-s for s,e in seg); W=[syll(x) for x in ws]; T=sum(W)
    def at(x):
        for s,e in seg:
            if x<=e-s+1e-9: return s+x
            x-=e-s
        return seg[-1][1]
    acc=0
    for k,x in enumerate(ws):
        s=at(tot*acc/T); acc+=W[k]; w[n0+k]={'w':x,'s':round(s,3),'e':round(at(tot*acc/T),3)}
    json.dump(p,open('work/phrases.json','w'),ensure_ascii=False,indent=1); json.dump(w,open('work/words.json','w'),ensure_ascii=False)
    print(' '.join(f"{x['w']}:{round(x['s']*30)}" for x in w[n0:n0+len(ws)]))
