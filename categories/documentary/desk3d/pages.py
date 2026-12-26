"""Pages that carry the story: Turing's 1950 first page, the 1955 proposal letter by letter, red pencil ring/underline, phone states.
Run inside WORK after textures.py: python3 pages.py essay2 ering typed2 page2 dh2 phone2
Words near the hero line are the real text of the document; only the far, out-of-focus rows are letter shapes (soft())."""
import os,sys; _a=sys.argv[1:]; os.makedirs('t2',exist_ok=True)
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'textures.py')).read(); exec(src[:src.rindex('import sys')])
SY='th in er an re on at en nd ti es or te of ed is it al ar st to nt ng se ha as ou io le ve co me de hi ri ro ic ne ea ra ce li ch ll be ma si om ur'.split()
def word(r): return ''.join(r.choice(SY) for _ in range(r.choice([1,1,2,2,2,3,3,4])))
def soft(size,draw_word,x0,x1,y0,y1,pitch,W,H,seed,s0,s1,ends=.18,dens=205):
    """printed lines that read as type but not as words: soft like the edge of a macro lens"""
    r=random.Random(seed); out=np.zeros((H,W)); y=y0; k=0; n=max(1,int((y1-y0)/pitch))
    while y<y1:
        L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); end=x1 if r.random()>ends else r.randint(int(x0+(x1-x0)*.4),int(x0+(x1-x0)*.8)); ws=[];tot=0
        while True:
            w=word(r); l=draw_word(None,0,0,w)
            if tot+l+len(ws)*size*.24>end-x0: break
            ws.append((w,l)); tot+=l
        gap=(end-x0-tot)/max(1,len(ws)-1) if end==x1 else size*.27; x=x0
        for w,l in ws: draw_word(d,x,y,w); x+=l+gap
        s=s0+(s1-s0)*k/n; b=np.asarray(L,float)[max(0,int(y-size)):int(y+2*size)]; out[max(0,int(y-size)):int(y+2*size)]=np.maximum(out[max(0,int(y-size)):int(y+2*size)],G(b,s)*min(1.5,1+.14*s)); y+=pitch; k+=1
    return Image.fromarray(np.clip(out*dens/255,0,255).astype('uint8'))
def essay2():
    W,H=1700,2420; b=paper(W,H); L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); g=F('garamond',46)
    d.text((170,112),'VOL. LIX.   No. 236.]',font=g,fill=235); t='[October, 1950'; d.text((W-170-g.getlength(t),112),t,font=g,fill=235)
    ctext(d,176,'MIND',F('garamond',176),W,sp=46); ctext(d,392,'A QUARTERLY REVIEW',F('garamond',40),W,sp=5); ctext(d,446,'OF PSYCHOLOGY AND PHILOSOPHY',F('garamond',40),W,sp=5)
    d.line([W/2-260,524,W/2+260,524],fill=220,width=4); d.line([W/2-260,534,W/2+260,534],fill=180,width=2)
    ctext(d,572,'I.—COMPUTING MACHINERY',F('garamond',78),W,sp=4); ctext(d,664,'AND INTELLIGENCE',F('garamond',78),W,sp=4); ctext(d,784,'By A. M. Turing',F('garamond',54),W)
    ctext(d,884,'1. The Imitation Game.',F('garamond',58),W)
    f=F('garamond',84); d.text((190,1004),'I propose to consider the question,',font=f,fill=255); ctext(d,1140,'‘Can machines think?’',F('garamondb',128),W)
    b=ink(b,L,(30,27,26)); f=F('garamond',57); y=1372
    T='This should begin with definitions of the meaning of the terms ‘machine’ and ‘think’. The definitions might be framed so as to reflect so far as possible the normal use of the words, but this attitude is dangerous.'.split(); rows=[[]]
    for w in T:
        if sum(f.getlength(v) for v in rows[-1]+[w])+len(rows[-1])*15>W-380: rows.append([])
        rows[-1].append(w)
    M=np.zeros((H,W))
    for i,ln in enumerate(rows):
        l=Image.new('L',(W,H)); d=ImageDraw.Draw(l); x=190; gap=(W-380-sum(f.getlength(w) for w in ln))/max(1,len(ln)-1) if i<len(rows)-1 else 17
        for w in ln: d.text((x,y),w,font=f,fill=240); x+=f.getlength(w)+gap
        M=np.maximum(M,G(np.asarray(l,float),[0,0,.8,1.7,2.8,3.4][i])); y+=74
    b=ink(b,Image.fromarray(M.astype('uint8')),(32,29,28)); fb=f
    dw=lambda d,x,y,w:(d.text((x,y),w,font=fb,fill=255) if d else None) or fb.getlength(w)
    ink(b,soft(57,dw,190,W-190,y,2290,74,W,H,5,6.4,9.5,dens=250),(50,45,41),.1).save('t2/essay.png'); print('rows',len(rows),'soft from',y)
def crayon(b,pts,w0,name,N,seed=11):
    global R; W,H=b.size
    for s in range(1,N+1):
        S=Image.new('L',(W,H)); d=ImageDraw.Draw(S); P0=None
        for i,p in enumerate(pts[:max(2,int(len(pts)*s/N))]):
            w=w0*(1+.3*np.sin(i*.045)); d.ellipse([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],fill=240)
            if P0: d.line([*P0,*p],fill=240,width=int(w))
            P0=p
        R=np.random.default_rng(seed); ink(b,S,(198,36,30),.55).convert('RGB').save(f't2/{name}{s:02d}.jpg',quality=93)
