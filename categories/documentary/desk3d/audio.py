"""Music (own felt piano and pad) + recorded effects on the beat times in proj2.json -> mix2.wav. Run inside WORK: python3 audio.py 80.6
sfx/ and sfx2/: real recordings from vidIQ sound effect search (never committed)."""
import numpy as np, subprocess, json, sys, scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt,fftconvolve,resample
SR=48000; EV=json.load(open('proj2.json'))['ev']; END=73.6; T=float(sys.argv[1]) if len(sys.argv)>1 else 80.6; N=int(SR*T); fx=np.zeros((N,2)); R=np.random.default_rng(3)
def load(p,rate=1.):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p+'.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float); return a if rate==1 else resample(a,int(len(a)/rate))
def lp(a,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),a)
def hp(a,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),a)
def put(a,t,db,pan=0,fi=.004,fo=.04):
    a=a.copy(); n=len(a); i=int(fi*SR); o=min(n,int(fo*SR)); a[:i]*=np.linspace(0,1,i); a[-o:]*=np.linspace(1,0,o); a=a*10**(db/20); s=int(t*SR); a=a[:max(0,N-s)]
    fx[s:s+len(a),0]+=a*np.sqrt((1-pan)/2)*1.2; fx[s:s+len(a),1]+=a*np.sqrt((1+pan)/2)*1.2
def cut(a,x,y): return a[int(x*SR):int(y*SR)]
def onset(a,th=.3): return np.argmax(np.abs(a)>th*np.abs(a).max())/SR
room=lp(load('sfx/room2'),900); r=np.concatenate([room,room[::-1]]); r=np.tile(r,int(N/len(r))+1)[:N]; put(r,0,-35,0,.8,2.)
put(lp(cut(load('sfx/typing'),0,1.75),3500),0,-21,.1,.02,.2)                       # phone question
put(lp(load('sfx2/tk4'),2500),EV['sent']-.02,-20,.1)
wh=lp(load('sfx/whoosh'),700); ri=lp(load('sfx/riser'),700)                         # travels: very soft
for a,t,db in((ri,2.75,-25),(wh,9.75,-29),(wh,14.9,-30),(ri,28.1,-28),(wh,35.5,-30),(ri,40.4,-29),(wh,50.0,-30),(wh,56.3,-30),(ri,62.4,-26)): put(a,t,db)
put(cut(load('sfx/lamp'),.98,1.45),EV['lamp']-.05,-11,-.1,.004,.12)
sl=lp(load('sfx/slide'),5000); cv=lp(load('sfx/cover'),1800); pa=lp(load('sfx2/paper'),5000)
for k,p in(('turing',-.2),('dhall',-.1),('mc',-.15)): put(sl,EV[k]-.35,-20,p); put(cv,EV[k]-.03-onset(cv),-18,p)
put(cut(pa,.5,1.45),EV['page']-.62,-19,.1,.02,.1); put(cv,EV['page']-.03-onset(cv),-21)
m=lp(load('sfx/marker'),6000)
for k,d in(('ring',1.0),('ring2',.92),('under',.75)): put(cut(m,.22,.22+d),EV[k]+.02,-19,0,.02,.15)
keys=[(load('sfx2/'+n,q),o) for n in('tk1','tk4') for q,o in((.70,0),(.75,0),(.80,0),(.86,0))]; keys=[(lp(hp(a,90),4200),onset(a)) for a,_ in keys]
for t0,c,n in((EV['ty2'],11.5,33),(EV['ty3'],10.,26)):                              # every letter has its own strike
    for j in range(n):
        a,o=keys[R.integers(len(keys))]; put(a,t0+(j+.35)/c-o,-20+R.uniform(-3,1.5),-.25+.5*j/n,.001,.03)
ret=load('sfx2/ret'); put(lp(cut(ret,6.85,7.95),4500),EV['ty2']+33/11.5+.22,-14,.1,.02,.2)
wi=lp(load('sfx2/wind'),1200); put(cut(wi,.9,5.6),41.6,-23,0,1.2,1.6); put(cut(wi,.9,5.6)[::-1],45.2,-25,.2,1.4,1.8)
for y in range(1960,2021,10):                                                       # decades go past
    q=np.linspace(0,1,2000); v=q**3*(q*(6*q-15)+10); x=np.interp((y-1956)/66,v,q); put(lp(load('sfx2/tk4',.6),1500),EV['roll']+x*(EV['roll1']-EV['roll']),-25)
put(lp(load('sfx2/ding'),4000),EV['phone']+.35,-25,.1)
# ---- music: felt piano over a quiet pad, written for this film
hz=lambda m:440*2**((m-69)/12); mu=np.zeros(N+SR*8)
def note(f,t,v,d=5.):
    n=int(d*SR); x=np.arange(n)/SR; a=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*x+k)*np.exp(-x*(.8+.75*k))/k**1.9 for k in range(1,7)); a*=np.minimum(1,x/.012)*np.minimum(1,(d-x)/.4); s=int(t*SR); mu[s:s+n]+=lp(a,2300)[:max(0,len(mu)-s)]*v
