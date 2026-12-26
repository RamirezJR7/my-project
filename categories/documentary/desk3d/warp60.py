"""rebuild every 60 fps frame from the rendered key frames: each pixel is moved in real 3D (camera + moving objects), the two nearest keys are mixed.
   python warp60.py k n keydir outdir W H [t0 t1]      (run inside $WORK/v3; k of n processes, half-second runs)
   needs proj4.json (render60.py proj), keys.json (keyframes.py), geo/*.npz (render60.py geo), keydir/*.png (render60.py key)
   object numbers in geo: 1.. = things that move by themselves (their matrices are in proj4.json), 4 = the magnifying glass"""
import sys,os,json,numpy as np,cv2
RG=int(os.environ.get('RG','1')); ZG=float(os.environ.get('ZG','.1')); cv2.setNumThreads(1); k,n=int(sys.argv[1]),int(sys.argv[2]); KD,OD=(x+'/' for x in sys.argv[3:5]); W,H=int(sys.argv[5]),int(sys.argv[6]); r=[float(x) for x in sys.argv[7:9]] or [0,1e9]; os.makedirs(OD,exist_ok=True)
P=json.load(open('proj4.json')); NF=P['nf']; CM=np.array(P['cam']); MO=np.array(P['mov']); SP=np.array(P['speed']); F=60
KF=[f for f in json.load(open('keys.json')) if os.path.exists(KD+f'{f:05d}.png')]; gw,gh=960,540; fo=42/36*gw
u,v=np.meshgrid(np.arange(gw)+.5,np.arange(gh)+.5); RX=((u-gw/2)/fo).astype('f8'); RY=(-(v-gh/2)/fo).astype('f8')
def h4(m): o=np.eye(4); o[:3]=m; return o
def lerpM(A,t):      # matrix at a fraction of a frame; steps are small, so a straight mix is right
    i=int(np.floor(t)); i=min(max(i,0),NF-1); j=min(i+1,NF-1); return A[i]+(A[j]-A[i])*(t-i)
_g={}
def geo(f):
    if f not in _g:
        if len(_g)>4: _g.pop(next(iter(_g)))
        d=np.load(f'geo/{f:05d}.npz'); z=np.minimum(d['z'],60).astype('f8'); _g[f]=(z,d['i'])
    return _g[f]
_c={}
def key(f):
    if f not in _c:
        if len(_c)>3: _c.pop(next(iter(_c)))
        _c[f]=np.clip(cv2.resize(cv2.imread(KD+f'{f:05d}.png',cv2.IMREAD_UNCHANGED)[:,:,:3].astype('f4')/65535,(W,H),interpolation=cv2.INTER_LANCZOS4),0,1)
    return _c[f]
def world(f,t):      # where the points seen in key f are at time t (Z here is the depth along the camera axis)
    z,ix=geo(f); C=np.linalg.inv(h4(CM[f])); g=ix==4; R3=np.stack([RX,RY,-np.ones_like(RX)],-1)@C[:3,:3].T
    if g.any(): z=np.where(g,np.clip((ZG-C[2,3])/np.minimum(R3[...,2],-1e-3),.1,60),z)      # the image in the glass lies on a plane under the desk
    X=R3*z[...,None]+C[:3,3]
    for o in(1,2,3):
        m=ix==o
        if m.any() and f!=t:
            D=h4(lerpM(MO[:,o-1],t))@np.linalg.inv(h4(MO[f,o-1])); X[m]=X[m]@D[:3,:3].T+D[:3,3]
    return X,ix
def proj(X,t):
    M=lerpM(CM,t); c=X@M[:,:3].T+M[:,3]; z=np.maximum(-c[...,2],1e-3); return fo*c[...,0]/z+gw/2,-fo*c[...,1]/z+gh/2,z
_rg={}
def ring(f):
    if f not in _rg:
        if len(_rg)>4: _rg.pop(next(iter(_rg)))
        ix=geo(f)[1]; m=((ix>0)&(ix<4)).astype('u1'); _rg[f]=(cv2.dilate(m,np.ones((9,9)))>0)&(m==0)
    return _rg[f]
def splat(f,t):      # depth and object number seen at time t, from key f; -> the source position in key f for each pixel
    X,ix=world(f,t); x,y,z=proj(X,t); w=1/np.where(ix==4,geo(f)[0],z); qz=np.zeros((gh+2,gw+2)); bi=np.zeros((gh+2,gw+2),'u1'); rg=ring(f).ravel() if RG else None; bx=np.full((gh+2,gw+2),np.nan); by=bx.copy(); xi=np.floor(x-.5).astype(int); yi=np.floor(y-.5).astype(int)
    sx=u; sy=v; o=np.argsort(w,axis=None)      # far first, near overwrites
    if RG: o=o[~rg[o]]
    for dx,dy in((0,0),(1,0),(0,1),(1,1)):
        a=(xi+dx+1).ravel()[o]; b=(yi+dy+1).ravel()[o]; g=(a>0)&(a<=gw)&(b>0)&(b<=gh); a,b,oo=a[g],b[g],o[g]; ww=w.ravel()[oo]
        nr=ww>=qz[b,a]*.985; a,b,oo,ww=a[nr],b[nr],oo[nr],ww[nr]; qz[b,a]=ww; bi[b,a]=ix.ravel()[oo]
        # exact landing: shift by the sub-pixel miss (local motion is close to a translation)
        bx[b,a]=sx.ravel()[oo]+((a-1+.5)-x.ravel()[oo]); by[b,a]=sy.ravel()[oo]+((b-1+.5)-y.ravel()[oo])
    return bx[1:-1,1:-1],by[1:-1,1:-1],bi[1:-1,1:-1]
