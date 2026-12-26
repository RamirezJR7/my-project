# ---------------- typewriter at x=0 (all modelled in code; no brand)
TW=bpy.data.objects.new('tw',None); TW.location=(0,.55,0); TW.rotation_euler=(0,0,.05); col.objects.link(TW)
def extr(name,prof,w,mat,bev=.05,x=0):
    def f(b):
        vs=[b.verts.new((-w/2,y,z)) for y,z in prof]; fc=b.faces.new(vs); r=bmesh.ops.extrude_face_region(b,geom=[fc]); bmesh.ops.translate(b,vec=(w,0,0),verts=[g for g in r['geom'] if isinstance(g,bmesh.types.BMVert)])
        bmesh.ops.recalc_face_normals(b,faces=b.faces); bmesh.ops.bevel(b,geom=[e for e in b.edges if e.calc_face_angle(0)>.25],offset=bev,segments=4,affect='EDGES')
    o=add(name,bm2(f),mat,(x,0,0),par=TW); return o
extr('side1',[(-1.75,.08),(-1.75,.3),(-.35,.78),(-.2,1.12),(.1,1.3),(1.1,1.3),(1.35,1.05),(1.35,.08)],.3,CRINK,.07,-1.62)
extr('side2',[(-1.75,.08),(-1.75,.3),(-.35,.78),(-.2,1.12),(.1,1.3),(1.1,1.3),(1.35,1.05),(1.35,.08)],.3,CRINK,.07,1.62)
extr('floorp',[(-1.72,.05),(-1.72,.16),(-.4,.32),(1.3,.32),(1.3,.05)],3.1,CRINK,.03)
extr('front',[(-1.8,.08),(-1.8,.24),(-1.66,.3),(-1.6,.08)],3.3,CRINK,.03)
extr('hood',[(-.36,.72),(-.24,1.14),(.02,1.30),(.2,1.30),(.2,.72)],1.05,CRINK,.05,-1.0); extr('hood2',[(-.36,.72),(-.24,1.14),(.02,1.30),(.2,1.30),(.2,.72)],1.05,CRINK,.05,1.0)
extr('hoodc',[(-.40,.66),(-.36,.80),(-.33,.82),(-.31,.66)],1.1,CHROME,.012)
for sx in(-1.02,1.02):   # ribbon spools
    cyl('sp',.4,.05,STEEL,(sx,-.02,1.335),par=TW); torus(.38,.022,CHROME,(sx,-.02,1.365),par=TW); cyl('spc',.09,.07,CHROME,(sx,-.02,1.38),par=TW); 
    for a in range(5): cyl('h',.055,.008,GLOSS,(sx+.23*math.cos(a*1.257),-.02+.23*math.sin(a*1.257),1.363),par=TW,bev=0,seg=20)
# type basket: fan of steel bars
for i in range(42):
    a=math.radians(-66+132*i/41); r0,r1=.18,.80; 
    p0=Vector((r1*math.sin(a),.32-.58*math.cos(a)-.12,.70)); p1=Vector((r0*.9*math.sin(a),.30-r0*.4*math.cos(a),.98)); d=p1-p0
    b=box('bar',(.013,.035,d.length),STEEL,(p0+p1)/2,par=TW,bev=.003,seg=1); b.rotation_euler=d.to_track_quat('Z','Y').to_euler(); h=box('slug',(.03,.06,.07),CHROME,p1,par=TW,bev=.006,seg=1); h.rotation_euler=b.rotation_euler
box('basket',(1.2,.9,.05),RUB,(0,.05,.62),par=TW)
# keys
fnt=bpy.data.fonts.load(A+'fonts/elite.ttf'); LET=M('let',color=(.86,.82,.7),rough=.5); KEYT=M('keytop',color=(.016,.016,.018),rough=.22,coat=.8,coatr=.06)
KEYS={}; rows=['234567890-','QWERTYUIOP','ASDFGHJKL;','ZXCVBNM,./']
for r,row in enumerate(rows):
    y=-.52-r*.31; z=.86-r*.135; 
    for i,ch in enumerate(row):
        _n0=len(col.objects)
        x=(i-4.5)*.285+[-.02,.05,.12,.2][r]-.09; cyl('st',.022,.42,STEEL,(x,y+.02,z-.22),par=TW,bev=0,seg=12)
        cyl('kt',.108,.03,KEYT,(x,y,z),(.16,0,0),TW,seg=40,bev=.008); torus(.112,.0145,CHROME,(x,y,z+.004),(.16,0,0),TW,40,10)
        cu=bpy.data.curves.new('L','FONT'); cu.body=ch; cu.font=fnt; cu.size=.135; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=.0008; add('L',cu,LET,(x,y-.004,z+.018),(.16,0,0),TW,smooth=False); KEYS[ch]=[(o,o.location.z) for o in list(col.objects)[_n0:]]
