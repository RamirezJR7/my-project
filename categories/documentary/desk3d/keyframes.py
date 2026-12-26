"""which frames Blender renders: keys.json. More where things move, few where only the camera glides (the glide is rebuilt exactly from depth)"""
import json,numpy as np
P=json.load(open('proj4.json')); NF=P['nf']; S=np.array(P['speed']); E=P['ev']; F=60; K={0,NF-1}
def every(a,b,n): K.update(range(max(0,int(a*F)),min(NF-1,int(np.ceil(b*F)))+1,n))
every(E['lamp']-.02,E['lamp']+.16,1); every(E['lamp']+.16,E['lamp']+.8,4); every(3.0,5.6,9)      # lights change
for k in('turing','dhall'): every(E[k]-.64,E[k]+.25,3)
for k,d in(('ring',1.05),('ring2',.95),('mapr',.9)): every(E[k],E[k]+d,4)
for i in range(18): f=int(round((.02+.112*i)*F)); K.update((f-1,f) if f>0 else (0,))      # letters on the phone
K.add(int(E['sent']*F)); K.add(int(E['sent']*F)+1)
e2=E['ty2']+33/E['cps2']; e3=E['ty3']+26/E['cps3']
every(E['ty2'],e2+.2,5); every(e2+.2,e2+1.,2); every(E['ty3'],e3+.2,5); every(e3+.2,e3+1.,6)
every(11.0,12.3,5); every(16.0,17.1,6); every(12.3,16.0,12)      # the glass bends things: closer keys
k=sorted(K); out=[k[0]]
for b in k[1:]:      # fill the long gaps: at most .5 s or a third of the picture
    while True:
        a=out[-1]; c=a; d=0
        while c<b and c-a<30 and d<560: d+=S[c]; c+=1
        if c>=b: break
        out.append(c)
    out.append(b)
json.dump(out,open('keys.json','w')); print(len(out),'of',NF); g=np.diff(out); print('gaps',np.bincount(g))
