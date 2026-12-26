"""Textures for the desk: aged paper, photo prints with typed captions, typed page, phone screen states, red pencil ring.
Run inside WORK (needs src/, fonts/, tex/): python3 textures.py turing essay phone typed mccarthy dhall ring"""
import numpy as np, random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
from scipy.ndimage import gaussian_filter as G, zoom
R=np.random.default_rng(7); random.seed(4)
F=lambda n,s:ImageFont.truetype(f'fonts/{n}.ttf',s)
def noise(w,h,s):
    a=R.standard_normal((h//s+3,w//s+3)); a=zoom(a,s,order=3)[:h,:w]; return a/a.std()
def paper(w,h,base=(236,226,203),age=1.):
    b=np.ones((h,w,3))*np.array(base)
    n=noise(w,h,220)*3+noise(w,h,60)*1.6+noise(w,h,9)*1.1+R.standard_normal((h,w))*1.8
    b+=n[...,None]*np.array([1,1.05,1.3])*age
    y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-x)/w,np.minimum(y,h-y)/h*h/w)
    d=np.exp(-e*22+noise(w,h,80)*.25)*age; b-=d[...,None]*np.array([30,40,52])
    f=np.zeros((h,w))  # fibres
    im=Image.fromarray(f.astype('uint8')); dr=ImageDraw.Draw(im)
    for _ in range(int(w*h/9000)):
        x0,y0=R.integers(0,w),R.integers(0,h); a=R.uniform(0,6.28); L=R.uniform(8,30)
        dr.line([x0,y0,x0+np.cos(a)*L,y0+np.sin(a)*L],fill=int(R.integers(30,110)),width=1)
    b-=G(np.asarray(im,float),.7)[...,None]*.13
    return Image.fromarray(np.clip(b,0,255).astype('uint8'))
def ink(img,layer,col,rough=.25):
    a=np.asarray(layer,float)/255; h,w=a.shape
    a=a*(1-rough*np.clip(G(R.standard_normal((h,w)),1.2)*3+.2,0,1)); a=G(a,.6)
    b=np.asarray(img,float); b=b*(1-a[...,None])+np.array(col)*a[...,None]; return Image.fromarray(np.clip(b,0,255).astype('uint8'))
def ctext(d,y,t,f,w,fill=255,sp=0):
    if sp:
        L=sum(f.getlength(c)+sp for c in t)-sp; x=(w-L)/2
        for c in t: d.text((x,y),c,font=f,fill=fill); x+=f.getlength(c)+sp
    else: d.text((w/2,y),t,font=f,fill=fill,anchor='ma')
def elite(d,x,y,t,f,fill=255,sp=0):   # typewriter: uneven strike
    for c in t:
        d.text((x+random.uniform(-1.2,1.2),y+random.uniform(-2,2)),c,font=f,fill=int(random.uniform(.78,1)*fill)); x+=f.getlength('m')+sp
    return x
# ---- Turing print
def turing():
    p=Image.open('src/turing.jpg').convert('L'); p=ImageOps.autocontrast(p,cutoff=.4).resize((1500,2001),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2))
    p=p.crop((60,0,1440,1700)); a=np.asarray(p,float); a=a*.94+8+R.standard_normal(a.shape)*4.5
    rgb=np.stack([a*1.0+6,a*.985+4,a*.94],-1)
    W,H=1540,2040; b=paper(W,H,(240,236,224),.5); b.paste(Image.fromarray(np.clip(rgb,0,255).astype('uint8')),(80,80))
    L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); f=F('elite',104)
    t='ALAN TURING'; x=(W-len(t)*f.getlength('m')*1.0)/2; elite(d,x,1830,t,f)
    ink(b,L,(38,34,34),.35).save('tex/turing.png')
