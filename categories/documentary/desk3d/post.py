"""2D finish, run inside WORK: Bangla key lines warped onto the desk with the real camera, year counter, dust, glow, vignette, grain, JR logo.
  python3 post.py fr2 0 1766 part.mp4      python3 post.py sf 0 0 png 8.5 13.5   (stills by time -> out/p_*.png)"""
import json,sys,subprocess,numpy as np,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as G
W,H=1920,1080; FPS=24; src,F0,F1,mode=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; only=sys.argv[5:]
P=json.load(open('proj2.json')); F=lambda n,s:ImageFont.truetype(f'fonts/{n}.ttf',s); PL=P['planes']; EV=P['ev']
def ss(a,b,t): x=min(1,max(0,(t-a)/(b-a))); return x*x*(3-2*x)
TW,TH=1600,1024
# (plane, year, lines, in, out): words arrive one after another
TX=[('tur','1950',['প্রশ্নটা','করেছিলেন তিনি।'],6.75,9.25),('typ','1955',['এক তরুণ','গণিতবিদের প্রস্তাব।'],16.7,19.6),('nam','',['প্রথমবার কেউ','নামটা লিখলেন।'],25.9,28.5),
 ('pag','',['সময় চেয়েছিলেন','মাত্র দুই মাস।'],32.9,35.3),('mcc','1927–2011',['নামটা','তাঁর দেওয়া।'],52.2,56.0),('pho','',['তিনি দেখে যেতে','পারেননি।'],58.7,62.0)]
FS=208; fb=F('bnserif',FS)
def fit(txts,mx,s): 
    while max(F('bnserif',s).getlength(t) for t in txts)>mx: s-=2
    return F('bnserif',s)
def card(yr,lines,k,X=40):
    im=Image.new('L',(TW,TH)); d=ImageDraw.Draw(im); n=sum(len(l.split()) for l in lines)+(1 if yr else 0); j=0; u=lambda j:ss(j/(n+1.2),(j+2.2)/(n+1.2),k)
    if yr:
        y=F('garamond',235 if len(yr)<5 else 190); x=X+6; sp=58 if len(yr)<5 else 22
        for c in yr: d.text((x,18),c,font=y,fill=int(255*u(0)*.75)); x+=y.getlength(c)+sp
        j=1
    f=fit(lines,TW-X-20,FS); yy=340 if yr else 230
    for l in lines:
        x=X
        for w in l.split(): d.text((x,yy),w,font=f,fill=int(255*u(j))); x+=f.getlength(w+' '); j+=1
        yy+=int(f.size*1.36)
    return im
def center(t,k,TWx=1600,THx=450,s=190):
    im=Image.new('L',(TWx,THx)); d=ImageDraw.Draw(im); f=fit([t],TWx-40,s); x=(TWx-f.getlength(t))/2; ws=t.split(); n=len(ws)
    for j,w in enumerate(ws): d.text((x,60),w,font=f,fill=int(255*ss(j/(n+1.2),(j+2.2)/(n+1.2),k))); x+=f.getlength(w+' ')
    return im
def year(t):    # odometer 1956 -> 2022, blurred by its own speed
    w,h=1600,523; fo=F('garamond',430); cw=max(fo.getlength(c) for c in '0123456789'); sp=70; x0=(w-(cw*4+sp*3))/2; acc=np.zeros((h,w),np.float32); N=28
    def val(q): x=min(1,max(0,(q-EV['roll'])/(EV['roll1']-EV['roll']))); return 1956+66*(x*x*x*(x*(6*x-15)+10))
    M=int(min(N,max(1,(val(t+.02)-val(t-.02))*26)))
    for m in range(M):
        v=val(t+(m/M-.5)*.55/FPS); im=Image.new('L',(w,h)); d=ImageDraw.Draw(im)
        for p in range(4):
            b=10**(3-p); q=v/b; low=v%b; fr=0 if b==1 else max(0,low-(b-1)); dg=int(q)%10; fr=(v%1) if b==1 else fr
            for o in(0,1):
                c=str((dg+o)%10); d.text((x0+p*(cw+sp)+(cw-fo.getlength(c))/2,-30+(o-fr)*h),c,font=fo,fill=255)
        acc+=np.asarray(im,np.float32)
    acc/=M; e=np.ones(h); e[:46]=np.linspace(0,1,46); e[-46:]=np.linspace(1,0,46); return Image.fromarray((acc*e[:,None]).astype('uint8'))