C=dict(Dm=(38,57,62,65,69),Bb=(34,53,58,62,65),F=(41,57,60,65,69),C=(36,55,60,64,67),Gm=(43,55,58,62,67),A=(33,57,61,64,69),D=(38,57,62,66,69),G=(43,59,62,67,71))
def ch(n,t,t1,step,v,pat=(1,2,3,4,3,2)):
    c=C[n]; note(hz(c[0]),t,v*1.5,6.5); note(hz(c[0]+12),t,v*.7,6); x=t; i=0
    while x<t1-.05: note(hz(c[pat[i%len(pat)]]),x+R.uniform(0,.012),v*(1 if i==0 else .62)*R.uniform(.85,1.1)); x+=step; i+=1
for t,m_,v in((.45,62,.42),(1.4,65,.36),(2.35,69,.36)): note(hz(m_),t,v)
ch('Dm',4.75,6.1,.7,.5); ch('Bb',6.15,9.4,.82,.46); ch('F',9.5,11.65,.72,.42); ch('C',11.7,13.0,.65,.46); ch('Dm',13.0,16.4,.9,.42)
ch('Dm',16.6,19.6,.5,.38); ch('Bb',19.6,21.0,.5,.36); ch('Bb',21.1,23.0,.45,.40); ch('C',23.0,24.7,.45,.45); ch('F',24.75,28.0,.8,.62)
ch('C',28.0,30.0,.7,.42); ch('Dm',30.05,33.0,.8,.46); ch('Bb',33.0,36.6,.9,.42); ch('Gm',36.75,39.2,.8,.44); ch('A',39.2,41.0,.9,.40)
for i,(t,m_) in enumerate(((41.9,81),(43.3,77),(44.4,81),(45.3,82),(46.0,81))): note(hz(m_),t,.17+.01*i,4.)
note(hz(26),46.7,.8,6.5); note(hz(38),46.7,.55,6); note(hz(74),47.6,.2,5)
ch('Bb',51.25,54.2,.85,.58); ch('F',54.2,57.0,.9,.46); ch('Gm',57.2,60.0,1.0,.36); ch('A',60.0,62.4,1.0,.34)
ch('Dm',62.6,64.6,.6,.42); ch('Gm',64.6,66.3,.55,.46); ch('Bb',66.4,67.8,.6,.55); ch('C',67.9,69.3,.6,.58); ch('D',69.4,73.4,.75,.66); ch('G',73.7,76.5,.8,.44); ch('D',76.6,79.0,.9,.44)
x=np.arange(len(mu))/SR; seg=[(0,'Dm'),(6.15,'Bb'),(9.5,'F'),(13,'Dm'),(19.6,'Bb'),(24.75,'F'),(30.05,'Dm'),(33,'Bb'),(36.75,'Gm'),(41.2,'Dm'),(51.25,'Bb'),(54.2,'F'),(57.2,'Gm'),(62.6,'Dm'),(66.4,'Bb'),(67.9,'C'),(69.4,'D'),(73.7,'G'),(76.6,'D'),(90,'D')]
pad=np.zeros_like(x)
for (a,n),(b,_) in zip(seg,seg[1:]):
    w=np.clip((x-a+.5)/1.2,0,1)*np.clip((b+.7-x)/1.2,0,1); q=w>0; y=x[q]; pad[q]+=w[q]*sum(np.sin(2*np.pi*hz(k+(0 if k>45 else 12))*y*(1+d)+k)*.045 for k in C[n][:4] for d in(-.0011,.0013))
pad=lp(pad*np.minimum(1,x/2.5)*(1+.25*np.sin(2*np.pi*.11*x)),620); g=1-.55*np.clip((x-41)/1.5,0,1)*np.clip((51-x)/1,0,1); mu+=pad*g*1.15
ir=lambda s:(np.random.default_rng(s).standard_normal(int(2.6*SR))*np.exp(-np.arange(int(2.6*SR))/SR*2.5)); wet=[fftconvolve(mu,lp(ir(s),3000))[:N] for s in(1,2)]; k=np.abs(wet[0]).max()
mix=np.stack([.30*(mu[:N]*.8+w/k*1.15) for w in wet],1); print('music peak',round(np.abs(mix).max(),2),'fx peak',round(np.abs(fx).max(),2)); MU=mix*.50/np.abs(mix).max(); FX=fx*3.3; mix=MU+FX; db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); print("sec  music fx dB"); [print(int(t),round(db(MU[int(t*SR):int((t+2)*SR)]),1),round(db(FX[int(t*SR):int((t+2)*SR)]),1)) for t in (0,4,6,11.7,17,22,25,31,42,47,51,57,68)]
fo=int(1.6*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5; mix=np.tanh(mix*1.05)/1.05; wf.write('mix2.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