def loop(cx,cy,rx,ry):
    o=[]
    for i in range(460):
        a=-2.35+i/459*6.9; k=1+.03*np.sin(a*1.5+1)+.03*i/459; o.append((cx+rx*k*np.cos(a),cy+ry*(k+.05*np.sin(a*.5))*np.sin(a)))
    return o
def ering(): crayon(Image.open('t2/essay.png').convert('RGB'),loop(850,1226,618,98),13,'essay_r',16)
ROWS=[('A PROPOSAL FOR THE',215),('DARTMOUTH SUMMER RESEARCH PROJECT',415),('ON ARTIFICIAL INTELLIGENCE',700)]
def typed2():
    global R; W,H=1700,1500; R=np.random.default_rng(7); random.seed(9); b0=paper(W,H,(238,231,214),.7); f=F('elite',74); adv=f.getlength('m'); L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); n=0
    print('adv',adv)
    for j,(t,y) in enumerate(ROWS):
        x=(W-len(t)*adv)/2
        for c in t:
            d.text((x+random.uniform(-1.2,1.2),y+random.uniform(-2,2)),c,font=f,fill=int(random.uniform(.8,1)*255)); x+=adv; n+=1
            if j>0 or n==len(ROWS[0][0]): R=np.random.default_rng(3); im=ink(b0,L,(28,26,34),.45); im.save(f't2/typed_{n:03d}.jpg',quality=93)
    print('typed states',n); x0=(W-26*adv)/2+3*adv; x1=x0+23*adv; crayon(im,loop((x0+x1)/2,744,(x1-x0)/2+44,80),10,'typed_r',14)
def page2():
    W,H=1700,2240; b=paper(W,H,(238,230,212),.8); f=F('elite',84); adv=f.getlength('m'); L=Image.new('L',(W,H)); d=ImageDraw.Draw(L); random.seed(5); y=230
    T=['   We propose that a','2 month, 10 man study of','artificial intelligence','be carried out during the','summer of 1956 at Dartmouth','College in Hanover, New','Hampshire. The study is to','proceed on the basis of the','conjecture that every aspect','of learning or any other','feature of intelligence can','in principle be so precisely']; X=(W-28*adv)/2
    for i,t in enumerate(T):
        elite(d,X,y,t,f)
        if i==1: ul=(X-6,X+21*adv+4,y+92)
        y+=142
    b=ink(b,L,(30,28,36),.42); f2=f
    b.save('t2/page_u00.jpg',quality=94)
    pts=[(ul[0]+(ul[1]-ul[0])*i/199,ul[2]+5*np.sin(i*.03+.6)+3*np.sin(i*.11)) for i in range(200)]+[(ul[1]-(ul[1]-ul[0])*.72*i/139,ul[2]+17+4*np.sin(i*.05)) for i in range(140)]
    crayon(b.convert('RGB'),pts,12,'page_u',10); print('page',W,H,'phrase centre',(ul[0]+ul[1])/2/W,1-(ul[2]-50)/H)
def dh2():
    p=Image.open('tex/dhall.png').convert('RGB'); W,H=p.size; b=paper(W,H+150,(240,234,220),.5); b.paste(p.crop((60,60,W-60,H-60)),(60,60)); L=Image.new('L',b.size); d=ImageDraw.Draw(L); f=F('elite',86); t='DARTMOUTH HALL, c. 1900'; elite(d,(W-len(t)*f.getlength('m'))/2,H-10,t,f); ink(b,L,(38,34,34),.35).save('t2/dhall.png'); print('dhall',b.size)
def phone2():
    a=Image.open('tex/phone_17_0.png').convert('RGB'); W,H=a.size; d=ImageDraw.Draw(a); d.rectangle([W-240,1322,W-100,1458],fill=(24,32,35)); d.ellipse([W-218,1342,W-122,1438],fill=(255,150,132)); d.line([W-170,1418,W-170,1366],fill='white',width=9); d.line([W-194,1387,W-170,1362,W-146,1387],fill='white',width=9,joint='curve'); a.save('t2/phone_sent.png')
    for s in range(24):
        im=Image.new('RGB',(W,H),(9,13,15)); d=ImageDraw.Draw(im); f=F('plexb',46); d.text((90,90),'9:41',font=f,fill=(190,200,200)); d.rounded_rectangle([W-160,98,W-90,132],8,outline=(190,200,200),width=4); d.rectangle([W-152,106,W-110,124],fill=(190,200,200))
        d.rounded_rectangle([110,900,700,1240],150,fill=(30,42,46),outline=(66,86,90),width=4)
        for k in range(3):
            v=.5+.5*np.sin(2*np.pi*(s/24-k*.17)); c=tuple(int(90+150*v) if j<2 else int(92+138*v) for j in range(3)); rr=34+10*v; x=255+k*150; d.ellipse([x-rr,1070-rr-14*v,x+rr,1070+rr-14*v],fill=c)
        im.save(f't2/dots_{s:02d}.png')
import sys
for k in _a: globals()[k]()