def warp(im,q):
    w,h=im.size; s=[(0,0),(w,0),(w,h),(0,h)]; A=[];B=[]
    for (x,y),(u,v) in zip(q,s): A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; B+=[u,v]
    c=np.linalg.solve(np.array(A,float),np.array(B,float)); return im.transform((W,H),Image.PERSPECTIVE,c,Image.BICUBIC)
WARM=np.array([246,232,204],np.float32); COLD=np.array([222,236,250],np.float32)
def lay(a,im,pl,i,o,col,sh=.6):
    q=[(p[0]*W,(1-p[1])*H) for p in PL[pl][i]]; m=np.asarray(warp(im,q),np.float32)/255*o; m=G(m,.6)
    s=G(np.roll(m,(5,4),(0,1)),5); a=a*(1-sh*s[...,None]); g=G(m[::4,::4],7); g=np.asarray(Image.fromarray(g).resize((W,H),Image.BICUBIC)); a=a+col*g[...,None]*.10
    return a*(1-m[...,None]*.97)+col*m[...,None]*.97
logo=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../tools/jr_brand/jr_logo.png')).convert("RGBA"); lk=logo.resize((180,int(180*314/837)),Image.LANCZOS); lc=logo.resize((230,int(230*314/837)),Image.LANCZOS); IDT=[(0,2.8),(38.4,41.0)]
yy,xx=np.mgrid[0:H,0:W]; rr=np.sqrt(((xx-W/2)/(W/2))**2*.9+((yy-H/2)/(H/2))**2*.75); vig=(1-.58*np.clip(rr-.45,0,1)**1.6)[...,None].astype(np.float32)
def paste(a,im,x,y,op):
    b=np.asarray(im,np.float32); al=b[...,3:]/255*op; h,w=al.shape[:2]; a[y:y+h,x:x+w]=a[y:y+h,x:x+w]*(1-al)+b[...,:3]*al