# ---- essay page
def essay():
    W,H=1700,2420; b=paper(W,H)
    L=Image.new('L',(W,H)); d=ImageDraw.Draw(L)
    ctext(d,190,'COMPUTING MACHINERY',F('garamond',104),W,sp=8); ctext(d,315,'AND INTELLIGENCE',F('garamond',104),W,sp=8)
    ctext(d,480,'By A. M. Turing',F('garamond',60),W); d.line([W/2-110,590,W/2+110,590],fill=200,width=3)
    f=F('garamond',84); d.text((190,1010),'I propose to consider the question,',font=f,fill=255)
    f2=F('garamondb',128); ctext(d,1140,'‘Can machines think?’',f2,W)
    b=ink(b,L,(30,27,26))
    G2=Image.new('L',(W,H)); d=ImageDraw.Draw(G2)
    def lines(y0,y1):
        y=y0
        while y<y1:
            x=190
            end=W-190 if random.random()>.16 else random.randint(700,1300)
            while x<end:
                l=random.randint(46,190); d.rounded_rectangle([x,y,min(x+l,end),y+15],7,fill=110); x+=l+22
            y+=58
    lines(690,960); lines(1390,2260)
    ink(b,G2.filter(ImageFilter.GaussianBlur(1.4)),(96,88,78),.1).save('tex/essay.png')
    # circle geometry in uv for the crayon ring
    x0,x1=(W-f2.getlength('‘Can machines think?’'))/2,(W+f2.getlength('‘Can machines think?’'))/2
    print('phrase uv',x0/W,x1/W,1-1150/H,1-1275/H)
# ---- phone screen sequence
def phone():
    W,H=1080,2280; q='এআই কে আবিষ্কার করেছিলেন?'
    import unicodedata
    cl=[];  # grapheme clusters
    for c in q:
        if cl and (unicodedata.category(c) in('Mn','Mc') or cl[-1].endswith('্')) or c=='্' and cl: cl[-1]+=c
        else: cl.append(c)
    f=F('bnsansb',128); print(len(cl),'clusters')
    for n in range(len(cl)+1):
        for cur in (0,1):
            im=Image.new('RGB',(W,H),(9,13,15)); d=ImageDraw.Draw(im)
            d.rounded_rectangle([56,820,W-56,1470],70,fill=(24,32,35),outline=(58,74,78),width=4)
            s=''.join(cl[:n]); words=s.split(' '); rows=['']
            full=q.split(' '); brk={2:1}   # break after "এআই কে"
            r=[' '.join(words[:2]),' '.join(words[2:3]),' '.join(words[3:])]; r=[x for i,x in enumerate(r) if x or i==0]
            fl=F('bnsansb_l',128)
            for i,x in enumerate(r):
                q1=x.endswith('?'); y=x.rstrip('?'); d.text((130,880+i*178),y,font=f,fill=(238,242,240))
                if q1: d.text((130+f.getlength(y)+6,880+i*178+f.getbbox('ক')[3]),'?',font=fl,fill=(238,242,240),anchor='ls')
            lx=130+f.getlength(r[-1].rstrip('?'))+(80 if r[-1].endswith('?') else 0)+16; ly=890+(len(r)-1)*178
            if cur: d.rounded_rectangle([lx,ly,lx+9,ly+140],4,fill=(255,92,70))
            d.ellipse([W-230,1330,W-110,1450],fill=(208,49,45)); d.line([W-170,1425,W-170,1360],fill='white',width=11); d.line([W-200,1386,W-170,1356,W-140,1386],fill='white',width=11,joint='curve')
            d.text((90,90),'9:41',font=F('plexb',46),fill=(190,200,200)); d.rounded_rectangle([W-160,98,W-90,132],8,outline=(190,200,200),width=4); d.rectangle([W-152,106,W-110,124],fill=(190,200,200))
            im.save(f'tex/phone_{n:02d}_{cur}.png')