def fillm(m,bad):
    if not bad.any(): return m
    q=m.copy(); q[bad]=0; w=(~bad).astype('f4'); o=q.astype('f4'); 
    for s in(3,9,31,101):      # pull from the neighbours, near first
        if not (w<1e-3).any() and s>3: break
        B=cv2.blur(np.where(bad,0,m).astype('f4'),(s,s)); Wt=cv2.blur((~bad).astype('f4'),(s,s)); z=(w<1e-3)&(Wt>1e-3); o[z]=B[z]/Wt[z]; w[z]=1
    return o
def warp(f,t):
    if f==t: return key(f),np.ones((H,W),'f4'),geo(f)[1]
    bx,by,bi=splat(f,t); bad=np.isnan(bx); dx=fillm(np.where(bad,0,bx-u),bad); dy=fillm(np.where(bad,0,by-v),bad)
    good=cv2.erode((~bad).astype('u1'),np.ones((3,3)),borderValue=1).astype('f4'); good=cv2.GaussianBlur(good,(5,5),0)
    s=W/gw; dx=cv2.resize(dx.astype('f4'),(W,H),interpolation=cv2.INTER_LINEAR)*s; dy=cv2.resize(dy.astype('f4'),(W,H),interpolation=cv2.INTER_LINEAR)*s
    X,Y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4')); mx,my=X+dx,Y+dy; im=cv2.remap(key(f),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    e=np.clip(np.minimum(np.minimum(mx,W-1-mx),np.minimum(my,H-1-my))/12+1,0,1); return np.clip(im,0,1),cv2.resize(good,(W,H))*e,bi
KA=np.array(KF); _dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def glassfix(a,b,t,A,B,w):      # inside the glass the picture bends: line the two views up by what is seen in them
    if not (geo(a)[1]==4).any() or not (geo(b)[1]==4).any(): return A,B
    Z=np.zeros((gh,gw),'u1'); X,ix=world(a,t); 
    z=geo(a)[0]; C=np.linalg.inv(h4(CM[a])); L=np.stack([RX*z,RY*z,-z],-1)@C[:3,:3].T+C[:3,3]; x,y,_=proj(L[ix==4],t); xi,yi=np.round(x-.5).astype(int),np.round(y-.5).astype(int); g=(xi>=0)&(xi<gw)&(yi>=0)&(yi<gh); Z[yi[g],xi[g]]=1
    m=cv2.dilate(cv2.morphologyEx(Z,cv2.MORPH_CLOSE,np.ones((7,7))),np.ones((5,5))); mf=cv2.resize(cv2.GaussianBlur(m.astype('f4'),(0,0),4),(W,H)); 
    k=min(1.,960/W); s=(int(W*k),int(H*k)); g8=lambda i:cv2.cvtColor((cv2.resize(i,s,interpolation=cv2.INTER_AREA)*255).astype('u1'),cv2.COLOR_BGR2GRAY)
    fl=cv2.resize(cv2.GaussianBlur(_dis.calc(g8(A),g8(B),None),(0,0),1.5),(W,H))/k*mf[...,None]; X,Y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))      # A(x) looks like B(x+fl)
    mv=lambda i,c:np.clip(cv2.remap(i,X+c*fl[...,0],Y+c*fl[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,1); return mv(A,-w),mv(B,1-w)
def frame(t):
    i=int(np.searchsorted(KA,t+1e-6))-1; a=KF[max(i,0)]; b=KF[min(i+1,len(KF)-1)]
    if a==b or abs(t-a)<1e-6: return key(a)
    s=(t-a)/(b-a); w=s*s*(3-2*s); A,ga,ia=warp(a,t); B,gb,ib=warp(b,t)
    if RG:      # one view already shows the moving thing here, the other does not yet: the thing is in front
        ma,mb=((x>0)&(x<4) for x in(ia,ib)); up=lambda m:cv2.resize(cv2.GaussianBlur(m.astype('f4'),(3,3),0),(W,H)); ga=ga*(1-up(mb&~ma)); gb=gb*(1-up(ma&~mb))
    A,B=glassfix(a,b,t,A,B,w); wa=(1-w)*(ga+1e-3); wb=w*(gb+1e-3); q=(wa/(wa+wb))[...,None]; return A*q+B*(1-q)
def full(f):
    m=SP[f]*W/1920*.5; N=int(np.clip(np.ceil(m/2.2),1,9))      # half-open shutter: the blur of a real camera
    if N==1: return frame(float(f))
    o=0
    for j in range(N): o=o+frame(min(max(f+.5*((j+.5)/N-.5),0),NF-1.001))**2.2
    return (o/N)**(1/2.2)
if __name__=='__main__':
    import time
    for f in range(NF):
        if (f//30)%n!=k or not r[0]<=f/F<r[1]: continue      # half-second runs share their key frames
        o=OD+f'{f:05d}.png'
        if os.path.exists(o): continue
        t0=time.time(); im=full(f); q=OD+f'tmp{k}.png'; cv2.imwrite(q,np.clip(im*255+np.random.default_rng(f).random((H,W,3)),0,255).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,1]); os.replace(q,o)
        if f%60==0: print(f,round(time.time()-t0,2),flush=True)