_s=box('space',(1.75,.15,.07),KEYT,(.05,-1.70,.42),(.16,0,0),TW,bev=.03); KEYS[' ']=[(_s,_s.location.z)]
CAR=bpy.data.objects.new('car',None); CAR.parent=TW; col.objects.link(CAR)
# carriage
CY,CZ,PR=.62,1.62,.215
cyl('platen',PR,3.35,RUB,(0,CY,CZ),(0,math.pi/2,0),CAR,seg=96)
for sx in(-1,1):
    cyl('kn',.21,.2,RUB,(sx*2.02,CY,CZ),(0,math.pi/2,0),CAR,seg=28,bev=.03); cyl('kna',.07,.5,CHROME,(sx*1.8,CY,CZ),(0,math.pi/2,0),CAR)
    box('cend',(.09,.72,.52),CRINK,(sx*1.76,CY+.08,CZ-.02),par=CAR,bev=.05)
box('rail',(3.7,.16,.12),STEEL,(0,CY+.1,1.33),par=TW,bev=.02); cyl('rail2',.03,3.6,CHROME,(0,CY-.26,1.40),(0,math.pi/2,0),TW)
cyl('bail',.021,3.3,CHROME,(0,CY-.20,CZ+.20),(0,math.pi/2,0),CAR,bev=0); 
for sx in(-.95,.95): cyl('br',.062,.16,RUB,(sx,CY-.20,CZ+.20),(0,math.pi/2,0),CAR,seg=32)
for sx in(-1.62,1.62): b=box('ba',(.03,.05,.34),CHROME,(sx,CY-.12,CZ+.06),(.5,0,0),CAR,bev=.008)
box('back',(3.2,.03,.55),CRINK,(0,CY+.42,CZ+.32),(-.32,0,0),CAR,bev=.012)
b=box('lever',(.05,.62,.035),CHROME,(-1.95,CY-.28,CZ+.24),(.35,0,.25),CAR,bev=.015)
# type guide + ribbon
box('tg1',(.03,.03,.34),CHROME,(-.07,CY-PR-.03,CZ-.15),par=TW,bev=.006); box('tg2',(.03,.03,.34),CHROME,(.07,CY-PR-.03,CZ-.15),par=TW,bev=.006); box('tg3',(.32,.02,.09),CHROME,(0,CY-PR-.035,CZ-.27),par=TW,bev=.008)
RIB=M('ribbon',color=(.02,.018,.022),rough=.8); box('rib',(1.5,.008,.13),RIB,(0,CY-PR-.05,CZ-.21),par=TW,bev=0)
box('scale',(2.7,.012,.05),CHROME,(0,CY-PR-.012,CZ-.12),par=TW,bev=.003)
plq=box('plq',(.52,.03,.17),BRASS,(0,-.405,.60),(-.15,0,0),TW,bev=.012)
# paper wrapped round the platen: v=0 at the front print line, rises up and leans back
PAP=M('typed',rough=.75,spec=.25); ptx=PAP.tex(img(A+'t2/typed_018.jpg')); PAP.nrm('normals_0014.webp',.7,.22,'UV')
def wrap(vline,w=2.55,h=2.25):    # vline: texture v that sits on the print line (front of platen)
    R=PR+.012; 
    def shp(u,t,x,y):
        s=(t-vline)*h; a=s/R
        if a<-1.9: a=-1.9
        lim=math.radians(62)
        if a<=lim: yy=-R*math.cos(a); zz=R*math.sin(a)
        else:
            e=s-lim*R; dy,dz=math.sin(lim),math.cos(lim); k=min(1,e/.5); lean=lim-(lim-math.radians(17))*k*(2-k)*.92   # straightens to an upright lean
            yy=-R*math.cos(lim)+0.0; zz=R*math.sin(lim); n=24
            for q in range(n):
                ee=e*(q+.5)/n; kk=min(1,ee/.5); ln=lim-(lim-math.radians(17))*kk*(2-kk); yy+=math.sin(ln)*e/n; zz+=math.cos(ln)*e/n
        return (x,CY+yy,CZ+zz+.004*math.sin(u*7))
    return shp
paper=sheet('typed',2.55,2.25,PAP,None,(0,0,0),(0,0,0),nx=24,ny=120,thick=.005,shape=wrap(1-745/1500)); paper.parent=CAR