lw=int(F('elite',24).getlength('3D RECREATION'))+4; lab=Image.new('RGBA',(lw,40)); ImageDraw.Draw(lab).text((0,4),'3D RECREATION',font=F('elite',24),fill=(225,214,190,255))
# dust that floats in the lamp light, seen by the same camera and thrown out of focus by the same lens
rg=np.random.default_rng(8); ND=2600; D0=np.stack([rg.uniform(-10,19,ND),rg.uniform(-3.5,2.5,ND),rg.uniform(.25,3.2,ND)],1); DV=rg.normal(0,.03,(ND,3)); DP=rg.uniform(0,6.28,ND); DB=rg.uniform(.25,1,ND)**2
def dust(a,i,t):
    m=np.array(P['cam'][i][:3]); foc,fs=P['cam'][i][4]; p=D0+DV*t+.05*np.sin(t*.35+DP)[:,None]; c=p@m[:,:3].T+m[:,3]; z=-c[:,2]; ok=(z>.35)&(z<6); u=W/2+c[:,0]/z*42/36*W; v=H/2-c[:,1]/z*42/36*W; ok&=(u>0)&(u<W)&(v>0)&(v<H)
    lum=G(a[::8,::8].mean(-1),6); L=np.zeros((H//2,W//2),np.float32)
    for k in np.nonzero(ok)[0]:
        r=min(16,max(1.0,abs(1/foc-1/z[k])*(4.2/max(fs,.35))*W/36*.42)); R=int(r*1.6)+2; x,y=u[k]/2,v[k]/2; r/=2; x0,y0=int(x)-R,int(y)-R
        if x0<0 or y0<0 or x0+2*R>=W//2 or y0+2*R>=H//2: continue
        gy,gx=np.mgrid[y0:y0+2*R,x0:x0+2*R]; q=np.clip(r+.7-np.hypot(gx-x,gy-y),0,1); L[y0:y0+2*R,x0:x0+2*R]+=q*DB[k]*min(1,lum[int(v[k])//8,int(u[k])//8]/70)*46/(1+r*r*.16)
    if t>62: L*=1-ss(62,64.5,t)
    return a+np.asarray(Image.fromarray(L).resize((W,H),Image.BILINEAR))[...,None]*np.array([1,.93,.80],np.float32)
ENDL=[('প্রশ্নটা টুরিংয়ের।',66.4,150),('নামটা ম্যাকার্থির।',67.9,150),('বাকিটা হাজারো মানুষের।',69.4,150)]
def frame(i):
    t=i/FPS; im=Image.open(f'{src}/{i:04d}.png').convert('RGB'); up=im.size[0]<1000; im=im.resize((W,H),Image.LANCZOS)
    if not up: im=im.filter(ImageFilter.UnsharpMask(1.6,55,2))
    a=np.asarray(im,np.float32); gn=1+.42*ss(56.6,57.6,t)*(1-ss(62.2,64,t))+.16*ss(63,66,t)      # lift the phone and the last wide a little
    if gn>1: a=255*(1-(1-np.clip(a/255,0,1))**gn)
    a=dust(a,i,t)
    for pl,yr,ln,t0,t1 in TX:
        o=ss(t0-.05,t0+.12,t)*(1-ss(t1-.5,t1,t))
        if o>0: a=lay(a,card(yr,ln,min(1,max(0,(t-t0)/1.25))),pl,i,o,COLD if pl=='pho' else WARM)
    cw=ss(41.2,43,t); col=WARM*(1-cw)+COLD*cw; o=ss(37.15,37.6,t)*(1-ss(49.3,50.0,t))
    if o>0: a=lay(a,year(t),'cnt',i,o,col)
    o=(1-ss(41.4,42.1,t))
    if t>37.8 and o>0: a=lay(a,center('কাজ শেষ হলো না।',min(1,(t-37.9)/1.0)),'dha',i,o,col)
    o=(1-ss(49.3,50.0,t))
    if t>46.4 and o>0: a=lay(a,center('দুই মাস হয়ে গেল ৬৬ বছর।',min(1,(t-46.5)/1.2)),'dha',i,o,col)
    s=np.asarray(Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((W//4,H//4),Image.BILINEAR),np.float32); br=np.clip(s-150,0,255)*1.3; bl=np.stack([G(br[...,c],9)*.55+G(br[...,c],26)*.5 for c in range(3)],-1)
    bl=np.asarray(Image.fromarray(np.clip(bl,0,255).astype('uint8')).resize((W,H),Image.BICUBIC),np.float32); a=255-(255-np.clip(a,0,255))*(255-bl*.42)/255
    a=a*vig
    if t>66:     # thesis in the dark above the desk
        L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); y=104; f=F('bnserif',86)
        for s_,t0,_ in ENDL: d.text(((W-f.getlength(s_))/2,y),s_,font=f,fill=int(255*ss(t0,t0+.7,t))); y+=126
        m=np.asarray(L,np.float32)/255; g=G(m[::4,::4],8); a=a+WARM*np.asarray(Image.fromarray(g).resize((W,H),Image.BICUBIC))[...,None]*.14; a=a*(1-m[...,None])+WARM*m[...,None]
    g=np.random.default_rng(i).standard_normal((H//2,W//2)).astype(np.float32); g=np.asarray(Image.fromarray(g).resize((W,H),Image.BILINEAR)); lum=np.clip(a.mean(-1)/255,0,1); a+=(g*(4.0+5.5*np.sqrt(lum)*(1-lum)))[...,None]
    any(x<=t<y for x,y in IDT) or paste(a,lk,48,40,.55); paste(a,lc,(W-230)//2,(H-86)//2,.07); paste(a,lab,W-64-lw,H-74,.5*ss(6.0,6.6,t))
    fd=ss(-.05,.35,t)*(1-ss(72.95,73.5,t)); return np.clip(a*fd,0,255).astype('uint8')
if mode=='png':
    for x in ([int(float(q)*FPS) for q in only] or range(F0,F1)): Image.fromarray(frame(x)).save(f'out/p_{x:04d}.png')
else:
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p {mode}'.split(),stdin=subprocess.PIPE)
    for i in range(F0,F1): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait()