# ---- typed sheet for the typewriter (states)
def typed():
    W,H=1700,1500; b0=paper(W,H,(238,231,214),.7); b0.save('tex/typed_blank.png'); f=F('elite',92); adv=f.getlength('m')
    rows=[('A PROPOSAL FOR THE',215),('DARTMOUTH SUMMER RESEARCH PROJECT',415),('ON ARTIFICIAL INTELLIGENCE',700)]
    f=F('elite',74); adv=f.getlength('m')
    L=Image.new('L',(W,H)); d=ImageDraw.Draw(L)
    for t,y in rows: elite(d,(W-len(t)*adv)/2,y,t,f)
    b1=ink(b0,L,(28,26,34),.45); b1.save('tex/typed.png')
    # crayon ring round ARTIFICIAL INTELLIGENCE
    x0=(W-26*adv)/2+3*adv; x1=x0+23*adv; cx,cy,rx,ry=(x0+x1)/2,742,(x1-x0)/2+52,84
    R2=Image.new('L',(W,H)); d=ImageDraw.Draw(R2); P0=None
    for i in range(420):
        a=-2.2+i/419*6.75; k=1+.035*np.sin(a*1.5+1)+.02*i/419; p=(cx+rx*k*np.cos(a),cy+ry*(k+.05*np.sin(a*.5))*np.sin(a)); w=9+3*np.sin(i*.05)
        d.ellipse([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],fill=235)
        if P0: d.line([*P0,*p],fill=235,width=int(w))
        P0=p
    ink(b1,R2,(196,38,32),.55).save('tex/typed_ring.png'); print('typed last row x',(W-26*adv)/2/W,(W+26*adv)/2/W)
def mccarthy():
    p=Image.open('src/mc_wide.jpg').convert('L'); w,h=p.size; p=p.crop((int(w*.17),0,int(w*.80),h)); p=ImageOps.autocontrast(p,cutoff=.5).resize((1380,int(1380*h/(w*.63))),Image.LANCZOS)
    a=np.asarray(p,float)*.93+8; a+=R.standard_normal(a.shape)*4; rgb=np.stack([a+5,a*.985+4,a*.945],-1); H=a.shape[0]+330; W=1540
    b=paper(W,H,(240,236,224),.4); b.paste(Image.fromarray(np.clip(rgb,0,255).astype('uint8')),(80,80)); L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); f=F('elite',104)
    t='JOHN McCARTHY'; elite(d,(W-len(t)*f.getlength('m'))/2,a.shape[0]+130,t,f); ink(b,L,(38,34,34),.35).save('tex/mccarthy.png'); print('mc',W,H)
def dhall():
    p=Image.open('src/dhall.jpg').convert('L'); w,h=p.size; p=p.crop((int(w*.03),int(h*.06),int(w*.97),int(h*.94))); p=ImageOps.autocontrast(p,cutoff=.5); w,h=p.size; p=p.resize((1900,int(1900*h/w)),Image.LANCZOS)
    a=np.asarray(p,float)*.9+10; a+=R.standard_normal(a.shape)*4; rgb=np.stack([a+6,a*.98+4,a*.92],-1); H=a.shape[0]+160; b=paper(2060,H,(240,234,220),.5); b.paste(Image.fromarray(np.clip(rgb,0,255).astype('uint8')),(80,80)); b.save('tex/dhall.png'); print('dhall',2060,H)
def ring():
    b=Image.open('tex/essay.png').convert('RGB'); W,H=b.size; cx,cy,rx,ry=850,1214,655,112; N=16
    for s in range(1,N+1):
        S=Image.new('L',(W,H)); d=ImageDraw.Draw(S); P0=None
        for i in range(int(460*s/N)):
            a=-2.35+i/459*6.9; k=1+.03*np.sin(a*1.5+1)+.035*i/459; p=(cx+rx*k*np.cos(a),cy+ry*(k+.05*np.sin(a*.5))*np.sin(a)); w=13+4*np.sin(i*.045)
            d.ellipse([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],fill=240)
            if P0: d.line([*P0,*p],fill=240,width=int(w))
            P0=p
        global R; R=np.random.default_rng(11)
        ink(b,S,(198,36,30),.55).save(f'tex/essay_r{s:02d}.jpg',quality=93)
import sys
for k in sys.argv[1:] or ['turing','essay','phone','typed','mccarthy']: globals()[k]()
